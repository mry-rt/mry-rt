from mascot.atoms.shapes import group, rect
from mascot.atoms.text import text
from mascot.config import (
    HEADER_HEIGHT,
    NAME_COLOR,
    PANEL_ACCENT,
    PROFILE_NAME,
    PROFILE_ROLE,
    ROLE_COLOR,
)
from mascot.molecules.panel import panel
from mascot.molecules.sky import night_sky
from mascot.organisms.mascot import mascot
from mascot.organisms.speech_bubble import speech_bubble

MASCOT_PLACEMENT = "translate(240 24) scale(0.78)"


def title_block() -> str:
    """Return the name, a golden underline and the role, like a game title screen."""
    name = text(40, 250, PROFILE_NAME, size=34, fill=NAME_COLOR, weight=800, letter_spacing=1)
    underline = rect(40, 262, 210, 4, radius=2, fill=PANEL_ACCENT)
    role = text(40, 290, PROFILE_ROLE, size=14, fill=ROLE_COLOR, weight=600, letter_spacing=3)
    return name + underline + role


def header() -> str:
    """Return the profile header: night sky, mascot, speech bubble and title."""
    placed_mascot = group(mascot(), transform=MASCOT_PLACEMENT)
    return panel(HEADER_HEIGHT) + night_sky() + placed_mascot + speech_bubble() + title_block()
