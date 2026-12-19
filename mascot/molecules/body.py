from mascot.atoms.shapes import path
from mascot.config import BODY_COLOR, OUTLINE_COLOR, OUTLINE_WIDTH

BODY_SHAPE = (
    "M 222 258 "
    "Q 214 166 320 150 "
    "Q 434 146 440 254 "
    "Q 446 306 330 310 "
    "Q 226 308 222 258 "
    "Z"
)


def jelly_body() -> str:
    """Return the mascot´s jelly body."""
    return path(
        d=BODY_SHAPE,
        fill=BODY_COLOR,
        stroke=OUTLINE_COLOR,
        stroke_width=OUTLINE_WIDTH,
    )
