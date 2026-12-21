from mascot.atoms.shapes import path, rect
from mascot.atoms.text import text
from mascot.config import PANEL_ACCENT, PANEL_BACKGROUND, PANEL_BORDER, PANEL_WIDTH

MARGIN = 4
CORNER_INSET = 18
CORNER_LENGTH = 12
TITLE_X = 36
TITLE_Y = 38
TITLE_CHAR_WIDTH = 11


def corner_marks(height: float) -> str:
    """Return the golden L-shaped marks on the top-left and bottom-right corners."""
    left = CORNER_INSET
    right = PANEL_WIDTH - CORNER_INSET
    bottom = height - CORNER_INSET
    marks = (
        f"M {left} {left} L {left + CORNER_LENGTH} {left} "
        f"M {left} {left} L {left} {left + CORNER_LENGTH} "
        f"M {right} {bottom} L {right - CORNER_LENGTH} {bottom} "
        f"M {right} {bottom} L {right} {bottom - CORNER_LENGTH}"
    )
    return path(d=marks, fill="none", stroke=PANEL_ACCENT, stroke_width=2)


def panel_title(title: str) -> str:
    """Return a golden title followed by a divider line."""
    label = text(TITLE_X, TITLE_Y, title, size=15, fill=PANEL_ACCENT, weight=700, letter_spacing=2)
    line_start = TITLE_X + 12 + len(title) * TITLE_CHAR_WIDTH
    divider = path(
        d=f"M {line_start} {TITLE_Y - 5} L {PANEL_WIDTH - TITLE_X} {TITLE_Y - 5}",
        fill="none",
        stroke=PANEL_BORDER,
        stroke_width=1.5,
    )
    return label + divider


def panel(height: float, title: str = "") -> str:
    """Return a game-menu panel: background, border, golden corners and optional title."""
    background = rect(
        MARGIN,
        MARGIN,
        PANEL_WIDTH - 2 * MARGIN,
        height - 2 * MARGIN,
        radius=22,
        fill=PANEL_BACKGROUND,
        stroke=PANEL_BORDER,
        stroke_width=2,
    )
    heading = panel_title(title) if title else ""
    return background + corner_marks(height) + heading
