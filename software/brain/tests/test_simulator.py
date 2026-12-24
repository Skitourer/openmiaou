import http.client
import json
import threading
import time
from collections.abc import Iterator

import cv2
import pytest
from drawn_faces import draw_faces

from openmiaou.head import Head
from openmiaou.people import Face
from openmiaou.perception import Command, Direction, Perception
from openmiaou.simulator.server import ADDRESS, SimulatorServer
from openmiaou.simulator.session import InvalidStimulusError, Session, parse_stimulus

JSON_TYPE = {"Content-Type": "application/json"}
PICTURE_TYPE = {"Content-Type": "application/octet-stream"}


@pytest.fixture
def server() -> Iterator[SimulatorServer]:
    server = SimulatorServer(0, Session(Head(1)), "fr")
    thread = threading.Thread(target=server.serve_forever, args=(0.01,))
    thread.start()
    yield server
    server.shutdown()
    server.server_close()
    thread.join()


def request(
    server: SimulatorServer,
    method: str,
    path: str,
    body: str | bytes | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[http.client.HTTPResponse, bytes]:
    connection = http.client.HTTPConnection(ADDRESS, server.server_address[1], timeout=5)
    connection.request(method, path, body, headers or {})
    response = connection.getresponse()
    content = response.read()
    connection.close()
    return response, content


@pytest.mark.parametrize(
    "path",
    [
        "/",
        "/main.js",
        "/drawing.js",
        "/eye-picture.js",
        "/geometry.js",
        "/webcam.js",
        "/style.css",
        "/sounds/meow.wav",
    ],
)
def test_page_files_are_served_with_security_headers(server: SimulatorServer, path: str) -> None:
    response, content = request(server, "GET", path)
    assert response.status == 200
    assert content
    assert "default-src 'none'" in response.headers["Content-Security-Policy"]
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_texts_are_in_the_chosen_language(server: SimulatorServer) -> None:
    data = json.loads(request(server, "GET", "/texts.json")[1])
    assert data["language"] == "fr"
    assert data["texts"]["emotion.calm"] == "Calme"
    for phrase in data["recorded"]:
        assert request(server, "GET", f"/phrases/{phrase}.wav")[1].startswith(b"RIFF")


@pytest.mark.parametrize("path", ["/server.py", "/../server.py", "/sounds/none.wav"])
def test_other_paths_are_not_found(server: SimulatorServer, path: str) -> None:
    assert request(server, "GET", path)[0].status == 404


def test_other_host_names_are_refused(server: SimulatorServer) -> None:
    headers = {"Host": "example.org"}
    assert request(server, "GET", "/", headers=headers)[0].status == 403
    assert request(server, "POST", "/stimulus", "{}", headers | JSON_TYPE)[0].status == 403


def test_command_reaches_the_head(server: SimulatorServer) -> None:
    response, _ = request(server, "POST", "/stimulus", '{"command": "sleep"}', JSON_TYPE)
    assert response.status == 204
    assert server.session.step(0.0, 0.03).state.mode.asleep


@pytest.mark.parametrize(
    ("body", "headers", "status"),
    [
        ("{}", {"Content-Type": "text/plain"}, 415),
        ("{", JSON_TYPE, 400),
        ("[]", JSON_TYPE, 400),
        ("[" * 1000, JSON_TYPE, 400),
        (" " * 2000, JSON_TYPE, 413),
        ("{}", JSON_TYPE | {"Content-Length": "-1"}, 411),
        ("{}", JSON_TYPE | {"Content-Length": "0000000009999"}, 413),
    ],
)
def test_bad_requests_are_refused(
    server: SimulatorServer, body: str, headers: dict[str, str], status: int
) -> None:
    assert request(server, "POST", "/stimulus", body, headers)[0].status == status


def picture_of(faces: list[Face]) -> bytes:
    return cv2.cvtColor(draw_faces(faces), cv2.COLOR_BGR2RGBA).tobytes()


def test_the_head_turns_to_the_face_seen_by_the_webcam(server: SimulatorServer) -> None:
    picture = picture_of([Face(160, 143, 86)])
    for _ in range(2):
        response, content = request(server, "POST", "/picture", picture, PICTURE_TYPE)
        assert response.status == 200
        assert len(json.loads(content)) == 1
    now = time.monotonic()
    server.session.receive(Perception(person=Direction(-40, 0)), now)
    gaze = [server.session.step(now, 0.03).state.gaze for _ in range(60)][-1]
    assert gaze.neck.yaw + gaze.eyes.yaw == pytest.approx(18, abs=2)


def test_pictures_are_refused_when_the_camera_is_off(server: SimulatorServer) -> None:
    server.session.receive(Perception(command=Command.GUEST_ON), 0.0)
    server.session.step(0.0, 0.03)
    response, content = request(server, "POST", "/picture", picture_of([]), PICTURE_TYPE)
    assert (response.status, content) == (409, b"")


@pytest.mark.parametrize(("size", "status"), [(10, 400), (640 * 360 * 4 + 1, 413)])
def test_pictures_of_another_size_are_refused(
    server: SimulatorServer, size: int, status: int
) -> None:
    assert request(server, "POST", "/picture", bytes(size), PICTURE_TYPE)[0].status == status


def test_the_pointer_is_used_again_when_the_webcam_stops() -> None:
    session = Session(Head(1))
    session.see(Direction(30, 0), 0.0)
    session.receive(Perception(person=Direction(-30, 0)), 1.0)
    assert session.step(0.5, 0.1).state.gaze.eyes.yaw > 0
    gaze = [session.step(1.5, 0.1).state.gaze for _ in range(30)][-1]
    assert gaze.neck.yaw + gaze.eyes.yaw == pytest.approx(-30, abs=1)


def test_states_are_streamed(server: SimulatorServer) -> None:
    connection = http.client.HTTPConnection(ADDRESS, server.server_address[1], timeout=5)
    connection.request("GET", "/states")
    response = connection.getresponse()
    line = response.readline()
    connection.close()
    response.close()
    state = json.loads(line.removeprefix(b"data: "))
    assert state["emotion"] == "calm"
    assert state["recording_indicator"] is True


@pytest.mark.parametrize(
    "data",
    [
        None,
        {"image": "x"},
        {"petted": 1},
        {"command": "dance"},
        {"command": ["sleep"]},
        {"person": 3},
        {"person": {"yaw": True, "pitch": 0}},
        {"person": {"yaw": float("nan"), "pitch": 0}},
        {"person": {"yaw": 10**400, "pitch": 0}},
    ],
)
def test_invalid_stimuli_are_refused(data: object) -> None:
    with pytest.raises(InvalidStimulusError):
        parse_stimulus(data)


def test_person_is_kept_inside_the_view() -> None:
    assert parse_stimulus({"person": {"yaw": 200, "pitch": -90}}).person == Direction(90, -45)


def test_commands_survive_a_flood_of_events() -> None:
    session = Session(Head(1))
    session.receive(Perception(command=Command.GUEST_ON), 0.0)
    for _ in range(500):
        session.receive(Perception(loud_noise=True), 0.0)
    assert session.step(0.0, 0.03).state.mode.guest


def test_person_is_forgotten_when_the_page_is_gone() -> None:
    session = Session(Head(1))
    session.receive(Perception(petted=True), 0.0)
    first = session.step(0.1, 0.03).utterance_number
    numbers = [session.step(10.0 + index * 0.03, 0.03).utterance_number for index in range(200)]
    assert first == numbers[-1] == 1
