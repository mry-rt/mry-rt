from pathlib import Path

from mascot.atoms.shapes import circle
from mascot.config import BACKGROUND_COLOR, CANVAS_HEIGHT, CANVAS_WIDTH
from mascot.organisms.mascot import mascot
from mascot.templates.canvas import svg_document
from mascot.writers.svg_writer import write_svg

OUTPUT_PATH = Path("assets/mascot.svg")


def build_scene() -> str:
    """Build the full scene: background plus mascot."""
    background = circle(
        cx=CANVAS_WIDTH / 2,
        cy=CANVAS_HEIGHT / 2,
        radius=190,
        fill=BACKGROUND_COLOR,
    )
    return svg_document(background + mascot())


def main() -> None:
    """Generate the mascot and save it to disk."""
    svg = build_scene()
    write_svg(svg, OUTPUT_PATH)
    print(f"Mascot saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
