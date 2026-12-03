class BodyDetector:

    def __init__(self):
        pass

    def analyze(self, candle):

        x = candle["x"]
        y = candle["y"]
        width = candle["width"]
        height = candle["height"]
        color = candle["color"]

        # Per ora il rettangolo trovato dal CandleDetector
        # viene considerato il corpo della candela.
        # Successivamente separeremo corpo e ombre.

        body_height = height
        body_width = width

        upper_wick = 0
        lower_wick = 0

        center_x = x + width // 2
        center_y = y + height // 2

        return {

            "x": x,
            "y": y,

            "center_x": center_x,
            "center_y": center_y,

            "width": width,
            "height": height,

            "body_width": body_width,
            "body_height": body_height,

            "upper_wick": upper_wick,
            "lower_wick": lower_wick,

            "color": color

        }