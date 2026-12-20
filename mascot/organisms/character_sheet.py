from mascot.atoms.shapes import path
from mascot.atoms.text import text
from mascot.config import (
    CHARACTER_SHEET,
    PANEL_WIDTH,
    SHEET_DIVIDER_COLOR,
    SHEET_LABEL_COLOR,
    SHEET_VALUE_COLOR,
)
from mascot.molecules.panel import panel

SHEET_TITLE = "FICHA DE PERSONAJE"
LABEL_X = 40
VALUE_X = 190
FIRST_ROW_Y = 72
ROW_HEIGHT = 32
BOTTOM_PADDING = 10


def character_sheet_height() -> int:
    """Return the panel height needed for all rows."""
    return FIRST_ROW_Y + ROW_HEIGHT * len(CHARACTER_SHEET) + BOTTOM_PADDING


def sheet_row(index: int, label: str, value: str) -> str:
    """Return one row of the sheet: label, value and a divider line."""
    y = FIRST_ROW_Y + index * ROW_HEIGHT
    label_text = text(LABEL_X, y, label, size=14, fill=SHEET_LABEL_COLOR)
    value_text = text(VALUE_X, y, value, size=14, fill=SHEET_VALUE_COLOR)
    divider = path(
        d=f"M {LABEL_X} {y + 10} L {PANEL_WIDTH - LABEL_X} {y + 10}",
        fill="none",
        stroke=SHEET_DIVIDER_COLOR,
        stroke_width=1,
    )
    return label_text + value_text + divider


def character_sheet() -> str:
    """Return the RPG-style character sheet panel."""
    rows = "".join(sheet_row(i, label, value) for i, (label, value) in enumerate(CHARACTER_SHEET))
    return panel(character_sheet_height(), SHEET_TITLE) + rows
