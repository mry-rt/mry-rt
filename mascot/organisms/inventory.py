from mascot.atoms.shapes import defs, path, rect
from mascot.atoms.text import text
from mascot.config import (
    INVENTORY_BACKGROUND,
    INVENTORY_BORDER,
    INVENTORY_CATEGORIES,
    INVENTORY_CATEGORY_COLOR,
    INVENTORY_TITLE_COLOR,
)
from mascot.molecules.inventory_slot import SLOT_SIZE, inventory_slot, slot_gradients

INVENTORY_WIDTH = 680
INVENTORY_TITLE = "INVENTARIO"
FIRST_SLOT_X = 150
SLOT_GAP = 14
FIRST_ROW_Y = 52
ROW_HEIGHT = 104


def inventory_height() -> int:
    """Return the panel height needed for all categories."""
    return FIRST_ROW_Y + ROW_HEIGHT * len(INVENTORY_CATEGORIES)


def inventory_row(index: int, category: str, items: list[tuple[str, str, str]]) -> str:
    """Return one category row: its name and its slots."""
    y = FIRST_ROW_Y + index * ROW_HEIGHT
    label = text(28, y + 40, category, size=14, fill=INVENTORY_CATEGORY_COLOR)
    slots = "".join(
        inventory_slot(FIRST_SLOT_X + j * (SLOT_SIZE + SLOT_GAP), y, slug, name, rarity)
        for j, (slug, name, rarity) in enumerate(items)
    )
    return label + slots


def inventory() -> str:
    """Return the full RPG-style inventory of technologies."""
    height = inventory_height()
    panel = rect(4, 4, INVENTORY_WIDTH - 8, height - 8, radius=22,
                 fill=INVENTORY_BACKGROUND, stroke=INVENTORY_BORDER, stroke_width=2)
    title = text(28, 34, INVENTORY_TITLE, size=15, fill=INVENTORY_TITLE_COLOR, weight=700, letter_spacing=2)
    divider = path(d=f"M 145 29 L {INVENTORY_WIDTH - 28} 29", fill="none",
                   stroke=INVENTORY_BORDER, stroke_width=1.5)
    rows = "".join(
        inventory_row(i, category, items)
        for i, (category, items) in enumerate(INVENTORY_CATEGORIES)
    )
    return defs(slot_gradients()) + panel + title + divider + rows
