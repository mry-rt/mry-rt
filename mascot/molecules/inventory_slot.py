import math

from mascot.atoms.icon import brand_color, brand_icon
from mascot.atoms.shapes import linear_gradient, path, polygon, rect
from mascot.atoms.text import text
from mascot.config import INVENTORY_LABEL_COLOR, INVENTORY_TITLE_COLOR, RARITIES, SLOT_BOTTOM_COLOR

SLOT_SIZE = 70
ICON_SIZE = 32
DARK_LOGO_THRESHOLD = 0.25


def readable_color(hex_color: str) -> str:
    """Return the brand colour, or white if it is too dark to see on the slot."""
    red, green, blue = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    luminance = 0.299 * red + 0.587 * green + 0.114 * blue
    return hex_color if luminance > DARK_LOGO_THRESHOLD else "#FFFFFF"


def star(cx: float, cy: float, outer: float = 7, inner: float = 3) -> str:
    """Return a five-pointed star centred at (cx, cy)."""
    points = []
    for i in range(10):
        radius = outer if i % 2 == 0 else inner
        angle = -math.pi / 2 + i * math.pi / 5
        points.append(f"{cx + radius * math.cos(angle):.1f},{cy + radius * math.sin(angle):.1f}")
    return polygon(points=" ".join(points), fill=INVENTORY_TITLE_COLOR)


def inventory_slot(x: float, y: float, slug: str, label: str, rarity: str) -> str:
    """Return one inventory slot with a technology logo and its rarity frame."""
    frame = RARITIES[rarity]["frame"]
    icon_offset = (SLOT_SIZE - ICON_SIZE) / 2
    parts = [
        rect(x, y, SLOT_SIZE, SLOT_SIZE, radius=14, fill=f"url(#slot-{rarity})", stroke=frame, stroke_width=2.5),
        rect(x + 5, y + 5, SLOT_SIZE - 10, SLOT_SIZE - 10, radius=10, fill="none",
             stroke=frame, stroke_width=1, stroke_opacity=0.35),
        brand_icon(slug, x + icon_offset, y + icon_offset, ICON_SIZE, readable_color(brand_color(slug))),
        path(d=f"M {x + 8} {y + 20} Q {x + 10} {y + 9} {x + 22} {y + 8}", fill="none",
             stroke="#FFFFFF", stroke_width=2.5, opacity=0.5),
        text(x + SLOT_SIZE / 2, y + SLOT_SIZE + 16, label, size=11.5, fill=INVENTORY_LABEL_COLOR, anchor="middle"),
    ]
    if rarity == "legendary":
        parts.append(star(x + SLOT_SIZE - 11, y + 11))
    return "".join(parts)


def slot_gradients() -> str:
    """Return one background gradient per rarity."""
    return "".join(
        linear_gradient(f"slot-{name}", colors["glow"], SLOT_BOTTOM_COLOR)
        for name, colors in RARITIES.items()
    )
