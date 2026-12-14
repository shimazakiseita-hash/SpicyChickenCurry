"use strict";

const byId = id => document.getElementById(id);
const canvas = byId("court");
const ctx = canvas.getContext("2d");
const motion = matchMedia("(prefers-reduced-motion: reduce)");
const demo = new URLSearchParams(location.search).get("demo") === "1";
const clock = new Intl.DateTimeFormat("ja-JP", { timeStyle: "medium", hourCycle: "h23" });
const css = getComputedStyle(document.documentElement);
const colors = Object.fromEntries(
  ["red", "blue", "jack", "outside-floor", "table", "floor", "floor-grain", "tape", "ink", "magenta"]
    .map(name => [name, css.getPropertyValue("--" + name).trim()])
);
const ballColors = { 1: colors.jack, 2: colors.red, 3: colors.blue };
const throwStyles = new Map([
  ["overhand", ["上投げ", "M9 23C7 3 28 1 42 14m-8-1 8 1-3-7"]],
  ["pendulum", ["下投げ", "M7 24C16 38 37 32 42 17m-7 4 7-4 2 8"]],
  ["sidearm", ["サイドスロー", "M5 14C10 25 32 25 43 15m-8 1 8-1-3 7"]],
  ["underhand", ["下投げ", "M7 24C16 38 37 32 42 17m-7 4 7-4 2 8"]],
  ["roll", ["転がし"]],
  ["auto", ["自動"]],
]);

let config;
let state = { phase: "idle", message: "試合の状態を待っています" };
let balls = [];
let target;
let cursor;
let view;
let ros;
let placementTopics;
let connected = false;
let receivedState = false;
let pending = false;
let cancelService;
let toastTimer;
let demoTimer;
let demoScene = [];
const demoPlaced = [];
let totals = { robot: 6, human: 6 };   // 試合の球数 (config.json の balls_per_team で上書き)

function record(message) {
  if (!message) return;
  const list = byId("events");
  const row = document.createElement("li");
  const time = document.createElement("time");
  const now = new Date();
  time.dateTime = now.toISOString();
  time.textContent = clock.format(now);
  const text = document.createElement("span");
  text.textContent = message;
  row.append(time, text);
  list.prepend(row);
  if (list.children.length > 50) list.lastElementChild.remove();
}

function result(message, success) {
  record(message);
  const toast = byId("toast");
  toast.textContent = message;
  toast.classList.toggle("failed", !success);
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 3000);
}

function updateState(next) {
  if (next.message !== state.message) record(next.message);
  if (next.match_id !== state.match_id) {
    const n = (config && config.balls_per_team) || 6;
    totals = { robot: n, human: n };
  }
  state = next;
  receivedState = true;
  render();
}

