# ==========================================
# PocketAI Pro Theme
# Version 1.0
# ==========================================

# Colori principali

BACKGROUND = "#101010"
CARD = "#1B1B1B"

PRIMARY = "#00C853"
PRIMARY_LIGHT = "#00E676"
PRIMARY_DARK = "#009624"

TEXT = "#FFFFFF"
TEXT_SECONDARY = "#BDBDBD"

SUCCESS = "#00E676"
WARNING = "#FFD600"
DANGER = "#FF5252"

BORDER = "#00C853"

# Dimensioni

WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 900

CARD_RADIUS = 15
CARD_BORDER = 2

TITLE_SIZE = 30
SUBTITLE_SIZE = 18
TEXT_SIZE = 14

# Dashboard

HEADER_HEIGHT = 70
FOOTER_HEIGHT = 50

CHART_MIN_HEIGHT = 500

SIDE_PANEL_WIDTH = 260

# Indicatori

CONFIDENCE_START = 0

DEFAULT_SIGNAL = "WAIT"

FPS = 30

# Font

FONT_FAMILY = "Segoe UI"

# StyleSheet generale

APP_STYLE = f"""
QMainWindow {{
    background:{BACKGROUND};
}}

QWidget {{
    background:{BACKGROUND};
    color:{TEXT};
    font-family:{FONT_FAMILY};
}}

QLabel {{
    color:{TEXT};
}}

QFrame {{
    background:{CARD};
    border:{CARD_BORDER}px solid {BORDER};
    border-radius:{CARD_RADIUS}px;
}}
"""