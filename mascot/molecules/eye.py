from mascot.atoms.shapes import circle, ellipse, polygon
from mascot.config import EYE_COLOR, HIGHLIGHT_COLOR, IRIS_COLOR, SPARKLE_COLOR

LEFT_EYE_CENTER = (290, 230)
RIGHT_EYE_CENTER = (380, 230)

SPARKLE_OFFSETS = [
    (0, -5), (1.5, -1.5), (5, 0), (1.5, 1.5),
    (0, 5), (-1.5, 1.5), (-5, 0), (-1.5, -1.5),
]


def sparkle(cx: float, cy: float) -> str:
    """Return a small four-pointed star centred at (cx, cy)."""
    points = " ".join(f"{cx + dx},{cy + dy}" for dx, dy in SPARKLE_OFFSETS)
    return polygon(points=points, fill=SPARKLE_COLOR)


def eye(cx: float, cy: float) -> str:
    """Return one big shiny anime eye centred at (cx, cy)."""
    return (
        ellipse(cx, cy, rx=17, ry=20, fill=EYE_COLOR)
        + ellipse(cx, cy + 8, rx=12, ry=9, fill=IRIS_COLOR)
        + circle(cx - 6, cy - 7, radius=6.5, fill=HIGHLIGHT_COLOR)
        + circle(cx + 6, cy + 9, radius=2.2, fill=HIGHLIGHT_COLOR)
        + sparkle(cx + 7, cy + 3)
    )


def eyes() -> str:
    """Return both eyes."""
    return eye(*LEFT_EYE_CENTER) + eye(*RIGHT_EYE_CENTER)
