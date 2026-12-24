import random
from itertools import pairwise

from openmiaou.emotion import Emotion
from openmiaou.head import Head, HeadState
from openmiaou.limits import (
    EAR_LIMIT,
    EYE_PITCH_LIMIT,
    EYE_YAW_LIMIT,
    NECK_MAX_ACCELERATION,
    NECK_MAX_SPEED,
    NECK_PITCH_MAX,
    NECK_PITCH_MIN,
    NECK_YAW_LIMIT,
)
from openmiaou.perception import Command, Direction, Perception
from openmiaou.voice import Phrase, Sound

STEP = 1 / 30
NOBODY = Perception()
PERSON = Perception(person=Direction(40.0, 15.0))


def run(head: Head, perception: Perception, seconds: float) -> list[HeadState]:
    return [head.step(perception, STEP) for _ in range(round(seconds / STEP))]


def phrases(states: list[HeadState]) -> list[Phrase | None]:
    return [state.utterance.phrase for state in states if state.utterance]


def sounds(states: list[HeadState]) -> list[Sound | None]:
    return [state.utterance.sound for state in states if state.utterance]


def test_head_and_eyes_settle_on_a_person() -> None:
    gaze = run(Head(1), PERSON, 3)[-1].gaze
    assert abs(gaze.neck.yaw + gaze.eyes.yaw - 40) < 0.5
    assert abs(gaze.neck.pitch + gaze.eyes.pitch - 15) < 0.5
    assert abs(gaze.eyes.yaw) < 2


def test_eyes_move_before_the_neck() -> None:
    gaze = run(Head(1), PERSON, 0.1)[-1].gaze
    assert gaze.eyes.yaw > 5 * gaze.neck.yaw


def test_neck_does_not_overshoot() -> None:
    states = run(Head(1), PERSON, 5)
    assert max(state.gaze.neck.yaw for state in states) < 40.5


def random_perception(generator: random.Random) -> Perception:
    seen = generator.random() < 0.7
    direction = Direction(generator.uniform(-400, 400), generator.uniform(-400, 400))
    return Perception(
        person=direction if seen else None,
        loud_noise=generator.random() < 0.3,
        spoken_to=generator.random() < 0.3,
        petted=generator.random() < 0.5,
        command=generator.choice([None, None, None, *Command]),
    )


def test_limits_hold_whatever_happens() -> None:
    generator = random.Random(7)
    head = Head(7)
    states: list[HeadState] = []
    for _ in range(600):
        perception = random_perception(generator)
        states += run(head, perception, generator.uniform(0.03, 0.6))
    for state in states:
        assert abs(state.gaze.neck.yaw) <= NECK_YAW_LIMIT
        assert NECK_PITCH_MIN <= state.gaze.neck.pitch <= NECK_PITCH_MAX
        assert abs(state.gaze.eyes.yaw) <= EYE_YAW_LIMIT
        assert abs(state.gaze.eyes.pitch) <= EYE_PITCH_LIMIT
        assert abs(state.expression.ear_left) <= EAR_LIMIT
        assert abs(state.expression.ear_right) <= EAR_LIMIT
        assert 0 <= state.expression.upper_lid <= 1
    yaws = [state.gaze.neck.yaw for state in states]
    speeds = [(after - before) / STEP for before, after in pairwise(yaws)]
    assert max(map(abs, speeds)) <= NECK_MAX_SPEED + 1e-6
    # Reaching the end of travel may stop the joint at once, so those instants are left out.
    for index, (before, after) in enumerate(pairwise(speeds)):
        if abs(yaws[index + 2]) < NECK_YAW_LIMIT:
            assert abs(after - before) <= NECK_MAX_ACCELERATION * STEP + 1e-6


def test_eyes_never_flash_more_than_three_times_per_second() -> None:
    # Requirement S2. The eyes closing counts as one flash.
    generator = random.Random(3)
    head = Head(3)
    states: list[HeadState] = []
    for _ in range(600):
        states += run(head, random_perception(generator), generator.uniform(0.03, 0.6))
    closed = [state.expression.upper_lid < 0.2 for state in states]
    closings = [index for index, pair in enumerate(pairwise(closed)) if pair == (False, True)]
    assert closings
    for first, fourth in zip(closings, closings[3:], strict=False):
        assert (fourth - first) * STEP > 1


