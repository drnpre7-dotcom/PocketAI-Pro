from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
import cv2

from app.vision.vision_engine import VisionEngine
from app.utils.window_manager import WindowManager

from app.dashboard.theme import *
from app.dashboard.widgets import Card, ValueCard, StatusCard


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("PocketAI Pro")
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setStyleSheet(APP_STYLE)

        self.window_manager = WindowManager(self)

        central = QWidget()
        self.setCentralWidget(central)

        main = QVBoxLayout()
        main.setContentsMargins(15, 15, 15, 15)
        main.setSpacing(15)

        # ==========================
        # HEADER
        # ==========================

        header = QHBoxLayout()

        title = QLabel("🟢 PocketAI Pro")
        title.setStyleSheet(f"""
            font-size:{TITLE_SIZE}px;
            font-weight:bold;
            color:{PRIMARY_LIGHT};
        """)

        live = QLabel("● LIVE")
        live.setAlignment(Qt.AlignRight)
        live.setStyleSheet(f"""
            font-size:18px;
            color:{SUCCESS};
            font-weight:bold;
        """)

        header.addWidget(title)
        header.addStretch()
        header.addWidget(live)

        main.addLayout(header)

        # ==========================
        # TOOLBAR
        # ==========================

        toolbar = QHBoxLayout()

        self.btn_select = QPushButton("📌 Select Chart")
        self.btn_start = QPushButton("▶ Start")
        self.btn_stop = QPushButton("⏸ Stop")
        self.btn_settings = QPushButton("⚙ Settings")

        self.btn_select.setMinimumHeight(40)

        toolbar.addWidget(self.btn_select)
        toolbar.addWidget(self.btn_start)
        toolbar.addWidget(self.btn_stop)
        toolbar.addStretch()
        toolbar.addWidget(self.btn_settings)

        main.addLayout(toolbar)

        # ==========================
        # STATUS
        # ==========================

        top = QHBoxLayout()

        self.vision = StatusCard("Vision Engine", "READY")
        self.analysis = StatusCard("Analysis Engine", "READY")
        self.confidence = ValueCard("Confidence", "0%")
        self.signal = StatusCard("Signal", "WAIT")

        top.addWidget(self.vision)
        top.addWidget(self.analysis)
        top.addWidget(self.confidence)
        top.addWidget(self.signal)

        main.addLayout(top)

        # ==========================
        # CHART
        # ==========================

        self.chart = Card("Chart Area")
        self.chart.setMinimumHeight(CHART_MIN_HEIGHT)

        self.chart_label = QLabel()
        self.chart_label.setAlignment(Qt.AlignCenter)
        self.chart_label.setStyleSheet("border:none;")

        self.chart.layout.addWidget(self.chart_label)

        main.addWidget(self.chart)

        # ==========================
        # INDICATORS
        # ==========================

        indicators = QHBoxLayout()

        self.trend = ValueCard("Trend", "--")
        self.rsi = ValueCard("RSI", "--")
        self.support = ValueCard("Support", "--")
        self.resistance = ValueCard("Resistance", "--")
        self.bos = ValueCard("BOS", "--")
        self.fvg = ValueCard("FVG", "--")

        indicators.addWidget(self.trend)
        indicators.addWidget(self.rsi)
        indicators.addWidget(self.support)
        indicators.addWidget(self.resistance)
        indicators.addWidget(self.bos)
        indicators.addWidget(self.fvg)

        main.addLayout(indicators)

        # ==========================
        # FOOTER
        # ==========================

        footer = QLabel("PocketAI Pro v1.0")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""
            color:gray;
            font-size:12px;
        """)

        main.addWidget(footer)

        central.setLayout(main)

        # ==========================
        # ENGINE
        # ==========================

        self.vision_engine = VisionEngine()

        self.btn_select.clicked.connect(self.select_chart)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def select_chart(self):

        self.timer.stop()

        self.window_manager.hide_then(self._select_chart)

    def _select_chart(self):

        region = self.vision_engine.select_chart()

        self.window_manager.show_window()

        if region:
            print("Chart Selected:", region)

        self.timer.start(30)

    def update_frame(self):

        frame = self.vision_engine.update()

        if frame is None:
            return

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        h, w, ch = frame.shape

        image = QImage(
            frame.data,
            w,
            h,
            ch * w,
            QImage.Format.Format_RGB888,
        )

        pixmap = QPixmap.fromImage(image)

        self.chart_label.setPixmap(
            pixmap.scaled(
                self.chart_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )