from pathlib import Path

from mascot.config import HEADER_HEIGHT, PANEL_WIDTH
from mascot.organisms.header import header
from mascot.organisms.inventory import inventory, inventory_height
from mascot.templates.canvas import svg_document
from mascot.writers.svg_writer import write_svg

HEADER_OUTPUT_PATH = Path("assets/header.svg")
STACK_OUTPUT_PATH = Path("assets/stack.svg")


def build_header() -> str:
    """Build the animated profile header."""
    return svg_document(header(), width=PANEL_WIDTH, height=HEADER_HEIGHT)


def build_stack() -> str:
    """Build the technology inventory panel."""
    return svg_document(inventory(), width=PANEL_WIDTH, height=inventory_height())


def main() -> None:
    """Generate every SVG of the profile and save them to disk."""
    write_svg(build_header(), HEADER_OUTPUT_PATH)
    write_svg(build_stack(), STACK_OUTPUT_PATH)
    print(f"Saved {HEADER_OUTPUT_PATH} and {STACK_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
