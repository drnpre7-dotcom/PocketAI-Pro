import cv2
import numpy as np


class ChartDetector:

    def __init__(self):
        pass

    def detect(self, frame):

        if frame is None:
            return None

        h, w = frame.shape[:2]

        info = {
            "width": w,
            "height": h,
            "center": (w // 2, h // 2),
        }

        return info