def test_long_pause_does_not_make_the_head_jump() -> None:
    head = Head(1)
    run(head, NOBODY, 0.5)
    before = head.step(PERSON, STEP).gaze.neck.yaw
    after = head.step(PERSON, 3600).gaze.neck.yaw
    assert abs(after - before) <= NECK_MAX_SPEED * 0.1


def test_emotions_follow_events() -> None:
    head = Head(1)
    assert run(head, NOBODY, 2)[-1].emotion is Emotion.CALM
    assert run(head, PERSON, 1)[-1].emotion is Emotion.CURIOUS
    assert run(head, Perception(petted=True), 4)[-1].emotion is Emotion.HAPPY


def test_noise_surprises_then_scares_when_repeated() -> None:
    head = Head(1)
    noise = Perception(loud_noise=True)
    assert head.step(noise, STEP).emotion is Emotion.SURPRISED
    head.step(noise, STEP)
    assert run(head, NOBODY, 2)[-1].emotion is Emotion.SCARED
    assert run(head, NOBODY, 30)[-1].emotion is Emotion.CALM


def test_left_alone_it_gets_drowsy_and_never_negative() -> None:
    states = run(Head(1), NOBODY, 120)
    assert states[-1].emotion is Emotion.DROWSY
    assert {state.emotion for state in states} == {Emotion.CALM, Emotion.DROWSY}


def test_introduces_itself_as_a_robot_once() -> None:
    head = Head(1)
    first = run(head, PERSON, 5)
    run(head, NOBODY, 40)
    second = run(head, PERSON, 5)
    assert phrases(first) == [Phrase.INTRODUCTION]
    assert sounds(second) == [Sound.MEOW]
    assert phrases(second) == [None]


def test_does_not_greet_again_after_a_short_absence() -> None:
    head = Head(1)
    run(head, PERSON, 2)
    run(head, NOBODY, 5)
    assert sounds(run(head, PERSON, 5)) == []


def test_purrs_without_overlap_and_speaks_once_per_petting() -> None:
    states = run(Head(1), Perception(petted=True), 10)
    assert sounds(states) == [Sound.PURR] * 5
    assert phrases(states).count(Phrase.ENJOYS_PETTING) == 1


def test_answers_with_a_trill() -> None:
    head = Head(1)
    assert head.step(Perception(spoken_to=True), STEP).utterance is not None
    assert head.step(Perception(spoken_to=True), STEP).utterance is None


def test_guest_mode_ignores_camera_and_microphone_but_not_touch() -> None:
    head = Head(1)
    entering = head.step(Perception(command=Command.GUEST_ON), STEP)
    assert phrases([entering]) == [Phrase.GUEST_ON]
    seen = Perception(person=Direction(60, 30), loud_noise=True, spoken_to=True)
    states = run(head, seen, 5)
    assert not any(state.recording_indicator for state in states)
    assert not any(state.utterance for state in states)
    assert {state.emotion for state in states} == {Emotion.CALM}
    assert sounds(run(head, Perception(petted=True), 0.1)) == [Sound.PURR]


def test_modes_give_the_same_result_with_and_without_a_person() -> None:
    # Nothing from the camera may leak into the behaviour, not even through random numbers.
    for command in (Command.SLEEP, Command.GUEST_ON):
        watched, alone = Head(5), Head(5)
        watched.step(Perception(command=command), STEP)
        alone.step(Perception(command=command), STEP)
        assert run(watched, PERSON, 20) == run(alone, NOBODY, 20)


def test_sleep_closes_the_eyes_and_keeps_quiet() -> None:
    head = Head(1)
    assert phrases([head.step(Perception(command=Command.SLEEP), STEP)]) == [Phrase.GOOD_NIGHT]
    states = run(head, Perception(petted=True, loud_noise=True), 5)
    assert states[-1].expression.upper_lid == 0
    assert states[-1].emotion is Emotion.ASLEEP
    assert not any(state.utterance or state.recording_indicator for state in states)


def test_waking_up_does_not_end_the_guest_mode() -> None:
    head = Head(1)
    for command in (Command.GUEST_ON, Command.SLEEP, Command.WAKE):
        state = head.step(Perception(command=command), STEP)
    assert not state.recording_indicator
    assert not head.mode.camera_and_microphone_on
    assert head.step(Perception(command=Command.GUEST_OFF), STEP).recording_indicator


def test_repeated_command_says_nothing() -> None:
    assert Head(1).step(Perception(command=Command.WAKE), STEP).utterance is None
