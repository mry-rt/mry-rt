def circle(
    cx: float,
    cy: float,
    radius: float,
    fill: str,
    stroke: str = "none",
    stroke_width: float = 0,
    opacity: float = 1,
) -> str:
    """Return an SVG circle element."""
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{stroke_width}" opacity="{opacity}"/>'
    )


def path(
    d: str,
    fill: str,
    stroke: str = "none",
    stroke_width: float = 0,
    opacity: float = 1,
) -> str:
    """Return an SVG path element."""
    return (
        f'<path d="{d}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{stroke_width}" opacity="{opacity}" '
        'stroke-linejoin="round" stroke-linecap="round"/>'
    )


def ellipse(cx: float, cy: float, rx: float, ry: float, fill: str, opacity: float = 1) -> str:
    """Return an SVG ellipse element."""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" opacity="{opacity}"/>'


def polygon(points: str, fill: str) -> str:
    """Return an SVG polygon element."""
    return f'<polygon points="{points}" fill="{fill}"/>'


def group(content: str, transform: str = "") -> str:
    """Return an SVG group that wraps other elements."""
    transform_attr = f' transform="{transform}"' if transform else ""
    return f"<g{transform_attr}>{content}</g>"


def rect(
    x: float,
    y: float,
    width: float,
    height: float,
    radius: float,
    fill: str,
    stroke: str = "none",
    stroke_width: float = 0,
    stroke_opacity: float = 1,
    children: str = "",
) -> str:
    """Return an SVG rectangle with rounded corners, optionally with child animations."""
    opening = (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" '
        f'stroke-opacity="{stroke_opacity}"'
    )
    return f"{opening}>{children}</rect>" if children else f"{opening}/>"


def linear_gradient(gradient_id: str, top_color: str, bottom_color: str) -> str:
    """Return a vertical linear gradient definition."""
    return (
        f'<linearGradient id="{gradient_id}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{top_color}"/>'
        f'<stop offset="1" stop-color="{bottom_color}"/>'
        "</linearGradient>"
    )


def defs(content: str) -> str:
    """Return an SVG defs block for reusable definitions like gradients."""
    return f"<defs>{content}</defs>"


def clip_path(clip_id: str, content: str) -> str:
    """Return a clipPath: only what falls inside its content stays visible."""
    return f'<clipPath id="{clip_id}">{content}</clipPath>'
