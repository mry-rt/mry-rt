from pathlib import Path

from mascot.atoms.shapes import circle
from mascot.config import BACKGROUND_COLOR, CANVAS_HEIGHT, CANVAS_WIDTH
from mascot.organisms.inventory import INVENTORY_WIDTH, inventory, inventory_height
from mascot.organisms.mascot import mascot
from mascot.templates.canvas import svg_document
from mascot.writers.svg_writer import write_svg

MASCOT_OUTPUT_PATH = Path("assets/mascot.svg")
STACK_OUTPUT_PATH = Path("assets/stack.svg")


def build_scene() -> str:
    """Build the full scene: background plus mascot."""
    background = circle(
        cx=CANVAS_WIDTH / 2,
        cy=CANVAS_HEIGHT / 2,
        radius=190,
        fill=BACKGROUND_COLOR,
    )
    return svg_document(background + mascot())


def build_stack() -> str:
    """Build the technology inventory panel."""
    return svg_document(inventory(), width=INVENTORY_WIDTH, height=inventory_height())


def main() -> None:
    """Generate every SVG of the profile and save them to disk."""
    write_svg(build_scene(), MASCOT_OUTPUT_PATH)
    write_svg(build_stack(), STACK_OUTPUT_PATH)
    print(f"Saved {MASCOT_OUTPUT_PATH} and {STACK_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
