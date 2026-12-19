from mascot.atoms.shapes import ellipse, path
from mascot.config import BLUSH_COLOR, BLUSH_LINE_COLOR

BLUSH_CENTERS = [(266, 262), (404, 262)]
BLUSH_OPACITY = 0.55


def blush(cx: float, cy: float) -> str:
    """Return one rosy cheek with three small diagonal lines."""
    cheek = ellipse(cx, cy, rx=17, ry=9, fill=BLUSH_COLOR, opacity=BLUSH_OPACITY)
    lines = " ".join(f"M {cx - 8 + i * 7} {cy + i * 2} l 5 -5" for i in range(3))
    strokes = path(d=lines, fill="none", stroke=BLUSH_LINE_COLOR, stroke_width=1.4)
    return cheek + strokes


def blushes() -> str:
    """Return both cheeks."""
    return "".join(blush(cx, cy) for cx, cy in BLUSH_CENTERS)
