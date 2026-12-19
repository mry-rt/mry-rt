def circle(cx: float, cy: float, radius: float, fill: str) -> str:
    """Return an SVG circle element."""
    return f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fill}"/>'


def path(d: str, fill: str, stroke: str = "none", stroke_width: float = 0) -> str:
    """Return an SVG path element."""
    return (
        f'<path d="{d}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{stroke_width}" '
        'stroke-linejoin="round"/>'
    )
