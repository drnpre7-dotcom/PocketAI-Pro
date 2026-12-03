import cv2
import numpy as np


class ColorDetector:

    def __init__(self):

        self.lower_green = np.array([35, 40, 40])
        self.upper_green = np.array([90, 255, 255])

        self.lower_red1 = np.array([0, 40, 40])
        self.upper_red1 = np.array([10, 255, 255])

        self.lower_red2 = np.array([170, 40, 40])
        self.upper_red2 = np.array([180, 255, 255])

    def detect(self, frame):

        if frame is None:
            return None

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        green = cv2.inRange(
            hsv,
            self.lower_green,
            self.upper_green
        )

        red1 = cv2.inRange(
            hsv,
            self.lower_red1,
            self.upper_red1
        )

        red2 = cv2.inRange(
            hsv,
            self.lower_red2,
            self.upper_red2
        )

        red = cv2.bitwise_or(red1, red2)

        return {
            "green": green,
            "red": red
        }