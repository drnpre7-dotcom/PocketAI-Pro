import cv2
import numpy as np


class CandleDetector:

    def __init__(self):
        pass

    def detect(self, frame):

        if frame is None:
            return {
                "green": np.zeros((1, 1), dtype=np.uint8),
                "red": np.zeros((1, 1), dtype=np.uint8),
                "candles": []
            }

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # ==========================
        # GREEN
        # ==========================

        lower_green = np.array([35, 40, 40])
        upper_green = np.array([90, 255, 255])

        green_mask = cv2.inRange(
            hsv,
            lower_green,
            upper_green
        )

        # ==========================
        # RED
        # ==========================

        lower_red1 = np.array([0, 40, 40])
        upper_red1 = np.array([10, 255, 255])

        lower_red2 = np.array([170, 40, 40])
        upper_red2 = np.array([180, 255, 255])

        red_mask1 = cv2.inRange(
            hsv,
            lower_red1,
            upper_red1
        )

        red_mask2 = cv2.inRange(
            hsv,
            lower_red2,
            upper_red2
        )

        red_mask = cv2.bitwise_or(
            red_mask1,
            red_mask2
        )

        candles = []

        candles.extend(
            self.find_candles(
                green_mask,
                "GREEN"
            )
        )

        candles.extend(
            self.find_candles(
                red_mask,
                "RED"
            )
        )

        candles.sort(key=lambda c: c["x"])

        return {
            "green": green_mask,
            "red": red_mask,
            "candles": candles
        }

    def find_candles(self, mask, color):

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        result = []

        for contour in contours:

            x, y, w, h = cv2.boundingRect(contour)

            if w < 2:
                continue

            if h < 8:
                continue

            area = w * h

            if area < 20:
                continue

            result.append({

                "x": x,

                "y": y,

                "width": w,

                "height": h,

                "color": color

            })

        return result