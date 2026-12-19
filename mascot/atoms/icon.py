from simpleicons.all import icons

ICON_BASE_SIZE = 24


def brand_icon(slug: str, x: float, y: float, size: float, fill: str) -> str:
    """Return a technology logo from Simple Icons, scaled and placed at (x, y)."""
    icon_path = icons.get(slug).path
    scale = size / ICON_BASE_SIZE
    return f'<g transform="translate({x} {y}) scale({scale})"><path d="{icon_path}" fill="{fill}"/></g>'


def brand_color(slug: str) -> str:
    """Return the official brand colour of a technology."""
    return f"#{icons.get(slug).hex}"
