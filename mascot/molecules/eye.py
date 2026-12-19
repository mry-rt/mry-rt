from mascot.atoms.animation import animate_transform
from mascot.atoms.shapes import circle, ellipse, group, polygon
from mascot.config import BLINK_DURATION, EYE_COLOR, HIGHLIGHT_COLOR, IRIS_COLOR, SPARKLE_COLOR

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
    """Return one big shiny anime eye centred at (cx, cy) that blinks."""
    parts = (
        ellipse(0, 0, rx=17, ry=20, fill=EYE_COLOR)
        + ellipse(0, 8, rx=12, ry=9, fill=IRIS_COLOR)
        + circle(-6, -7, radius=6.5, fill=HIGHLIGHT_COLOR)
        + circle(6, 9, radius=2.2, fill=HIGHLIGHT_COLOR)
        + sparkle(7, 3)
    )
    blink = animate_transform(
        kind="scale",
        values="1 1;1 1;1 0.08;1 1",
        duration=BLINK_DURATION,
        key_times="0;0.9;0.95;1",
    )
    return group(group(blink + parts), transform=f"translate({cx} {cy})")


def eyes() -> str:
    """Return both eyes."""
    return eye(*LEFT_EYE_CENTER) + eye(*RIGHT_EYE_CENTER)