function render() {
  const { phase, turn, leader, points, waiting_for: waiting } = state;
  for (const side of ["robot", "human"]) {
    const score = byId(side + "-score");
    const value = String(phase === "idle" ? "–" : side === leader ? points : 0);
    if (value !== score.textContent) {
      score.textContent = value;
      score.getAnimations().forEach(animation => animation.cancel());
      if (!motion.matches) {
        score.animate([
          { transform: "rotateX(-35deg)" },
          { transform: "none" }
        ], { duration: 400, easing: "ease-out" });
      }
    }
    byId(side + "-team").classList.toggle("winner", phase === "finished" && side === leader);
    const left = phase === "idle" ? totals[side] : (state[side + "_left"] ?? 0);
    const used = side === "robot" ? (state.robot_throws ?? 0) : 0;
    totals[side] = Math.max(totals[side], left + used);
    const dots = byId(side + "-left");
    const label = left + "球";
    if (dots.getAttribute("aria-label") !== label || dots.children.length !== totals[side]) {
      dots.setAttribute("aria-label", label);
      dots.replaceChildren(...Array.from({ length: totals[side] }, (_, i) => {
        const dot = document.createElement("span");
        dot.className = i < left ? "dot full" : "dot";
        dot.setAttribute("aria-hidden", "true");
        return dot;
      }));
    }
  }
  const marker = byId("turn");
  marker.dataset.side = phase === "finished" ? "" : (turn ?? "");
  const turnLabel = phase === "finished"
    ? (leader ? (leader === "robot" ? "ロボット" : "人") + "の勝ち " + points + " 点" : "引き分け")
    : ({ robot: "ロボットの番", human: "人の番" }[turn] ?? "–");
  if (marker.textContent !== turnLabel) marker.textContent = turnLabel;
  byId("status").textContent = state.message;
  byId("spinner").hidden = !["look", "throw", "settle"].includes(waiting);
  const reason = byId("reason");
  const [styleLabel, trajectory] = throwStyles.get(state.throw_style) ?? [];
  byId("throw-style").hidden = turn !== "robot" || !styleLabel;
  byId("throw-label").textContent = styleLabel ?? "";
  byId("throw-icon").hidden = !trajectory;
  byId("throw-trajectory").setAttribute("d", trajectory ?? "");
  const detail = byId("throw-detail");
  detail.textContent = state.style_reason ?? "";
  detail.hidden = !state.style_reason;
  reason.hidden = turn !== "robot" || !state.target_reason;
  reason.textContent = reason.hidden ? "" : "狙いの理由　" + state.target_reason;
  byId("pause").hidden = phase !== "paused";
  byId("pause").textContent = state.pause_reason || "一時停止";

  const actions = {
    idle: ["start_match", "試合を始める"],
    finished: ["start_match", "試合を始める"],
    running: waiting === "human" ? ["human_done", "人が投げた"] : ["", "ロボットが動いています"],
    paused: ["match_resume", "再開する"],
    stopping: ["", "止めています…"]
  };
  const [action, label] = actions[phase] ?? actions.idle;
  const ready = connected && receivedState && !pending;
  byId("primary").dataset.action = action;
  byId("primary").disabled = !ready || !action;
  byId("primary-label").textContent = label;
  byId("paused-actions").hidden = phase !== "paused";
  document.querySelectorAll("[data-service]").forEach(button => { button.disabled = !ready; });
  byId("stop").hidden = !["running", "paused"].includes(phase);
  byId("stop").disabled = !ready;
  byId("scene-reset").disabled = !connected || pending;
}

function callService(name) {
  if (!connected || pending) return;
  if (demo) {
    if (name === "scene_reset") {
      demoPlaced.length = 0;
      setBalls(demoScene);
      result("追加したボールを消しました", true);
      return;
    }
    if (name === "look") {
      result("コートを見ました", true);
      return;
    }
    showDemo(name === "stop_match" ? "finished" : "running");
    result("デモの操作を受け付けました", true);
    return;
  }
  pending = true;
  render();
  const service = new ROSLIB.Service({ ros, name: "/boccia/" + name, serviceType: "std_srvs/srv/Trigger" });
  const finish = (message, success) => {
    if (!pending) return;
    clearTimeout(timeout);
    cancelService = null;
    pending = false;
    result(message, success);
    render();
  };
  let active = true;
  cancelService = () => { active = false; finish("ROS との接続が切れました", false); };
  const timeout = setTimeout(() => { active = false; finish("サービスから返事がありません", false); }, 8000);
  service.callService(new ROSLIB.ServiceRequest({}),
    response => { if (active) finish(response.message || "操作を受け付けました", response.success); },
    () => { if (active) finish("サービスを呼び出せませんでした", false); });
}

const confirm = byId("confirm");
byId("scene-reset").addEventListener("click", () => callService("scene_reset"));
byId("primary").addEventListener("click", () => callService(byId("primary").dataset.action));
document.querySelectorAll("[data-service]").forEach(button => {
  button.addEventListener("click", () => callService(button.dataset.service));
});
byId("stop").addEventListener("click", () => {
  confirm.returnValue = "";
  confirm.showModal();
});
confirm.addEventListener("close", () => {
  if (confirm.returnValue === "stop" && !byId("stop").hidden) callService("stop_match");
});
document.addEventListener("keydown", event => {
  if (event.code !== "Space" || event.repeat || event.defaultPrevented || confirm.open ||
      event.target.closest?.("button, input, textarea, select, a, [contenteditable], canvas, ol") ||
      byId("primary").disabled) return;
  event.preventDefault();
  byId("primary").click();
});

