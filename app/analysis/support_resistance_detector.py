class SupportResistanceDetector:

    def __init__(self):
        pass


    def analyze(self, candles):

        if len(candles) < 5:

            return {
                "support": None,
                "resistance": None
            }


        highs = []
        lows = []


        for candle in candles:

            high = candle.y

            low = candle.y + candle.height

            highs.append(high)
            lows.append(low)


        resistance = self.find_resistance(highs)

        support = self.find_support(lows)


        return {

            "support": support,

            "resistance": resistance

        }


    def find_resistance(self, highs):

        if not highs:
            return None


        # prende la zona dove il prezzo ha trovato più volte un massimo
        resistance = min(highs)


        return resistance



    def find_support(self, lows):

        if not lows:
            return None


        # prende la zona dove il prezzo ha trovato più volte un minimo
        support = max(lows)


        return support