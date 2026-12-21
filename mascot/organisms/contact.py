from mascot.molecules.panel import panel

CONTACT_TITLE = "CONTACTO"
CONTACT_TITLE_HEIGHT = 56


def contact_title() -> str:
    """Return the title banner that opens the contact buttons."""
    return panel(CONTACT_TITLE_HEIGHT, CONTACT_TITLE)
