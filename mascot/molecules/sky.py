from mascot.atoms.animation import animate
from mascot.atoms.shapes import circle, ellipse, group, polygon
from mascot.config import MOON_INNER_COLOR, MOON_OUTER_COLOR, PETAL_COLOR, STAR_COLOR

MOON_CENTER = (500, 190)
TWINKLE_DURATION = 2.4
STARS = [
    (300, 40, 6, 0),
    (620, 70, 5, 0.6),
    (360, 90, 3, 1.2),
    (640, 290, 4, 0.3),
    (420, 305, 3, 0.9),
    (300, 300, 4, 1.5),
]
PETALS = [(580, 250), (200, 195), (450, 60), (610, 150), (330, 230)]


def twinkling_star(x: float, y: float, size: float, delay: float) -> str:
    """Return a four-pointed star that fades in and out."""
    tip = size
    waist = size / 3
    points = (
        f"{x},{y - tip} {x + waist},{y - waist} {x + tip},{y} {x + waist},{y + waist} "
        f"{x},{y + tip} {x - waist},{y + waist} {x - tip},{y} {x - waist},{y - waist}"
    )
    twinkle = animate(attribute="opacity", values="0.2;1;0.2", duration=TWINKLE_DURATION, begin=delay)
    return group(twinkle + polygon(points=points, fill=STAR_COLOR))


def sakura_petal(x: float, y: float) -> str:
    """Return a small tilted cherry blossom petal."""
    petal = ellipse(x, y, rx=5, ry=3, fill=PETAL_COLOR)
    return group(petal, transform=f"rotate(30 {x} {y})")


def night_sky() -> str:
    """Return the moon glow, twinkling stars and sakura petals."""
    mx, my = MOON_CENTER
    moon = circle(mx, my, radius=120, fill=MOON_OUTER_COLOR) + circle(mx, my, radius=90, fill=MOON_INNER_COLOR)
    stars = "".join(twinkling_star(*star) for star in STARS)
    petals = "".join(sakura_petal(x, y) for x, y in PETALS)
    return moon + stars + petals
