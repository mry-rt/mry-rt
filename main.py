from pathlib import Path

from mascot.config import HEADER_HEIGHT, PANEL_WIDTH
from mascot.organisms.character_sheet import character_sheet, character_sheet_height
from mascot.organisms.header import header
from mascot.organisms.inventory import inventory, inventory_height
from mascot.organisms.quest_log import quest_log, quest_log_height
from mascot.templates.canvas import svg_document
from mascot.writers.svg_writer import write_svg

HEADER_OUTPUT_PATH = Path("assets/header.svg")
SHEET_OUTPUT_PATH = Path("assets/character-sheet.svg")
STACK_OUTPUT_PATH = Path("assets/stack.svg")
QUEST_LOG_OUTPUT_PATH = Path("assets/quest-log.svg")


def build_header() -> str:
    """Build the animated profile header."""
    return svg_document(header(), width=PANEL_WIDTH, height=HEADER_HEIGHT)


def build_character_sheet() -> str:
    """Build the RPG character sheet panel."""
    return svg_document(character_sheet(), width=PANEL_WIDTH, height=character_sheet_height())


def build_stack() -> str:
    """Build the technology inventory panel."""
    return svg_document(inventory(), width=PANEL_WIDTH, height=inventory_height())


def build_quest_log() -> str:
    """Build the projects quest log panel."""
    return svg_document(quest_log(), width=PANEL_WIDTH, height=quest_log_height())


def main() -> None:
    """Generate every SVG of the profile and save them to disk."""
    write_svg(build_header(), HEADER_OUTPUT_PATH)
    write_svg(build_character_sheet(), SHEET_OUTPUT_PATH)
    write_svg(build_stack(), STACK_OUTPUT_PATH)
    write_svg(build_quest_log(), QUEST_LOG_OUTPUT_PATH)
    print("Profile SVGs saved in assets/")


if __name__ == "__main__":
    main()
