from mascot.atoms.icon import brand_color, brand_icon
from mascot.atoms.shapes import path, rect
from mascot.atoms.text import text
from mascot.config import CONTACT_DETAIL_COLOR, CONTACT_LABEL_COLOR, PANEL_BACKGROUND, SLOT_BOTTOM_COLOR
from mascot.molecules.inventory_slot import readable_color

BUTTON_WIDTH = 334
BUTTON_HEIGHT = 72
BUTTON_MARGIN = 4
ICON_BOX_X = 20
ICON_BOX_SIZE = 40
ICON_SIZE = 24
TEXT_X = 76


def contact_button(slug: str, label: str, detail: str) -> str:
    """Return a game-style button with a brand logo, a label and a detail line."""
    frame = brand_color(slug)
    icon_box_y = (BUTTON_HEIGHT - ICON_BOX_SIZE) / 2
    icon_offset = (ICON_BOX_SIZE - ICON_SIZE) / 2
    button = rect(
        BUTTON_MARGIN,
        BUTTON_MARGIN,
        BUTTON_WIDTH - 2 * BUTTON_MARGIN,
        BUTTON_HEIGHT - 2 * BUTTON_MARGIN,
        radius=14,
        fill=PANEL_BACKGROUND,
        stroke=frame,
        stroke_width=2.5,
    )
    icon_box = rect(
        ICON_BOX_X, icon_box_y, ICON_BOX_SIZE, ICON_BOX_SIZE, radius=10,
        fill=SLOT_BOTTOM_COLOR, stroke=frame, stroke_width=1.5,
    )
    icon = brand_icon(slug, ICON_BOX_X + icon_offset, icon_box_y + icon_offset, ICON_SIZE, readable_color(frame))
    shine = path(
        d=f"M {ICON_BOX_X + 5} {icon_box_y + 13} Q {ICON_BOX_X + 6} {icon_box_y + 6} {ICON_BOX_X + 14} {icon_box_y + 5}",
        fill="none", stroke="#FFFFFF", stroke_width=2, opacity=0.5,
    )
    label_text = text(TEXT_X, 34, label.upper(), size=14, fill=CONTACT_LABEL_COLOR, weight=700, letter_spacing=2)
    detail_text = text(TEXT_X, 52, detail, size=12, fill=CONTACT_DETAIL_COLOR, weight=500)
    return button + icon_box + icon + shine + label_text + detail_text