function connect() {
  const url = "ws://" + location.hostname + ":" + config.rosbridge_port;
  const notice = byId("connection");
  const client = new ROSLIB.Ros();
  ros = client;
  let retry;
  const disconnected = () => {
    connected = false;
    receivedState = false;
    target = null;
    cancelService?.();
    notice.textContent = "ROS につながっていません (" + url + ")。match_web.launch.py を起動してください";
    notice.hidden = false;
    render();
    retry ??= setTimeout(() => { client.close(); connect(); }, 3000);
  };
  client.on("close", () => { if (ros === client) disconnected(); });
  client.on("error", () => { if (ros === client) disconnected(); });
  client.on("connection", () => {
    if (ros !== client) return;
    clearTimeout(retry);
    connected = true;
    notice.hidden = true;
    if (config.sim_place) {
      placementTopics = Object.fromEntries(
        Object.entries({ human: "sim_place_ball", robot: "sim_place_robot_ball", remove: "sim_remove_ball" })
          .map(([action, name]) => [action, new ROSLIB.Topic({
            ros: client, name: "/boccia/" + name, messageType: "geometry_msgs/msg/PointStamped"
          })])
      );
    }
    render();

    // 同梱の roslibjs で QoS を指定するため、購読の依頼に QoS を直接入れる.
    const subscribe = (name, type, callback, latched = false) => {
      const topic = "/boccia/" + name;
      client.on(topic, message => { if (ros === client && connected) callback(message); });
      const request = { op: "subscribe", id: "subscribe:" + topic, topic, type };
      if (latched) request.qos = { depth: 1, durability: "transient_local", reliability: "reliable" };
      client.callOnConnection(request);
    };
    subscribe("match_state", "std_msgs/msg/String", message => {
      let next;
      try { next = JSON.parse(message.data); } catch { return; }
      if (next?.phase) updateState(next);
    }, true);
    subscribe(config.use_look ? "seen_balls" : "balls", "boccia_interfaces/msg/BallArray",
      message => setBalls(message.balls.map(ball => ({ type: ball.type, ...ball.position }))), config.use_look);
    subscribe("match_target", "geometry_msgs/msg/PointStamped", message => { target = message.point; }, true);
  });
  client.connect(url);
}

const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const inside = ({ x, y }, [x0, x1, y0, y1]) => x >= x0 && x <= x1 && y >= y0 && y <= y1;
const humanType = () => config.robot_color === "red" ? 3 : 2;
const tableEdge = .10;

function ballPosition(ball, now) {
  if (motion.matches) return ball;
  const progress = Math.min((now - ball.start) / 600, 1);
  const ease = progress * progress * (3 - 2 * progress);
  return {
    x: ball.from.x + (ball.x - ball.from.x) * ease,
    y: ball.from.y + (ball.y - ball.from.y) * ease
  };
}

function setBalls(next) {
  const now = performance.now();
  const pairs = [];
  for (const [i, old] of balls.entries()) {
    for (const [j, incoming] of next.entries()) {
      if (old.type === incoming.type) pairs.push({ i, j, delta: distance(old, incoming) });
    }
  }
  pairs.sort((a, b) => a.delta - b.delta);
  const used = new Set();
  const matched = new Map();
  for (const { i, j } of pairs) {
    if (!used.has(i) && !matched.has(j)) {
      used.add(i);
      matched.set(j, balls[i]);
    }
  }
  balls = next.map((ball, j) => {
    const old = matched.get(j);
    if (old && distance(old, ball) < 0.001) return old;
    return { ...ball, from: old ? ballPosition(old, now) : ball, start: now, birth: old?.birth ?? now };
  });
}

function project({ x, y }, { center, base, scale } = view) {
  return { u: center - y * scale, v: base - x * scale };
}

