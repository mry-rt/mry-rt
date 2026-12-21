import textwrap

from mascot.atoms.shapes import path, rect
from mascot.atoms.text import text
from mascot.config import (
    CHARACTER_SHEET,
    CHARACTER_STORY,
    PANEL_ACCENT,
    PANEL_WIDTH,
    SHEET_DIVIDER_COLOR,
    SHEET_LABEL_COLOR,
    SHEET_VALUE_COLOR,
    STORY_TEXT_COLOR,
)
from mascot.molecules.panel import panel

SHEET_TITLE = "FICHA DE PERSONAJE"
STORY_TITLE = "HISTORIA"
LABEL_X = 40
VALUE_X = 190
FIRST_ROW_Y = 72
ROW_HEIGHT = 32
STORY_GAP = 22
STORY_TEXT_X = 58
STORY_LINE_HEIGHT = 21
PARAGRAPH_GAP = 10
MAX_CHARS_PER_LINE = 78
BOTTOM_PADDING = 14


def story_lines() -> list[list[str]]:
    """Split every paragraph of the story into lines that fit the panel."""
    return [textwrap.wrap(paragraph, MAX_CHARS_PER_LINE) for paragraph in CHARACTER_STORY]


def story_top() -> int:
    """Return the y position where the story section starts."""
    return FIRST_ROW_Y + ROW_HEIGHT * len(CHARACTER_SHEET) + STORY_GAP


def character_sheet_height() -> int:
    """Return the panel height needed for the rows and the whole story."""
    total_lines = sum(len(lines) for lines in story_lines())
    text_height = total_lines * STORY_LINE_HEIGHT + len(CHARACTER_STORY) * PARAGRAPH_GAP
    return story_top() + 36 + text_height + BOTTOM_PADDING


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


def story() -> str:
    """Return the story title, a golden side bar and every paragraph, word for word."""
    top = story_top()
    title = text(LABEL_X, top, STORY_TITLE, size=13, fill=PANEL_ACCENT, weight=700, letter_spacing=2)
    y = top + 36
    lines = []
    for paragraph in story_lines():
        for line in paragraph:
            lines.append(text(STORY_TEXT_X, y, line, size=14, fill=STORY_TEXT_COLOR, weight=500))
            y += STORY_LINE_HEIGHT
        y += PARAGRAPH_GAP
    bar_top = top + 10
    side_bar = rect(LABEL_X, bar_top, 3, y - bar_top - 14, radius=1.5, fill=PANEL_ACCENT)
    return title + side_bar + "".join(lines)


def character_sheet() -> str:
    """Return the RPG-style character sheet panel with its story."""
    rows = "".join(sheet_row(i, label, value) for i, (label, value) in enumerate(CHARACTER_SHEET))
    return panel(character_sheet_height(), SHEET_TITLE) + rows + story()
