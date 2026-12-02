import mss
import numpy as np
import cv2


class ScreenCapture:

    def __init__(self):
        self.sct = mss.MSS()

    def capture(self):
        monitor = self.sct.monitors[1]

        screenshot = self.sct.grab(monitor)

        img = np.array(screenshot)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        return img


if __name__ == "__main__":

    sc = ScreenCapture()

    while True:

        frame = sc.capture()

        cv2.imshow("PocketAI Vision", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cv2.destroyAllWindows()