function layoutCourt() {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  const dpr = devicePixelRatio || 1;
  const w = Math.round(width * dpr);
  const h = Math.round(height * dpr);
  if (canvas.width !== w || canvas.height !== h) {
    canvas.width = w;
    canvas.height = h;
  }
  ctx.setTransform(w / width, 0, 0, h / height, 0, 0);
  const [cx0, cx1, cy0, cy1] = config.court;
  const [sx0, sx1, sy0, sy1] = config.supply;
  const unit = height / 590.4;
  const edge = height * .84;
  const scale = Math.min(height * .80 / (cx1 - cx0), width * .90 / (cy1 - cy0));
  const center = (width + (cy0 + cy1) * scale) / 2;
  const base = edge - (edge - (cx1 - cx0) * scale) / 2 + cx0 * scale;

  // コートの手前の床は短く描き、机の置き場は別の縮尺で描く.
  const supplyScale = Math.min(height * .10 / (sx1 - sx0), width * .18 / (sy1 - sy0));
  // 置き場は上から見た向きに合わせて描く (+y が左). 左後ろなら左下、右後ろなら右下
  const supplyCenter = width * ((sy0 + sy1) / 2 > 0 ? .27 : .73);
  const supplyTop = edge + 8 * unit;
  view = {
    width, height, unit, scale, center, base, edge,
    supply: {
      scale: supplyScale,
      center: supplyCenter + (sy0 + sy1) * supplyScale / 2,
      base: supplyTop + sx1 * supplyScale,
    },
  };
}

function line(a, b) {
  ctx.beginPath();
  ctx.moveTo(a.u, a.v);
  ctx.lineTo(b.u, b.v);
  ctx.stroke();
}

function circle(u, v, radius) {
  ctx.beginPath();
  ctx.arc(u, v, radius, 0, 2 * Math.PI);
}

function rectangle([x0, x1, y0, y1], radius, projection = view) {
  const { u, v } = project({ x: x1, y: y1 }, projection);
  const w = (y1 - y0) * projection.scale;
  const h = (x1 - x0) * projection.scale;
  ctx.beginPath();
  ctx.roundRect(u, v, w, h, radius);
  return { u, v, w, h };
}

