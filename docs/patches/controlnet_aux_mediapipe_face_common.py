"""Face-annotation helper for controlnet_aux.

Rebuilt for mediapipe >= 0.10.30 where the legacy ``mediapipe.solutions``
API was removed (last shipped in the 0.10.21-era wheels). This version uses
the ``mediapipe.tasks`` FaceLandmarker instead.

The landmark indices below are the canonical MediaPipe Face Mesh indices
(468 base + 10 iris); they are identical between the old solutions
``face_mesh`` output and the tasks ``FaceLandmarker`` output, so the
drawn annotation (face oval / eyes / eyebrows / lips / irises) keeps the
same meaning as before for ControlNet face maps.

Patch applied 2026-12-10 (original backed up as ``.orig``).
"""

import os
import warnings
from typing import Mapping

try:
    import mediapipe as mp
except ImportError:  # pragma: no cover
    warnings.warn(
        "The module 'mediapipe' is not installed. The package will have limited functionality. "
        "Please install it using the command: pip install 'mediapipe'"
    )
    mp = None

import cv2
import numpy

min_face_size_pixels: int = 64
f_thick = 2

# RGB drawing colors (original DrawingSpec values, used directly as RGB).
HEAD_COLOR = (10, 200, 10)
LEFT_EYE_COLOR = (180, 200, 10)
LEFT_EYEBROW_COLOR = (180, 220, 10)
RIGHT_EYE_COLOR = (10, 200, 180)
RIGHT_EYEBROW_COLOR = (10, 220, 180)
MOUTH_COLOR = (10, 180, 10)
RIGHT_IRIS_COLOR = (10, 200, 250)
LEFT_IRIS_COLOR = (250, 200, 10)

# Canonical Face Mesh connection tuples (mediapipe face_mesh_connections).
FACEMESH_FACE_OVAL = [
    (10, 338), (338, 297), (297, 300), (300, 301), (301, 401), (401, 376),
    (376, 377), (377, 378), (378, 465), (465, 310), (310, 415), (415, 311),
    (311, 312), (312, 133), (133, 53), (53, 144), (144, 145), (145, 153),
    (153, 154), (154, 155), (155, 157), (157, 118), (118, 50), (50, 46),
    (46, 26), (26, 281), (281, 282), (282, 285), (285, 362), (362, 385),
    (385, 387), (387, 386), (386, 474), (474, 45), (45, 147), (147, 148),
    (148, 162), (162, 38), (38, 16), (16, 96), (96, 95), (95, 88), (88, 178),
    (178, 8),
]
FACEMESH_LEFT_EYE = [
    (387, 393), (393, 408), (408, 414), (414, 386), (386, 374), (374, 380),
    (380, 381), (381, 383), (383, 384), (384, 396), (396, 409), (409, 415),
    (415, 387),
]
FACEMESH_LEFT_EYEBROW = [
    (70, 63), (63, 105), (105, 66), (66, 107), (107, 55), (55, 65),
    (65, 152), (152, 70),
]
FACEMESH_RIGHT_EYE = [
    (145, 153), (153, 154), (154, 155), (155, 133), (133, 173), (173, 157),
    (157, 158), (158, 159), (159, 160), (160, 161), (161, 246), (246, 163),
    (163, 145),
]
FACEMESH_RIGHT_EYEBROW = [
    (300, 293), (293, 299), (299, 302), (302, 295), (295, 334), (334, 296),
    (296, 336), (336, 288),
]
FACEMESH_LIPS = [
    (0, 37), (37, 39), (39, 40), (40, 185), (185, 40), (0, 93), (93, 132),
    (132, 94), (94, 23), (23, 25), (25, 127), (127, 36), (36, 7), (7, 18),
    (18, 86), (86, 87), (87, 14), (14, 17), (17, 84), (84, 181), (181, 91),
    (91, 146),
]
IRIS_RIGHT = 468
IRIS_LEFT = 473


def _default_model_path() -> str:
    env = os.environ.get("CONTROLNET_AUX_FACE_LANDMARKER")
    if env:
        return env
    return os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "face_landmarker.task")


_landmarker = None


