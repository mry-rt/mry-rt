def animate_transform(kind: str, values: str, duration: float, key_times: str = "") -> str:
    """Return an endless SVG transform animation (scale, rotate, translate)."""
    key_times_attr = f' keyTimes="{key_times}"' if key_times else ""
    return (
        f'<animateTransform attributeName="transform" type="{kind}" '
        f'values="{values}"{key_times_attr} dur="{duration}s" repeatCount="indefinite"/>'
    )


def animate(attribute: str, values: str, duration: float, key_times: str = "", begin: float = 0) -> str:
    """Return an endless SVG animation of a single attribute."""
    key_times_attr = f' keyTimes="{key_times}"' if key_times else ""
    return (
        f'<animate attributeName="{attribute}" values="{values}"{key_times_attr} '
        f'dur="{duration}s" begin="{begin}s" repeatCount="indefinite"/>'
    )
