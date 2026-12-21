from pathlib import Path

from mascot.config import CONTACTS, HEADER_HEIGHT, PANEL_WIDTH, QUESTS
from mascot.molecules.contact_button import BUTTON_HEIGHT, BUTTON_WIDTH, contact_button
from mascot.molecules.quest_card import quest_card, quest_card_height
from mascot.organisms.character_sheet import character_sheet, character_sheet_height
from mascot.organisms.contact import CONTACT_TITLE_HEIGHT, contact_title
from mascot.organisms.header import header
from mascot.organisms.inventory import inventory, inventory_height
from mascot.organisms.quest_log import QUEST_LOG_HEIGHT, quest_log_title
from mascot.templates.canvas import svg_document
from mascot.writers.svg_writer import write_svg

HEADER_OUTPUT_PATH = Path("assets/header.svg")
SHEET_OUTPUT_PATH = Path("assets/character-sheet.svg")
STACK_OUTPUT_PATH = Path("assets/stack.svg")
QUEST_LOG_OUTPUT_PATH = Path("assets/quest-log.svg")
QUESTS_FOLDER = Path("assets/quests")
CONTACT_OUTPUT_PATH = Path("assets/contact.svg")
CONTACT_FOLDER = Path("assets/contact")


def build_header() -> str:
    """Build the animated profile header."""
    return svg_document(header(), width=PANEL_WIDTH, height=HEADER_HEIGHT)


def build_character_sheet() -> str:
    """Build the RPG character sheet panel."""
    return svg_document(character_sheet(), width=PANEL_WIDTH, height=character_sheet_height())


def build_stack() -> str:
    """Build the technology inventory panel."""
    return svg_document(inventory(), width=PANEL_WIDTH, height=inventory_height())


def build_quest_log_title() -> str:
    """Build the banner that opens the quest list."""
    return svg_document(quest_log_title(), width=PANEL_WIDTH, height=QUEST_LOG_HEIGHT)


def build_quest_card(title: str, description: str, stack: str) -> str:
    """Build one quest card as its own SVG, so it can be wrapped in a link."""
    return svg_document(quest_card(title, description, stack), width=PANEL_WIDTH, height=quest_card_height())


def build_contact_title() -> str:
    """Build the banner that opens the contact buttons."""
    return svg_document(contact_title(), width=PANEL_WIDTH, height=CONTACT_TITLE_HEIGHT)


def build_contact_button(slug: str, label: str, detail: str) -> str:
    """Build one contact button as its own SVG, so it can be wrapped in a link."""
    return svg_document(contact_button(slug, label, detail), width=BUTTON_WIDTH, height=BUTTON_HEIGHT)


def main() -> None:
    """Generate every SVG of the profile and save them to disk."""
    write_svg(build_header(), HEADER_OUTPUT_PATH)
    write_svg(build_character_sheet(), SHEET_OUTPUT_PATH)
    write_svg(build_stack(), STACK_OUTPUT_PATH)
    write_svg(build_quest_log_title(), QUEST_LOG_OUTPUT_PATH)
    for slug, title, description, stack in QUESTS:
        write_svg(build_quest_card(title, description, stack), QUESTS_FOLDER / f"{slug}.svg")
    write_svg(build_contact_title(), CONTACT_OUTPUT_PATH)
    for slug, label, detail in CONTACTS:
        write_svg(build_contact_button(slug, label, detail), CONTACT_FOLDER / f"{slug}.svg")
    print("Profile SVGs saved in assets/")


if __name__ == "__main__":
    main()
