from html import escape

FONT_FAMILY = "Segoe UI, Arial, sans-serif"


def text(
    x: float,
    y: float,
    content: str,
    size: float,
    fill: str,
    weight: int = 600,
    anchor: str = "start",
    letter_spacing: float = 0,
    clip_id: str = "",
) -> str:
    """Return an SVG text element, optionally clipped by a clipPath."""
    clip_attr = f' clip-path="url(#{clip_id})"' if clip_id else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT_FAMILY}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
        f'letter-spacing="{letter_spacing}"{clip_attr}>{escape(content)}</text>'
    )
