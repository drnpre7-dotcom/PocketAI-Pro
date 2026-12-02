import cv2

from app.vision.screen_capture import ScreenCapture
from app.vision.chart_detector import ChartDetector


class VisionEngine:

    def __init__(self):
        self.capture = ScreenCapture()
        self.detector = ChartDetector()

        self.current_frame = None

    def update(self):

        # Cattura lo schermo
        frame = self.capture.capture()

        # Analizza il frame
        info = self.detector.detect(frame)

        # Disegna la risoluzione sullo schermo
        if info:
            cv2.putText(
                frame,
                f"{info['width']} x {info['height']}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )

        self.current_frame = frame

        return self.current_frame

    def get_frame(self):
        return self.current_frame