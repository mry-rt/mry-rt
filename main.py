from pathlib import Path

from mascot.atoms.shapes import circle
from mascot.config import BACKGROUND_COLOR, CANVAS_HEIGHT, CANVAS_WIDTH
from mascot.molecules.blush import blushes
from mascot.molecules.body import jelly_body
from mascot.molecules.ear import ears
from mascot.molecules.eye import eyes
from mascot.molecules.mouth import mouth
from mascot.molecules.paw import paws
from mascot.templates.canvas import svg_document
from mascot.molecules.tail import tails
from mascot.writers.svg_writer import write_svg

OUTPUT_PATH = Path("assets/mascot.svg")


def build_mascot() -> str:
    """Build the complete mascot SVG."""
    background = circle(
        cx=CANVAS_WIDTH / 2,
        cy=CANVAS_HEIGHT / 2,
        radius=190,
        fill=BACKGROUND_COLOR,
    )
    return svg_document(
        background + tails() + ears() + jelly_body() + paws()
        + eyes() + blushes() + mouth()
    )


def main() -> None:
    """Generate the mascot and save it to disk."""
    svg = build_mascot()
    write_svg(svg, OUTPUT_PATH)
    print(f"Mascot saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
