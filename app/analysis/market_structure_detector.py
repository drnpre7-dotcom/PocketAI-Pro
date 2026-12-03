class MarketStructureDetector:

    def __init__(self):
        pass


    def analyze(self, candles):

        if len(candles) < 5:

            return {
                "structure": "UNKNOWN",
                "points": []
            }


        highs = []
        lows = []


        # Estrazione punti principali
        for candle in candles:

            high = candle.y

            low = candle.y + candle.height

            highs.append(high)
            lows.append(low)


        points = []


        # Analisi semplice della struttura
        for i in range(1, len(highs)):

            previous_high = highs[i-1]
            current_high = highs[i]

            previous_low = lows[i-1]
            current_low = lows[i]


            if current_high < previous_high:

                points.append("HH")


            elif current_high > previous_high:

                points.append("LH")


            if current_low < previous_low:

                points.append("HL")


            elif current_low > previous_low:

                points.append("LL")


        structure = self.calculate_structure(points)


        return {

            "structure": structure,

            "points": points

        }



    def calculate_structure(self, points):

        hh = points.count("HH")
        hl = points.count("HL")

        lh = points.count("LH")
        ll = points.count("LL")


        bullish_score = hh + hl

        bearish_score = lh + ll


        if bullish_score > bearish_score:

            return "BULLISH STRUCTURE"


        elif bearish_score > bullish_score:

            return "BEARISH STRUCTURE"


        else:

            return "SIDEWAYS"