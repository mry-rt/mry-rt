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

CARD_X = 30
CARD_HEIGHT = 52
CHECK_X = 58
TEXT_X = 84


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


def quest_card(y: float, title: str, description: str, stack: str) -> str:
    """Return one completed quest card: check, title, description and stack."""
    card = rect(
        CARD_X,
        y,
        PANEL_WIDTH - 2 * CARD_X,
        CARD_HEIGHT,
        radius=12,
        fill=QUEST_CARD_COLOR,
        stroke=QUEST_BORDER_COLOR,
        stroke_width=1.5,
    )
    check = completed_check(CHECK_X, y + CARD_HEIGHT / 2)
    title_text = text(TEXT_X, y + 22, title, size=14, fill=QUEST_TITLE_COLOR, weight=700)
    description_text = text(TEXT_X, y + 40, description, size=12, fill=QUEST_TEXT_COLOR, weight=500)
    stack_text = text(PANEL_WIDTH - 46, y + 32, stack, size=12, fill=QUEST_STACK_COLOR, anchor="end")
    return card + check + title_text + description_text + stack_text
