"""Web server of the simulator. It only listens on this computer."""

import json
import os
import threading
import time
from dataclasses import asdict
from functools import cache
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from pathlib import Path
from typing import Final

from openmiaou.head import Head
from openmiaou.simulator.head_board import SimulatedHeadBoard
from openmiaou.simulator.session import InvalidStimulusError, Session, parse_stimulus
from openmiaou.simulator.webcam import PICTURE_SIZE, Webcam
from openmiaou.sounds import synthesize, to_wav
from openmiaou.speech import load_recordings
from openmiaou.translations import load_texts
from openmiaou.voice import Sound

ADDRESS: Final = "127.0.0.1"
MAX_BODY: Final = 1024  # bytes
PAGE_FILES: Final = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/main.js": ("main.js", "text/javascript; charset=utf-8"),
    "/drawing.js": ("drawing.js", "text/javascript; charset=utf-8"),
    "/eye-picture.js": ("eye-picture.js", "text/javascript; charset=utf-8"),
    "/geometry.js": ("geometry.js", "text/javascript; charset=utf-8"),
    "/webcam.js": ("webcam.js", "text/javascript; charset=utf-8"),
}
SECURITY_HEADERS: Final = {
    "Content-Security-Policy": (
        "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; "
        "media-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
    ),
    "X-Content-Type-Options": "nosniff",
    "Permissions-Policy": "camera=(self), microphone=(), geolocation=()",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
}


@cache
def _sound_files() -> dict[str, tuple[bytes, str]]:
    return {f"/sounds/{sound}.wav": (to_wav(synthesize(sound)), "audio/wav") for sound in Sound}


class SimulatorServer(ThreadingHTTPServer):
    """HTTP server that shares one simulated head between its requests."""

    daemon_threads = True

    def __init__(
        self,
        port: int,
        session: Session,
        language: str,
        head_board: SimulatedHeadBoard | None = None,
    ) -> None:
        super().__init__((ADDRESS, port), SimulatorHandler)
        self.session = session
        self.webcam = Webcam()
        self.eye_picture: bytes | None = None
        texts = load_texts(language)
        page = files("openmiaou.simulator").joinpath("web")
        self.resources = {
            path: (page.joinpath(name).read_bytes(), content_type)
            for path, (name, content_type) in PAGE_FILES.items()
        }
        recordings = load_recordings(language)
        content = {
            "language": language,
            "texts": texts,
            "recorded": sorted(recordings),
            "head_board": head_board is not None,
        }
        self.resources["/texts.json"] = (
            json.dumps(content).encode(),
            "application/json",
        )
        self.resources |= _sound_files()
        for phrase, recording in recordings.items():
            self.resources[f"/phrases/{phrase}.wav"] = (recording, "audio/wav")

    def run_head_board(self, head_board: SimulatedHeadBoard) -> None:
        """Have the head program draw every new state, forever."""
        while True:
            self.eye_picture = head_board.show(self.session.wait_for_step().state)


class SimulatorHandler(BaseHTTPRequestHandler):
    """Serve the page, stream the head and receive the stimuli."""

    server: SimulatorServer  # pyright: ignore[reportIncompatibleVariableOverride]

    def do_GET(self) -> None:
        """Send a file of the page or the stream of states."""
        if not self._comes_from_this_computer():
            self._send(HTTPStatus.FORBIDDEN)
        elif self.path == "/states":
            self._stream_states()
        elif self.path == "/eye" and self.server.eye_picture is not None:
            self._send(HTTPStatus.OK, self.server.eye_picture, "application/octet-stream")
        elif resource := self.server.resources.get(self.path):
            self._send(HTTPStatus.OK, *resource)
        else:
            self._send(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        """Receive a stimulus or a picture of the webcam."""
        if not self._comes_from_this_computer():
            self._send(HTTPStatus.FORBIDDEN)
        elif self.path == "/stimulus":
            self._receive_stimulus()
        elif self.path == "/picture":
            self._receive_picture()
        else:
            self._send(HTTPStatus.NOT_FOUND)

    def log_message(self, format: str, *args: object) -> None:
        """Stay silent: the page sends many requests."""

    def _receive_stimulus(self) -> None:
        body = self._read_body("application/json", MAX_BODY)
        if body is None:
            return
        try:
            stimulus = parse_stimulus(json.loads(body))
        except (InvalidStimulusError, ValueError, RecursionError):
            self._send(HTTPStatus.BAD_REQUEST)
            return
        self.server.session.receive(stimulus, time.monotonic())
        self._send(HTTPStatus.NO_CONTENT)

    def _receive_picture(self) -> None:
        body = self._read_body("application/octet-stream", PICTURE_SIZE)
        if body is None:
            return
        # Requirements D5 and D8: a late picture is dropped without being looked at.
        if not self.server.session.camera_allowed:
            self._send(HTTPStatus.CONFLICT)
            return
        if len(body) != PICTURE_SIZE:
            self._send(HTTPStatus.BAD_REQUEST)
            return
        now = time.monotonic()
        faces, person = self.server.webcam.look(body, now)
        self.server.session.see(person, now)
        content = json.dumps([asdict(face) for face in faces]).encode()
        self._send(HTTPStatus.OK, content, "application/json")

    def _read_body(self, content_type: str, max_size: int) -> bytes | None:
        """Return the body of the request, or send the reason of the refusal."""
        length = self.headers.get("Content-Length", "")
        # Another website cannot send these types without a permission the server never gives.
        if self.headers.get("Content-Type") != content_type:
            self._send(HTTPStatus.UNSUPPORTED_MEDIA_TYPE)
        elif not (length.isascii() and length.isdigit()):
            self._send(HTTPStatus.LENGTH_REQUIRED)
        elif len(length) > 9 or int(length) > max_size:
            self._send(HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
        else:
            return self.rfile.read(int(length))
        return None

    def _comes_from_this_computer(self) -> bool:
        # Refuses a website whose name was made to point to this computer (DNS rebinding).
        port = self.server.server_address[1]
        return self.headers.get("Host") in (f"{ADDRESS}:{port}", f"localhost:{port}")

    def _send(self, status: HTTPStatus, body: bytes = b"", content_type: str = "") -> None:
        self.send_response(status)
        self._send_security_headers()
        if content_type:
            self.send_header("Content-Type", content_type)
        if status is not HTTPStatus.NO_CONTENT:
            self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_security_headers(self) -> None:
        for name, value in SECURITY_HEADERS.items():
            self.send_header(name, value)

    def _stream_states(self) -> None:
        self.send_response(HTTPStatus.OK)
        self._send_security_headers()
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        try:
            while True:
                state = json.dumps(self.server.session.wait_for_step().to_json())
                self.wfile.write(f"data: {state}\n\n".encode())
        except ConnectionError:
            return  # The page was closed.


def main() -> None:
    """Start the simulator with the settings of the environment."""
    port = int(os.environ.get("OPENMIAOU_SIMULATOR_PORT", "8765"))
    language = os.environ.get("OPENMIAOU_LANGUAGE", "en")
    session = Session(Head())
    program = os.environ.get("OPENMIAOU_HEAD_PREVIEW")
    head_board = SimulatedHeadBoard(Path(program)) if program else None
    server = SimulatorServer(port, session, language, head_board)
    if head_board is not None:
        threading.Thread(target=server.run_head_board, args=(head_board,), daemon=True).start()
    threading.Thread(target=session.run, daemon=True).start()
    print(f"http://{ADDRESS}:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
    finally:
        if head_board is not None:
            head_board.stop()
