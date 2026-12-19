CANVAS_WIDTH = 680
CANVAS_HEIGHT = 400

BACKGROUND_COLOR = "#CDEFF4"

BODY_COLOR = "#8FD6E8"
OUTLINE_COLOR = "#4C86A8"
OUTLINE_WIDTH = 2.5
EAR_INNER_COLOR = "#F4ADA6"
TAIL_TIP_COLOR = "#F6C6C0"
TOE_COLOR = "#E79A9A"

EYE_COLOR = "#2A1414"
IRIS_COLOR = "#5A2C22"
HIGHLIGHT_COLOR = "#FFFFFF"
SPARKLE_COLOR = "#F2B84B"
BLUSH_COLOR = "#F49B9B"
BLUSH_LINE_COLOR = "#E06A6A"
NOSE_COLOR = "#3A1C1C"
MOUTH_COLOR = "#C24A5A"
MOUTH_OUTLINE_COLOR = "#7A2A32"
TONGUE_COLOR = "#F08A96"

BLINK_DURATION = 4.5
BOUNCE_DURATION = 2.4

PANEL_WIDTH = 680
PANEL_BACKGROUND = "#1B1035"
PANEL_BORDER = "#3C3489"
PANEL_ACCENT = "#F2B84B"

INVENTORY_CATEGORY_COLOR = "#CECBF6"
INVENTORY_LABEL_COLOR = "#EEEDFE"
SLOT_BOTTOM_COLOR = "#120A24"

RARITIES = {
    "legendary": {"frame": "#F2B84B", "glow": "#3A2A10"},
    "epic": {"frame": "#B48CF2", "glow": "#2A1A45"},
    "rare": {"frame": "#6FC1DE", "glow": "#13283A"},
}

INVENTORY_CATEGORIES = [
    ("Frontend", [
        ("html5", "HTML5", "rare"),
        ("css3", "CSS3", "rare"),
        ("javascript", "JavaScript", "epic"),
        ("react", "React", "legendary"),
        ("vite", "Vite", "rare"),
        ("tailwindcss", "Tailwind", "rare"),
    ]),
    ("Backend", [
        ("python", "Python", "legendary"),
        ("fastapi", "FastAPI", "epic"),
        ("postgresql", "PostgreSQL", "epic"),
    ]),
    ("Testing", [
        ("pytest", "Pytest", "rare"),
        ("vitest", "Vitest", "rare"),
    ]),
    ("Herramientas", [
        ("git", "Git", "epic"),
        ("jira", "Jira", "rare"),
        ("vercel", "Vercel", "rare"),
        ("figma", "Figma", "rare"),
    ]),
]
