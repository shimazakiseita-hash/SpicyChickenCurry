"""球の並びと届く距離から投げ方を選ぶ."""

import math

from boccia_manipulation.targeting import SIDEARM_RADIUS, sidearm_tangent


def choose_style(target, jack, balls, reach_by_style, court, *, near_threshold=0.95,
                 ball_diameter=0.075, sidearm_radius=SIDEARM_RADIUS):
    """狙いと球の座標は (x, y)、コートは (x_min, x_max, y_min, y_max) [m]."""
    distance = math.hypot(*target)
    xmin, xmax, ymin, ymax = court
    obstacles = [p for p in balls if xmin <= p[0] <= xmax and ymin <= p[1] <= ymax]
    if jack is not None:
        obstacles.append(jack)

    def reaches(style):
        bounds = reach_by_style.get(style)
        return bounds is not None and bounds[0] <= distance <= bounds[1]

    def blocked(start):
        dx, dy = target[0] - start[0], target[1] - start[1]
        length2 = dx * dx + dy * dy
        for x, y in obstacles:
            px, py = x - start[0], y - start[1]
            t = (px * dx + py * dy) / length2 if length2 else 0.0
            t = max(0.0, min(1.0, t))
            if math.hypot(px - t * dx, py - t * dy) <= ball_diameter / 2:
                return True
        return False

    if reaches('sidearm') and blocked((0.0, 0.0)):
        tangent = sidearm_tangent(*target, sidearm_radius)
        if tangent is not None:
            direction, _ = tangent
            release = (sidearm_radius * math.sin(direction), -sidearm_radius * math.cos(direction))
            if not blocked(release):
                return 'sidearm', '手前の球をよけて横から'
    if distance < near_threshold and reaches('pendulum'):
        return 'pendulum', '近いので、ふわっと下投げ'
    if reaches('overhand'):
        return 'overhand', '遠いので上投げ'
    return None, '狙いに合う投げ方がありません'
