import cv2


class ChartDetector:

    def __init__(self):
        self.chart = None

    def detect(self, frame):

        if frame is None:
            return None

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        blur = cv2.GaussianBlur(gray, (5, 5), 0)

        edges = cv2.Canny(blur, 50, 150)

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        best = None
        best_area = 0

        for contour in contours:

            x, y, w, h = cv2.boundingRect(contour)

            area = w * h

            if area < 150000:
                continue

            ratio = w / h

            if ratio < 1.2:
                continue

            if area > best_area:
                best_area = area
                best = (x, y, w, h)

        if best is None:
            return None

        x, y, w, h = best

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3,
        )

        cv2.putText(
            frame,
            "Chart Found",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )

        self.chart = {
            "x": x,
            "y": y,
            "width": w,
            "height": h,
        }

        return self.chart