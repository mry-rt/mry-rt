from mascot.config import QUESTS
from mascot.molecules.panel import panel
from mascot.molecules.quest_card import CARD_HEIGHT, quest_card

QUEST_LOG_TITLE = "REGISTRO DE MISIONES"
FIRST_CARD_Y = 56
CARD_SPACING = 62
BOTTOM_PADDING = 18


def quest_log_height() -> int:
    """Return the panel height needed for all quests."""
    return FIRST_CARD_Y + CARD_SPACING * (len(QUESTS) - 1) + CARD_HEIGHT + BOTTOM_PADDING


def quest_log() -> str:
    """Return the quest log panel with one card per project."""
    cards = "".join(
        quest_card(FIRST_CARD_Y + i * CARD_SPACING, *quest)
        for i, quest in enumerate(QUESTS)
    )
    return panel(quest_log_height(), QUEST_LOG_TITLE) + cards
