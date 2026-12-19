from mascot.atoms.shapes import path
from mascot.config import BODY_COLOR, OUTLINE_COLOR, OUTLINE_WIDTH, TOE_COLOR

PAWS = [
    (
        "M 232 300 Q 220 314 240 322 Q 262 326 270 308 Z",
        "M 236 314 L 238 320 M 246 316 L 246 322 M 256 314 L 254 320",
    ),
    (
        "M 318 304 Q 304 320 326 328 Q 352 332 360 312 Z",
        "M 322 320 L 324 326 M 332 322 L 332 328 M 342 320 L 340 326",
    ),
]


def paw(shape: str, toes_shape: str) -> str:
    """Return one front paw with toe lines."""
    pad = path(
        d=shape,
        fill=BODY_COLOR,
        stroke=OUTLINE_COLOR,
        stroke_width=OUTLINE_WIDTH,
    )
    toes = path(d=toes_shape, fill="none", stroke=TOE_COLOR, stroke_width=2)
    return pad + toes


def paws() -> str:
    """Return both front paws."""
    return "".join(paw(shape, toes) for shape, toes in PAWS)
