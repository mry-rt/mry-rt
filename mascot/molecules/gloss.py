from mascot.atoms.shapes import circle, ellipse, path
from mascot.config import HIGHLIGHT_COLOR

SHINE_SHAPE = "M 254 196 Q 262 170 300 172 Q 312 176 306 184 Q 296 192 262 202 Q 252 204 254 196 Z"
BUBBLES = [(404, 196, 10), (412, 270, 7)]


def bubble(cx: float, cy: float, radius: float) -> str:
    """Return a see-through bubble with a white rim."""
    return circle(
        cx,
        cy,
        radius=radius,
        fill=HIGHLIGHT_COLOR,
        stroke=HIGHLIGHT_COLOR,
        stroke_width=1.5,
        opacity=0.35,
    )


def gloss() -> str:
    """Return the shines and bubbles that make the body look like jelly."""
    shine = path(d=SHINE_SHAPE, fill=HIGHLIGHT_COLOR, opacity=0.55)
    side_shine = ellipse(252, 212, rx=6, ry=10, fill=HIGHLIGHT_COLOR, opacity=0.5)
    sparkle_dot = circle(262, 270, radius=4, fill=HIGHLIGHT_COLOR, opacity=0.6)
    bubbles = "".join(bubble(cx, cy, r) for cx, cy, r in BUBBLES)
    return shine + side_shine + sparkle_dot + bubbles
