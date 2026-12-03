class TrendDetector:

    def __init__(self):
        pass

    def analyze(self, candles):

        if len(candles) < 3:

            return {
                "trend": "UNKNOWN",
                "strength": 0
            }

        bullish = 0
        bearish = 0

        total_body = 0

        for candle in candles:

            if candle.bullish:
                bullish += 1

            if candle.bearish:
                bearish += 1

            total_body += candle.body_height

        avg_body = total_body / len(candles)

        if bullish > bearish:

            trend = "UPTREND"

            strength = int((bullish / len(candles)) * 100)

        elif bearish > bullish:

            trend = "DOWNTREND"

            strength = int((bearish / len(candles)) * 100)

        else:

            trend = "SIDEWAYS"

            strength = 50

        return {

            "trend": trend,

            "strength": strength,

            "bullish": bullish,

            "bearish": bearish,

            "average_body": avg_body

        }