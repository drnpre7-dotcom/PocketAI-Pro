import cv2


class ChartSelector:

    def __init__(self):
        self.region = None

    def select(self, frame):

        x, y, w, h = cv2.selectROI(
            "Select Chart",
            frame,
            showCrosshair=True,
            fromCenter=False
        )

        cv2.destroyWindow("Select Chart")

        if w == 0 or h == 0:
            return None

        self.region = {
            "x": int(x),
            "y": int(y),
            "width": int(w),
            "height": int(h)
        }

        return self.region