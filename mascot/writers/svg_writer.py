from pathlib import Path


def write_svg(svg: str, file_path: Path) -> None:
    """Save an SVG string to a file, creating folders if needed."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(svg, encoding="utf-8")
