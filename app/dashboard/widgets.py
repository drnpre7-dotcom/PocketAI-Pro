from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel
from PySide6.QtCore import Qt

from app.dashboard.theme import (
    CARD,
    BORDER,
    CARD_RADIUS,
    CARD_BORDER,
    TEXT,
    PRIMARY_LIGHT,
    TEXT_SIZE,
    SUBTITLE_SIZE,
)


class Card(QFrame):
    def __init__(self, title):
        super().__init__()

        self.setStyleSheet(f"""
            QFrame {{
                background:{CARD};
                border:{CARD_BORDER}px solid {BORDER};
                border-radius:{CARD_RADIUS}px;
            }}

            QLabel {{
                border:none;
                color:{TEXT};
            }}
        """)

        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(15, 15, 15, 15)
        self.layout.setSpacing(10)

        self.title = QLabel(title)
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setStyleSheet(f"""
            font-size:{SUBTITLE_SIZE}px;
            color:{PRIMARY_LIGHT};
            font-weight:bold;
        """)

        self.layout.addWidget(self.title)

        self.setLayout(self.layout)


class ValueCard(Card):

    def __init__(self, title, value="--"):
        super().__init__(title)

        self.value = QLabel(value)
        self.value.setAlignment(Qt.AlignCenter)

        self.value.setStyleSheet(f"""
            font-size:26px;
            font-weight:bold;
            color:{TEXT};
            border:none;
        """)

        self.layout.addWidget(self.value)

    def setValue(self, value):
        self.value.setText(str(value))


class StatusCard(Card):

    def __init__(self, title, status="WAIT"):
        super().__init__(title)

        self.status = QLabel(status)

        self.status.setAlignment(Qt.AlignCenter)

        self.status.setStyleSheet(f"""
            font-size:20px;
            font-weight:bold;
            color:{PRIMARY_LIGHT};
            border:none;
        """)

        self.layout.addWidget(self.status)

    def setStatus(self, text):
        self.status.setText(text)