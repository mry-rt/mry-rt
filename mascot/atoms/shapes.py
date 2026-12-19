def circle(cx: float, cy: float, radius: float, fill: str) -> str:
    """Return an SVG circle element."""
    return f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fill}"/>'
