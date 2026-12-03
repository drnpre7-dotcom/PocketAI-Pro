class ChartCrop:

    def __init__(self):
        pass

    def crop(self, frame, chart):

        if frame is None:
            return None

        if chart is None:
            return frame

        x = chart["x"]
        y = chart["y"]
        w = chart["width"]
        h = chart["height"]

        return frame[y:y+h, x:x+w]