from mascot.config import CANVAS_HEIGHT, CANVAS_WIDTH


def svg_document(content: str, width: int = CANVAS_WIDTH, height: int = CANVAS_HEIGHT) -> str:
    """Wrap SVG elements in a complete SVG document of the given size."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
        f"{content}"
        "</svg>"
    )
