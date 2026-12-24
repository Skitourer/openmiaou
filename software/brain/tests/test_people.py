import pytest

from openmiaou.people import HOLD_TIME, Camera, Face, PersonTracker, Sighting
from openmiaou.perception import Direction

CAMERA = Camera(640, 360, 66.0)
AHEAD = Direction(0.0, 0.0)
PERIOD = 0.1


def seen(yaw: float, size: float = 50.0) -> Sighting:
    return Sighting(Direction(yaw, 0.0), size)


def following(yaw: float) -> PersonTracker:
    tracker = PersonTracker()
    tracker.step([seen(yaw)], PERIOD)
    assert tracker.step([seen(yaw)], PERIOD) == Direction(yaw, 0.0)
    return tracker


@pytest.mark.parametrize(
    ("x", "y", "neck", "yaw", "pitch"),
    [
        (320, 180, AHEAD, 0, 0),
        (0, 180, AHEAD, 33, 0),
        (640, 180, AHEAD, -33, 0),
        (320, 180, Direction(20, 30), 20, 30),
        (0, 180, Direction(20, 0), 53, 0),
    ],
)
def test_direction_adds_the_camera_and_the_neck(
    x: float, y: float, neck: Direction, yaw: float, pitch: float
) -> None:
    direction = CAMERA.direction(Face(x, y, 50), neck)
    assert (direction.yaw, direction.pitch) == pytest.approx((yaw, pitch))


def test_top_of_the_picture_is_up() -> None:
    assert CAMERA.direction(Face(320, 0, 50), AHEAD).pitch == pytest.approx(20.06, abs=0.1)


def test_someone_must_be_seen_twice_in_the_same_place() -> None:
    tracker = PersonTracker()
    assert tracker.step([seen(10)], PERIOD) is None
    assert tracker.step([], PERIOD) is None
    assert tracker.step([seen(10)], PERIOD) is None
    assert tracker.step([seen(40)], PERIOD) is None
    assert tracker.step([seen(41)], PERIOD) == Direction(41, 0)


def test_a_new_person_is_the_one_who_looks_largest() -> None:
    tracker = PersonTracker()
    people = [seen(-20, 40), seen(20, 60)]
    tracker.step(people, PERIOD)
    assert tracker.step(people, PERIOD) == Direction(20, 0)


def test_the_robot_stays_with_the_same_person() -> None:
    tracker = following(20)
    for _ in range(50):
        place = tracker.step([seen(-20, 70), seen(20, 50)], PERIOD)
        assert place == Direction(20, 0)


def test_someone_much_closer_attracts_the_robot_after_a_while() -> None:
    tracker = following(20)
    people = [seen(-20, 90), seen(20, 50)]
    first = [tracker.step(people, PERIOD) for _ in range(5)]
    assert first == [Direction(20, 0)] * 5
    place = [tracker.step(people, PERIOD) for _ in range(20)][-1]
    assert place is not None
    assert place.yaw == pytest.approx(-20, abs=0.5)


def test_a_face_hidden_for_a_moment_is_still_looked_at() -> None:
    tracker = following(20)
    assert tracker.step([], HOLD_TIME / 2) == Direction(20, 0)
    assert tracker.step([seen(20)], PERIOD) == Direction(20, 0)
    assert tracker.step([], HOLD_TIME / 2) == Direction(20, 0)
    assert tracker.step([], HOLD_TIME / 2) is None


def test_small_errors_of_the_detector_are_smoothed() -> None:
    tracker = following(0)
    place = tracker.step([seen(2)], 0.05)
    assert place is not None
    assert 0 < place.yaw < 1
