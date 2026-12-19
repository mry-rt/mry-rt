from mascot.atoms.shapes import path
from mascot.config import BODY_COLOR, EAR_INNER_COLOR, OUTLINE_COLOR, OUTLINE_WIDTH

LEFT_EAR_OUTER = "M 262 186 Q 258 128 272 104 Q 300 124 316 156 Z"
LEFT_EAR_INNER = "M 270 168 Q 268 134 276 118 Q 294 134 304 158 Z"
RIGHT_EAR_OUTER = "M 372 154 Q 392 120 418 104 Q 430 132 424 186 Z"
RIGHT_EAR_INNER = "M 384 156 Q 398 132 414 118 Q 420 140 416 168 Z"


def ear(outer_shape: str, inner_shape: str) -> str:
    """Return one ear: a jelly outer part with a pink inner part."""
    outer = path(
        d=outer_shape,
        fill=BODY_COLOR,
        stroke=OUTLINE_COLOR,
        stroke_width=OUTLINE_WIDTH,
    )
    inner = path(d=inner_shape, fill=EAR_INNER_COLOR)
    return outer + inner

def ears() -> str:
    """Return both ears."""
    left = ear(LEFT_EAR_OUTER, LEFT_EAR_INNER)
    right = ear(RIGHT_EAR_OUTER, RIGHT_EAR_INNER)
    return left + right
