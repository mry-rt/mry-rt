from mascot.atoms.shapes import circle, path, rect
from mascot.atoms.text import text
from mascot.config import (
    PANEL_WIDTH,
    QUEST_BORDER_COLOR,
    QUEST_CARD_COLOR,
    QUEST_CHECK_COLOR,
    QUEST_STACK_COLOR,
    QUEST_TEXT_COLOR,
    QUEST_TITLE_COLOR,
)

CARD_MARGIN = 4
CARD_HEIGHT = 56
CARD_WIDTH = PANEL_WIDTH - 2 * CARD_MARGIN
CHECK_OFFSET = 30
TEXT_OFFSET = 58
STACK_OFFSET = 22


def completed_check(cx: float, cy: float) -> str:
    """Return a circled tick, the mark of a completed quest."""
    ring = circle(cx, cy, radius=12, fill="none", stroke=QUEST_CHECK_COLOR, stroke_width=2)
    tick = path(
        d=f"M {cx - 6} {cy} L {cx - 1} {cy + 5} L {cx + 7} {cy - 5}",
        fill="none",
        stroke=QUEST_CHECK_COLOR,
        stroke_width=2.5,
    )
    return ring + tick


def quest_card(title: str, description: str, stack: str) -> str:
    """Return one completed quest card that fills its own SVG."""
    x = CARD_MARGIN
    y = CARD_MARGIN
    card = rect(
        x,
        y,
        CARD_WIDTH,
        CARD_HEIGHT,
        radius=14,
        fill=QUEST_CARD_COLOR,
        stroke=QUEST_BORDER_COLOR,
        stroke_width=1.5,
    )
    check = completed_check(x + CHECK_OFFSET, y + CARD_HEIGHT / 2)
    title_text = text(x + TEXT_OFFSET, y + 24, title, size=15, fill=QUEST_TITLE_COLOR, weight=700)
    description_text = text(x + TEXT_OFFSET, y + 43, description, size=12, fill=QUEST_TEXT_COLOR, weight=500)
    stack_text = text(
        x + CARD_WIDTH - STACK_OFFSET, y + 34, stack, size=12, fill=QUEST_STACK_COLOR, anchor="end"
    )
    return card + check + title_text + description_text + stack_text


def quest_card_height() -> int:
    """Return the SVG height needed for one card, margins included."""
    return CARD_HEIGHT + 2 * CARD_MARGIN
