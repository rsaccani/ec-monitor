"""The turn a receiver works out from two fixes, by their courses alone and with their positions."""
import collections
import math

import pytest

import sources

SPEED = 10.0                    # m/s
S = (46.0, 9.0, 0.0)            # the later fix: position and course


def earlier(rate, gap):
    """Position and course `gap` seconds before S on a steady turn at `rate` deg/s."""
    lat, lon = sources._arc(S[0], S[1], S[2], SPEED, rate, -gap)
    return lat, lon, (S[2] - rate * gap) % 360


def worked_out(rate, gap, shift=(0.0, 0.0)):
    lat, lon, course = earlier(rate, gap)
    lat += math.degrees(shift[1] / sources.EARTH_R)
    lon += math.degrees(shift[0] / (sources.EARTH_R * math.cos(math.radians(lat))))
    short = (S[2] - course + 540) % 360 - 180
    return short / gap, sources.turn_through_position(short, gap, S[0], S[1], S[2], SPEED, lat, lon)


@pytest.mark.parametrize("rate", [15.0, -15.0, 18.0, -13.0])
@pytest.mark.parametrize("gap", [8, 16, 32])
def test_positions_recover_the_turn(rate, gap):
    assert worked_out(rate, gap)[1] == pytest.approx(rate)


def test_courses_alone_turn_the_wrong_way_past_half_a_circle():
    short, with_positions = worked_out(15.0, 16)
    assert short == pytest.approx(-7.5)             # 240 degrees right read as 120 left
    assert with_positions == pytest.approx(15.0)


def test_short_gap_leaves_the_shorter_way():
    short, with_positions = worked_out(15.0, 4)
    assert short == with_positions == pytest.approx(15.0)


def test_small_position_error_does_not_change_the_side():
    assert worked_out(15.0, 16, shift=(10.0, -10.0))[1] == pytest.approx(15.0)


def test_change_of_course_too_fast_for_any_turn_keeps_the_shorter_way():
    assert sources.turn_through_position(100, 2, S[0], S[1], S[2], SPEED, 46.0, 9.0) == 50


def test_scored_on_the_same_instants_as_the_others():
    tracker = sources.SourceTracker(lambda line: None, lambda: None, lambda s: False)
    for t in range(60):
        lat, lon = sources._arc(S[0], S[1], S[2], SPEED, 15.0, t)
        tracker.record_prediction("2026-12", "OGFLR", 7, "k", (1000 + t, lat, lon, 15.0 * t % 360, SPEED / 0.514444, 5.0))
    n, total = collections.Counter(), collections.Counter()
    for (_, _, _, horizon, circling, name), row in tracker.prediction.items():
        if horizon == 10 and circling:
            n[name] += row[-2]
            total[name] += row[-1]
    for g in sources.LOSS_GAPS:
        assert n["derived_pos_g%d" % g] == n["derived_g%d" % g] == n["transmitted_g%d" % g] > 0
    assert total["derived_pos_g16"] / n["derived_pos_g16"] < 1
    assert total["derived_g16"] / n["derived_g16"] == pytest.approx(139, abs=1)