function floor() {
  const { scale, unit } = view;
  ctx.save();
  const { u, v, w, h } = rectangle(config.court, 5 * unit);
  ctx.fillStyle = colors.floor;
  ctx.shadowColor = "#111b2377";
  ctx.shadowBlur = 13 * unit;
  ctx.shadowOffsetY = 5 * unit;
  ctx.fill();
  ctx.shadowColor = "transparent";
  ctx.save();
  ctx.clip();
  ctx.strokeStyle = colors["floor-grain"];
  let seed = 712;
  const random = () => {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  for (let i = 0; i < 24; i++) {
    const y = v + (i + random()) * h / 24;
    const bend = (random() - 0.5) * 12 * unit;
    ctx.globalAlpha = .25 + random() * .35;
    ctx.lineWidth = (.5 + random()) * unit;
    ctx.beginPath();
    ctx.moveTo(u, y);
    ctx.bezierCurveTo(u + w * .3, y + bend, u + w * .7, y - bend, u + w, y + bend / 2);
    ctx.stroke();
  }
  ctx.restore();
  rectangle(config.court, 5 * unit);
  ctx.strokeStyle = colors.tape;
  ctx.lineWidth = .012 * scale;
  ctx.stroke();
  ctx.restore();
}

function drawTable(positions, now) {
  const { edge, width, height, unit, supply } = view;
  ctx.save();
  ctx.fillStyle = colors.table;
  ctx.fillRect(0, edge, width, height - edge);
  ctx.strokeStyle = colors.tape;
  ctx.lineWidth = 2 * unit;
  line({ u: 0, v: edge }, { u: width, v: edge });
  const robot = project({ x: 0, y: 0 });
  ctx.fillStyle = colors.ink;
  ctx.font = "700 " + 16 * unit + "px " + css.getPropertyValue("--jp");
  ctx.textAlign = "center";
  ctx.fillText("机の端 (x = " + tableEdge.toFixed(2) + " m) → 床", width * .25, edge + 27 * unit);
  ctx.fillText("↓ ロボット (机の上)", robot.u, edge + 63 * unit);
  const box = rectangle(config.supply, 4 * unit, supply);
  ctx.setLineDash([5 * unit, 4 * unit]);
  ctx.stroke();
  ctx.fillText("置き場", box.u + box.w / 2, box.v + box.h + 19 * unit);
  for (const ball of positions) drawBall(ball, now, 1, supply);
  ctx.restore();
}

function drawBall(ball, now, opacity = 1, projection = view) {
  const { unit } = view;
  const { scale } = projection;
  const { u, v } = project(ball, projection);
  const r = (ball.type === 1 ? config.jack_radius : config.ball_radius) * scale;
  const t = motion.matches || ball.birth == null ? 1 : Math.min((now - ball.birth) / 400, 1);
  const lift = (1 - t) * Math.abs(Math.cos(t * Math.PI * 2.4)) * Math.min(r, 16 * unit);
  const center = v - lift;
  ctx.save();
  ctx.globalAlpha = opacity;
  circle(u + r * .15, center + r * .15, r);
  ctx.fillStyle = "rgba(23, 28, 36, .25)";
  ctx.filter = "blur(" + r * .15 + "px)";
  ctx.fill();
  ctx.filter = "none";
  circle(u, center, r);
  const base = ballColors[ball.type];
  const gradient = ctx.createRadialGradient(u - r * .37, center - r * .42, 0, u, center, r * 1.13);
  gradient.addColorStop(0, "color-mix(in srgb, " + base + ", white 42%)");
  gradient.addColorStop(.53, base);
  gradient.addColorStop(1, "color-mix(in srgb, " + base + ", black 38%)");
  ctx.fillStyle = gradient;
  ctx.fill();
  ctx.lineWidth = 1.3 * unit;
  ctx.strokeStyle = "#17212c64";
  ctx.stroke();
  ctx.restore();
}

function drawDistances(positions) {
  const jack = positions.find(ball => ball.type === 1 && inside(ball, config.court));
  if (!jack) return [];
  const end = project(jack);
  const { unit, scale } = view;
  const labels = [];
  for (const type of [2, 3]) {
    const team = positions.filter(ball => ball.type === type && inside(ball, config.court));
    team.sort((a, b) => distance(a, jack) - distance(b, jack));
    team.forEach((ball, index) => {
      const start = project(ball);
      const d = distance(ball, jack);
      const dx = (end.u - start.u) / (d * scale || 1);
      const dy = (end.v - start.v) / (d * scale || 1);
      const nx = dy || (dx ? 0 : 1);
      const ny = -dx;
      const direction = nx < 0 || (nx === 0 && ny > 0) ? -1 : 1;
      const offset = config.ball_radius * scale + 8 * unit;
      const from = { u: start.u + nx * offset * direction, v: start.v + ny * offset * direction };
      const to = { u: end.u + nx * offset * direction, v: end.v + ny * offset * direction };
      if (index === 0) {
        ctx.strokeStyle = ballColors[type];
        ctx.lineWidth = 2 * unit;
        line(from, to);
        for (const p of [from, to]) {
          line({ u: p.u - nx * 4 * unit, v: p.v - ny * 4 * unit },
            { u: p.u + nx * 4 * unit, v: p.v + ny * 4 * unit });
        }
      }
      labels.push({
        text: (d * 100).toFixed(1) + " cm",
        u: index === 0 ? (from.u + to.u) / 2 : start.u,
        v: index === 0 ? (from.v + to.v) / 2 - 12 * unit : start.v + offset + 4 * unit,
        type, closest: index === 0
      });
    });
  }
  return labels;
}

function drawDistanceLabel({ text, u, v, type, closest }) {
  const { unit } = view;
  const size = (closest ? 20 : 16) * unit;
  ctx.font = (closest ? "800 " : "600 ") + size + "px Barlow Condensed, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  const w = ctx.measureText(text).width + 12 * unit;
  ctx.beginPath();
  ctx.roundRect(u - w / 2, v - size / 2, w, size, 4 * unit);
  ctx.fillStyle = closest ? ballColors[type] : "#293744";
  ctx.fill();
  ctx.fillStyle = colors.ink;
  ctx.fillText(text, u, v);
  ctx.textBaseline = "alphabetic";
}

function drawAim(aim, now) {
  const { scale, unit, edge } = view;
  const base = { ...project({ x: 0, y: 0 }), v: edge };
  const d = Math.hypot(aim.x, aim.y) || 1;
  const roll = Math.max(0, d - config.throw_roll) / d;
  const land = project({ x: aim.x * roll, y: aim.y * roll });
  const end = project(aim);
  ctx.save();
  ctx.lineCap = "round";
  ctx.strokeStyle = colors.magenta;
  ctx.fillStyle = colors.magenta;
  ctx.lineWidth = 3 * unit;
  ctx.setLineDash([2 * unit, 8 * unit]);
  ctx.beginPath();
  ctx.moveTo(base.u, base.v);
  ctx.quadraticCurveTo((base.u + land.u) / 2 - 45 * unit, (base.v + land.v) / 2, land.u, land.v);
  ctx.stroke();
  ctx.setLineDash([]);
  const angle = Math.atan2(end.v - land.v, end.u - land.u);
  line(land, end);
  ctx.beginPath();
  ctx.moveTo(end.u, end.v);
  for (const offset of [.5, -.5]) {
    ctx.lineTo(end.u - 12 * unit * Math.cos(angle + offset), end.v - 12 * unit * Math.sin(angle + offset));
  }
  ctx.closePath();
  ctx.fill();
  const pulse = motion.matches ? 0 : (1 - Math.cos(now * Math.PI / 500)) / 2;
  ctx.globalAlpha = 1 - pulse * .35;
  circle(end.u, end.v, config.ball_radius * scale + pulse * 4 * unit);
  ctx.stroke();
  ctx.restore();
}

function draw(now) {
  layoutCourt();
  if (view) {
    const { width, edge } = view;
    ctx.fillStyle = colors["outside-floor"];
    ctx.fillRect(0, 0, width, edge);
    floor();
    const floorBalls = [];
    const supplyBalls = [];
    for (const ball of balls) {
      const inSupply = inside(ball, config.supply);
      const position = ballPosition(ball, now);
      // 置き場と床をまたぐときは、別の縮尺の間を動かさない.
      const point = inSupply === inside(position, config.supply) ? position : ball;
      (inSupply ? supplyBalls : floorBalls).push({ ...ball, ...point });
    }
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, 0, width, edge);
    ctx.clip();
    const labels = drawDistances(floorBalls);
    for (const ball of floorBalls) drawBall(ball, now);
    const stateAim = Array.isArray(state.target) ? { x: state.target[0], y: state.target[1] } : null;
    const aim = stateAim ?? target;
    if (state.waiting_for === "throw" && aim) drawAim(aim, now);
    for (const label of labels) drawDistanceLabel(label);
    if (cursor && connected && inside(cursor, config.court)) {
      drawBall({ ...cursor, type: humanType() }, now, .55);
    }
    ctx.restore();
    drawTable(supplyBalls, now);
  }
  requestAnimationFrame(draw);
}

