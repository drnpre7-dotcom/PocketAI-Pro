import cv2

from app.vision.screen_capture import ScreenCapture
from app.vision.chart_detector import ChartDetector
from app.vision.chart_crop import ChartCrop
from app.vision.chart_selector import ChartSelector
from app.vision.candle_detector import CandleDetector
from app.vision.body_detector import BodyDetector

from app.analysis.trend_detector import TrendDetector

from app.config.settings_manager import SettingsManager
from app.models.market_candle import MarketCandle


class VisionEngine:

    def __init__(self):

        self.capture = ScreenCapture()
        self.detector = ChartDetector()
        self.chart_crop = ChartCrop()
        self.selector = ChartSelector()

        self.candle_detector = CandleDetector()
        self.body_detector = BodyDetector()
        self.trend_detector = TrendDetector()

        self.settings = SettingsManager()

        self.chart_region = self.settings.get_chart()

        if self.chart_region["width"] == 0:
            self.chart_region = None

        self.current_frame = None
        self.market_candles = []

        self.trend = "UNKNOWN"
        self.trend_strength = 0

    # -------------------------------------------------

    def update(self):

        frame = self.capture.capture()

        if frame is None:
            return None

        # -------------------------
        # Trova il grafico
        # -------------------------

        if self.chart_region:

            chart = self.chart_crop.crop(
                frame,
                self.chart_region
            )

        else:

            info = self.detector.detect(frame)

            chart = self.chart_crop.crop(
                frame,
                info
            )

        if chart is None:
            self.current_frame = frame
            return frame

        # -------------------------
        # Candle Detection
        # -------------------------

        result = self.candle_detector.detect(chart)

        self.market_candles = []

        for index, candle in enumerate(result["candles"]):

            body = self.body_detector.analyze(candle)

            mc = MarketCandle()

            mc.index = index

            mc.x = body["x"]
            mc.y = body["y"]

            mc.width = body["width"]
            mc.height = body["height"]

            mc.body_width = body["body_width"]
            mc.body_height = body["body_height"]

            mc.upper_wick = body["upper_wick"]
            mc.lower_wick = body["lower_wick"]

            mc.color = body["color"]

            mc.bullish = mc.color == "GREEN"
            mc.bearish = mc.color == "RED"

            self.market_candles.append(mc)

            # Disegna il rettangolo della candela
            cv2.rectangle(
                chart,
                (mc.x, mc.y),
                (mc.x + mc.width, mc.y + mc.height),
                (255, 255, 0),
                1
            )

        # -------------------------
        # Trend Analysis
        # -------------------------

        trend = self.trend_detector.analyze(self.market_candles)

        self.trend = trend["trend"]
        self.trend_strength = trend["strength"]

        # -------------------------
        # Informazioni sullo schermo
        # -------------------------

        cv2.putText(
            frame,
            f"Candles: {len(self.market_candles)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Trend: {self.trend}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Strength: {self.trend_strength}%",
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        self.current_frame = frame

        return frame

    # -------------------------------------------------

    def select_chart(self):

        frame = self.capture.capture()

        region = self.selector.select(frame)

        if region:

            self.chart_region = region
            self.settings.set_chart(region)

        return region

    # -------------------------------------------------

    def get_market_candles(self):

        return self.market_candles

    # -------------------------------------------------

    def get_trend(self):

        return {
            "trend": self.trend,
            "strength": self.trend_strength
        }

    # -------------------------------------------------

    def get_frame(self):

        return self.current_frame