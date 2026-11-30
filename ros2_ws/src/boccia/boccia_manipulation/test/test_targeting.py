"""targeting.py のテスト (ROS を起動せずに動く)."""

import csv
import math

import pytest
from boccia_manipulation.targeting import TableEntry, aim, make_entries, reach_range

# 速さに比例して遠くへ飛び、いつも左に 2 cm ずれる、という作りものの表
TABLE = [
    TableEntry('overhand', 0.0, 1.0, 0.20, 0.02, 0.010, 3),
    TableEntry('overhand', 0.0, 1.5, 0.30, 0.02, 0.012, 3),
    TableEntry('underhand', 0.0, 0.6, 0.28, -0.01, 0.006, 3),
    TableEntry('underhand', 0.0, 0.8, 0.36, -0.01, 0.008, 3),
]


def landing(entry_like, speed, direction):
    """作りものの表どおりに飛ぶとしたときの落下位置 (向き direction で投げる)."""
    curve = sorted((e for e in TABLE if e.style == entry_like), key=lambda e: e.speed)
    a, b = curve
    t = (speed - a.speed) / (b.speed - a.speed)
    f, s = a.forward + (b.forward - a.forward) * t, a.side + (b.side - a.side) * t
    c, sn = math.cos(direction), math.sin(direction)
    return f * c - s * sn, f * sn + s * c


@pytest.mark.parametrize('target', [(0.25, 0.0), (0.22, 0.08), (0.20, -0.12)])
def test_overhand_hits_target(target):
    a = aim(TABLE, *target, styles=('overhand',))
    assert a.style == 'overhand'
    x, y = landing('overhand', a.speed, a.direction)
    # 速さと横のずれの角度を別々に補間するので、ぴったりではない (1 mm 以内)
    assert math.hypot(x - target[0], y - target[1]) < 0.001


def test_side_offset_is_cancelled_by_turning():
    a = aim(TABLE, 0.25, 0.0, styles=('overhand',))
    assert a.direction < 0          # 左にずれるので、少し右に向けて投げる


def test_chooses_smaller_spread():
    # 0.29 m は両方の投げ方で届く. 下投げの方がばらつきが小さい
    assert aim(TABLE, 0.29, 0.0).style == 'underhand'
    assert aim(TABLE, 0.29, 0.0, styles=('overhand',)).style == 'overhand'


def test_out_of_range_is_none():
    assert aim(TABLE, 0.45, 0.0) is None
    assert aim(TABLE, 0.10, 0.0) is None
    assert reach_range(TABLE, ('overhand',)) == pytest.approx((math.hypot(0.2, 0.02), math.hypot(0.3, 0.02)))


def test_make_entries_rotates_back_and_skips_failures():
    rows = [
        # 向き 90° で投げて (0, 0.3) に落ちた = 向き 0 なら (0.3, 0)
        {'style': 'overhand', 'release_tilt': '0.0', 'speed': '1.5', 'lead': '0.0', 'success': 'True',
         'landing_x': '0.0', 'landing_y': '0.3', 'final_x': '0.0', 'final_y': '0.34',
         'direction': str(math.pi / 2)},
        {'style': 'overhand', 'release_tilt': '0.0', 'speed': '1.5', 'lead': '0.0', 'success': 'True',
         'landing_x': '0.32', 'landing_y': '0.0', 'final_x': '0.36', 'final_y': '0.0', 'direction': '0.0'},
        {'style': 'overhand', 'release_tilt': '0.0', 'speed': '1.5', 'lead': '0.0', 'success': 'False',
         'landing_x': 'nan', 'landing_y': 'nan', 'final_x': '0.1', 'final_y': '-0.3', 'direction': '0.0'},
    ]
    (e,) = make_entries(rows, 'landing')
    assert e.count == 2
    assert e.forward == pytest.approx(0.31) and e.side == pytest.approx(0.0, abs=1e-9)
    assert e.spread == pytest.approx(0.01)
    (e,) = make_entries(rows)                       # 止まった位置 (転がった分も入る)
    assert e.forward == pytest.approx(0.35)


def test_make_entries_uses_only_ok_rows_with_selected_position():
    rows = list(csv.DictReader([
        'style,release_tilt,speed,success,landing_x,landing_y,final_x,final_y,status',
        'overhand,0.0,1.5,True,nan,nan,0.34,0.02,ok',
        'overhand,0.0,1.5,True,0.30,0.0,0.36,0.0,timeout',
        'overhand,0.0,1.5,True,0.30,0.0,0.36,0.0,throw_failed',
        'overhand,0.0,1.5,True,0.30,0.0,0.36,0.0,not_found',
        'overhand,0.0,1.5,True,0.30,0.0,0.36,0.0,ambiguous',
        'overhand,0.0,1.5,True,nan,nan,nan,0.0,ok',
        'overhand,0.0,1.5,True,nan,nan,0.36,nan,ok',
    ]))
    (entry,) = make_entries(rows, 'final')
    assert entry.count == 1
    assert (entry.forward, entry.side) == pytest.approx((0.34, 0.02))
    assert make_entries(rows, 'landing') == []
