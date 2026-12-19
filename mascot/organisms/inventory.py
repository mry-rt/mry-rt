from mascot.atoms.shapes import defs
from mascot.atoms.text import text
from mascot.config import INVENTORY_CATEGORIES, INVENTORY_CATEGORY_COLOR, PANEL_WIDTH
from mascot.molecules.inventory_slot import SLOT_SIZE, inventory_slot, slot_gradients
from mascot.molecules.panel import panel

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
    rows = "".join(
        inventory_row(i, category, items)
        for i, (category, items) in enumerate(INVENTORY_CATEGORIES)
    )
    return defs(slot_gradients()) + panel(inventory_height(), INVENTORY_TITLE) + rows
