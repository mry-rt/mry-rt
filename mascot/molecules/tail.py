from mascot.atoms.animation import animate_transform
from mascot.atoms.shapes import group, path
from mascot.config import BODY_COLOR, OUTLINE_COLOR, OUTLINE_WIDTH, TAIL_TIP_COLOR

UPPER_TAIL = "M 412 236 Q 440 200 470 182 Q 490 172 498 160 Q 506 196 484 222 Q 462 246 420 258 Z"
UPPER_TAIL_TIP = "M 470 182 Q 490 172 498 160 Q 506 196 484 222 Q 480 200 470 182 Z"
LOWER_TAIL = "M 418 266 Q 456 252 492 250 Q 520 248 540 236 Q 536 276 508 290 Q 474 304 420 292 Z"
LOWER_TAIL_TIP = "M 492 250 Q 520 248 540 236 Q 536 276 508 290 Q 508 266 492 250 Z"

TAILS = [
    (UPPER_TAIL, UPPER_TAIL_TIP, (420, 250), -10, 1.8),
    (LOWER_TAIL, LOWER_TAIL_TIP, (420, 270), 8, 2.1),
]


def tail(
    shape: str,
    tip_shape: str,
    pivot: tuple[float, float],
    angle: float,
    duration: float,
) -> str:
    """Return one tail with a pink tip that wags around its base."""
    body = path(
        d=shape,
        fill=BODY_COLOR,
        stroke=OUTLINE_COLOR,
        stroke_width=OUTLINE_WIDTH,
    )
    tip = path(d=tip_shape, fill=TAIL_TIP_COLOR)
    px, py = pivot
    wag = animate_transform(
        kind="rotate",
        values=f"0 {px} {py};{angle} {px} {py};0 {px} {py}",
        duration=duration,
    )
    return group(wag + body + tip)


def tails() -> str:
    """Return both tails."""
    return "".join(tail(*settings) for settings in TAILS)
