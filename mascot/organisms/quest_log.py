from mascot.molecules.panel import panel

QUEST_LOG_TITLE = "REGISTRO DE MISIONES"
QUEST_LOG_HEIGHT = 56


def quest_log_title() -> str:
    """Return the title banner that opens the quest list."""
    return panel(QUEST_LOG_HEIGHT, QUEST_LOG_TITLE)