function editScene(action) {
  if (!cursor || !connected || !inside(cursor, config.court)) return;
  if (demo) {
    if (action === "remove") {
      let nearest = -1;
      let limit = .06;
      for (const [i, ball] of demoPlaced.entries()) {
        const delta = distance(ball, cursor);
        if (delta <= limit) {
          nearest = i;
          limit = delta;
        }
      }
      if (nearest !== -1) demoPlaced.splice(nearest, 1);
    } else {
      demoPlaced.push({ type: action === "robot" ? 2 : humanType(), ...cursor });
    }
    setBalls([...demoScene, ...demoPlaced]);
  } else {
    placementTopics[action].publish(new ROSLIB.Message({
      header: { frame_id: "base_link" }, point: { ...cursor, z: 0 }
    }));
  }
  record({ human: "人のボールを置きます", robot: "ロボットのボールを置きます",
    remove: "近くの追加したボールを消します" }[action]);
}

function enablePlacement() {
  byId("place-help").hidden = false;
  byId("scene-reset").hidden = false;
  canvas.tabIndex = 0;
  canvas.setAttribute("aria-label", "コート。矢印キーで位置を選び、Enter キーで人のボールを置く");
  const pointAtPointer = event => {
    if (!view) return null;
    const rect = canvas.getBoundingClientRect();
    const v = (event.clientY - rect.top) * view.height / rect.height;
    if (v >= view.edge) return null;
    return {
      x: (view.base - v) / view.scale,
      y: (view.center - (event.clientX - rect.left) * view.width / rect.width) / view.scale
    };
  };
  canvas.addEventListener("pointermove", event => { cursor = pointAtPointer(event); });
  canvas.addEventListener("pointerleave", () => { cursor = null; });
  canvas.addEventListener("blur", () => { cursor = null; });
  canvas.addEventListener("click", event => {
    cursor = pointAtPointer(event);
    editScene(event.shiftKey ? "robot" : "human");
  });
  canvas.addEventListener("contextmenu", event => {
    event.preventDefault();
    cursor = pointAtPointer(event);
    editScene("remove");
  });
  canvas.addEventListener("keydown", event => {
    const moves = { ArrowUp: [.01, 0], ArrowDown: [-.01, 0], ArrowLeft: [0, .01], ArrowRight: [0, -.01] };
    const move = moves[event.key];
    if (!move && event.key !== "Enter" && event.code !== "Space") return;
    event.preventDefault();
    const [x0, x1, y0, y1] = config.court;
    if (!cursor || !inside(cursor, config.court)) cursor = { x: (x0 + x1) / 2, y: (y0 + y1) / 2 };
    if (move) {
      cursor.x = Math.max(x0, Math.min(x1, cursor.x + move[0]));
      cursor.y = Math.max(y0, Math.min(y1, cursor.y + move[1]));
    } else if (!event.repeat) editScene(event.shiftKey ? "robot" : "human");
  });
}

