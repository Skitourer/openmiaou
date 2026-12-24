import pytest
from drawn_faces import draw_faces

from openmiaou.face_detector import FaceDetector
from openmiaou.people import Face


def test_drawn_faces_are_found_where_they_are() -> None:
    drawn = [Face(160, 143, 86), Face(450, 197, 36)]
    found = sorted(FaceDetector(640, 360).find(draw_faces(drawn)), key=lambda face: face.x)
    assert len(found) == 2
    for face, expected in zip(found, drawn, strict=True):
        assert (face.x, face.y) == pytest.approx((expected.x, expected.y), abs=4)
        assert face.width == pytest.approx(expected.width, rel=0.25)


def test_an_empty_room_has_no_face() -> None:
    assert FaceDetector(640, 360).find(draw_faces([])) == []
