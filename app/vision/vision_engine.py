from app.vision.screen_capture import ScreenCapture


class VisionEngine:

    def __init__(self):

        self.capture = ScreenCapture()

        self.current_frame = None

    def update(self):

        self.current_frame = self.capture.capture()

        return self.current_frame

    def get_frame(self):

        return self.current_frame