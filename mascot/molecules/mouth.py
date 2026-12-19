from mascot.atoms.shapes import path
from mascot.config import MOUTH_COLOR, MOUTH_OUTLINE_COLOR, NOSE_COLOR, OUTLINE_WIDTH, TONGUE_COLOR

NOSE_SHAPE = "M 331 248 Q 335 245 339 248 Q 335 253 331 248 Z"
MOUTH_SHAPE = "M 318 258 Q 326 264 335 256 Q 344 264 352 258 Q 350 280 335 282 Q 320 280 318 258 Z"
TONGUE_SHAPE = "M 326 274 Q 335 266 344 274 Q 342 281 335 282 Q 328 281 326 274 Z"


def mouth() -> str:
    """Return the tiny nose and the happy open mouth with its tongue."""
    nose = path(d=NOSE_SHAPE, fill=NOSE_COLOR)
    open_mouth = path(
        d=MOUTH_SHAPE,
        fill=MOUTH_COLOR,
        stroke=MOUTH_OUTLINE_COLOR,
        stroke_width=OUTLINE_WIDTH,
    )
    tongue = path(d=TONGUE_SHAPE, fill=TONGUE_COLOR)
    return nose + open_mouth + tongue
