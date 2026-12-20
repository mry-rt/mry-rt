from mascot.atoms.animation import animate
from mascot.atoms.shapes import clip_path, path, rect
from mascot.atoms.text import text
from mascot.config import (
    BUBBLE_FILL,
    BUBBLE_LINES,
    BUBBLE_OUTLINE_COLOR,
    BUBBLE_TEXT_COLOR,
    TYPING_DURATION,
)

BUBBLE_SHAPE = (
    "M 40 70 Q 40 58 52 58 L 262 58 Q 274 58 274 70 "
    "L 274 150 Q 274 162 262 162 L 250 162 L 360 192 L 226 162 "
    "L 52 162 Q 40 162 40 150 Z"
)
TEXT_X = 58
FIRST_LINE_Y = 94
LINE_HEIGHT = 26
FONT_SIZE = 17
LINE_WIDTH = 200
LINE_REVEAL = 0.15


def typed_line(index: int, content: str) -> str:
    """Return one line of text that appears as if it were being typed."""
    y = FIRST_LINE_Y + index * LINE_HEIGHT
    start = 0.05 + index * LINE_REVEAL
    end = start + LINE_REVEAL
    reveal = animate(
        attribute="width",
        values=f"0;0;{LINE_WIDTH};{LINE_WIDTH};0",
        duration=TYPING_DURATION,
        key_times=f"0;{start:.2f};{end:.2f};0.9;1",
    )
    clip_id = f"typing-line-{index}"
    window = clip_path(
        clip_id,
        rect(TEXT_X, y - FONT_SIZE, 0, FONT_SIZE + 8, radius=0, fill=BUBBLE_FILL, children=reveal),
    )
    line = text(TEXT_X, y, content, size=FONT_SIZE, fill=BUBBLE_TEXT_COLOR, weight=700, clip_id=clip_id)
    return window + line


def speech_bubble() -> str:
    """Return a manga-style speech bubble whose text types itself."""
    bubble = path(d=BUBBLE_SHAPE, fill=BUBBLE_FILL, stroke=BUBBLE_OUTLINE_COLOR, stroke_width=3)
    lines = "".join(typed_line(i, line) for i, line in enumerate(BUBBLE_LINES))
    return bubble + lines