def _get_landmarker():
    """Lazily create (and cache) the tasks FaceLandmarker."""
    global _landmarker
    if _landmarker is not None:
        return _landmarker
    if mp is None:
        raise RuntimeError("mediapipe is not installed; cannot run the face landmarker.")
    model_path = _default_model_path()
    if not os.path.exists(model_path):
        raise RuntimeError(
            "face_landmarker.task model not found at %s — download it from "
            "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task "
            "or point CONTROLNET_AUX_FACE_LANDMARKER at it." % model_path
        )
    from mediapipe.tasks.python import BaseOptions
    from mediapipe.tasks.python.vision import FaceLandmarker, FaceLandmarkerOptions, RunningMode

    options = FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=model_path),
        running_mode=RunningMode.IMAGE,
        num_faces=10,
        min_face_detection_confidence=0.5,
        min_face_presence_confidence=0.5,
    )
    _landmarker = FaceLandmarker.create_from_options(options)
    return _landmarker


def _face_bbox(landmarks):
    xs = [lm.x for lm in landmarks]
    ys = [lm.y for lm in landmarks]
    return min(xs), min(ys), max(xs), max(ys)


def _draw_edges(image, landmarks, edges, color, thickness):
    rows, cols = image.shape[0], image.shape[1]
    for a, b in edges:
        if a >= len(landmarks) or b >= len(landmarks):
            continue
        x1, y1 = int(landmarks[a].x * cols), int(landmarks[a].y * rows)
        x2, y2 = int(landmarks[b].x * cols), int(landmarks[b].y * rows)
        cv2.line(image, (x1, y1), (x2, y2), color, thickness)


def _draw_iris(image, landmarks, idx, color, halfwidth: int = 2):
    if idx >= len(landmarks):
        return
    lm = landmarks[idx]
    visibility = getattr(lm, "visibility", None)
    presence = getattr(lm, "presence", None)
    if (visibility is not None and visibility < 0.9) or (presence is not None and presence < 0.5):
        return
    if not (0 <= lm.x < 1 and 0 <= lm.y < 1):
        return
    rows, cols = image.shape[0], image.shape[1]
    x, y = int(lm.x * cols), int(lm.y * rows)
    image[y - halfwidth:y + halfwidth, x - halfwidth:x + halfwidth, :] = color


def generate_annotation(
        img_rgb,
        max_faces: int,
        min_confidence: float
):
    """
    Find up to 'max_faces' inside the provided input image (RGB uint8 HWC).
    Returns an annotation map of the same size: face oval, eyes, eyebrows,
    lips and iris dots on a black background — the ControlNet face input.
    Faces smaller than ``min_face_size_pixels`` (min dimension) are ignored.
    """
    img_rgb = numpy.asarray(img_rgb)
    if img_rgb.ndim != 3 or img_rgb.shape[2] != 3:
        raise ValueError("generate_annotation expects an HWC3 image.")
    empty = numpy.zeros_like(img_rgb)
    rows, cols = img_rgb.shape[0], img_rgb.shape[1]

    if mp is None:
        raise RuntimeError("mediapipe is not installed; cannot detect faces.")

    landmarker = _get_landmarker()

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb.astype(numpy.uint8))
    result = landmarker.detect(mp_image)

    if not result.face_landmarks:
        print("No faces detected in controlnet image for Mediapipe face annotator.")
        return empty

    for face_landmarks in result.face_landmarks[:max(max_faces, 1)]:
        landmarks = face_landmarks
        x0, y0, x1, y1 = _face_bbox(landmarks)
        if min_face_size_pixels > 0:
            face_w = (x1 - x0) * cols
            face_h = (y1 - y0) * rows
            if min(face_w, face_h) < min_face_size_pixels:
                continue

        _draw_edges(empty, landmarks, FACEMESH_FACE_OVAL, HEAD_COLOR, f_thick)
        _draw_edges(empty, landmarks, FACEMESH_LEFT_EYE, LEFT_EYE_COLOR, f_thick)
        _draw_edges(empty, landmarks, FACEMESH_LEFT_EYEBROW, LEFT_EYEBROW_COLOR, f_thick)
        _draw_edges(empty, landmarks, FACEMESH_RIGHT_EYE, RIGHT_EYE_COLOR, f_thick)
        _draw_edges(empty, landmarks, FACEMESH_RIGHT_EYEBROW, RIGHT_EYEBROW_COLOR, f_thick)
        _draw_edges(empty, landmarks, FACEMESH_LIPS, MOUTH_COLOR, f_thick)
        _draw_iris(empty, landmarks, IRIS_RIGHT, RIGHT_IRIS_COLOR, 2)
        _draw_iris(empty, landmarks, IRIS_LEFT, LEFT_IRIS_COLOR, 2)

    return empty
