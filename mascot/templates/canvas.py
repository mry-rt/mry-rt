from mascot.config import CANVAS_HEIGHT, CANVAS_WIDTH


def svg_document(content: str) -> str:
    """Wrap SVG elements in a complete SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'with="{CANVAS_WIDTH}" HEIGHT="{CANVAS_HEIGHT}" '
        f'viewBox="0 0 {CANVAS_WIDTH} {CANVAS_HEIGHT}">'
        f"{content}"
        "</svg>"
    )