const sampleBalls = [
  { type: 1, x: 1.05, y: .025 },
  { type: 2, x: 1.14, y: .0885 },
  { type: 2, x: .85, y: .138 },
  { type: 3, x: 1.18, y: -.093 },
  { type: 3, x: .92, y: -.134 }
];

function showDemo(phase) {
  clearTimeout(demoTimer);
  const sample = {
    match_id: 1, phase, robot_left: 1, human_left: 1, robot_throws: 2,
    leader: "robot", points: 1, turn: "robot"
  };
  const [x0, x1, y0, y1] = config.supply;
  const supplyBalls = Array.from({ length: sample.robot_left }, (_, i) => ({
    type: 2,
    x: (x0 + x1) / 2 + (i - (sample.robot_left - 1) / 2) * .10,
    y: (y0 + y1) / 2
  }));
  if (phase === "running") {
    demoScene = [...sampleBalls, ...supplyBalls];
    Object.assign(sample, {
      waiting_for: "throw", message: "ロボットがジャックの手前を狙っています",
      target: [.98, -.013], target_reason: "ジャックの手前なら、青いボールを避けて近づけます。",
      throw_style: "pendulum", style_reason: "手前に落として、ジャックの近くまで転がします。"
    });
    demoTimer = setTimeout(() => showDemo("paused"), 5000);
  } else if (phase === "paused") {
    sample.turn = null;
    sample.message = "試合を一時停止しました";
    sample.pause_reason = "一時停止　ボールの位置を確認してください";
    demoTimer = setTimeout(() => showDemo("finished"), 5000);
  } else {
    const finalBalls = sampleBalls.map(ball => ball === sampleBalls[2] ? { ...ball, x: 1.01, y: .103 } : ball);
    demoScene = [...finalBalls, ...supplyBalls];
    Object.assign(sample, { turn: null, points: 2, message: "試合終了。ロボットが 2 点取りました" });
    demoTimer = setTimeout(() => showDemo("running"), 5000);
  }
  setBalls([...demoScene, ...demoPlaced]);
  updateState(sample);
}

async function start() {
  if (demo) {
    config = {
      court: [.60, 1.50, -.50, .50], supply: [-.25, .05, .23, .48], balls_per_team: 6,
      ball_radius: .0375, jack_radius: .0375, robot_color: "red", throw_roll: .08,
      sim_place: true
    };
    connected = true;
    record("人が投げました");
    record("ジャックと両チームのボールを見つけました");
    showDemo("running");
  } else {
    try {
      const response = await fetch("config.json");
      if (!response.ok) throw new Error();
      config = await response.json();
      totals = { robot: config.balls_per_team || 6, human: config.balls_per_team || 6 };
    } catch {
      byId("connection").textContent = "コートの設定を読めません。match_web.launch.py を起動してください";
      byId("connection").hidden = false;
      return;
    }
    connect();
  }
  document.documentElement.dataset.robot = config.robot_color;
  if (config.sim_place) enablePlacement();
  requestAnimationFrame(draw);
}

render();
start();
