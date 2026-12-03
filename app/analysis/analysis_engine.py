from app.analysis.trend_detector import TrendDetector
from app.analysis.market_structure_detector import MarketStructureDetector
from app.analysis.support_resistance_detector import SupportResistanceDetector


class AnalysisEngine:

    def __init__(self):

        self.trend_detector = TrendDetector()

        self.structure_detector = MarketStructureDetector()

        self.support_resistance_detector = SupportResistanceDetector()


        self.result = {

            "trend": "UNKNOWN",

            "trend_strength": 0,


            "structure": "UNKNOWN",

            "structure_points": [],


            "support": None,

            "resistance": None

        }


    def analyze(self, candles):

        if not candles:

            return self.result


        # -------------------------
        # Trend Analysis
        # -------------------------

        trend = self.trend_detector.analyze(candles)


        # -------------------------
        # Market Structure
        # -------------------------

        structure = self.structure_detector.analyze(candles)


        # -------------------------
        # Support Resistance
        # -------------------------

        zones = self.support_resistance_detector.analyze(candles)



        self.result = {

            "trend": trend["trend"],

            "trend_strength": trend["strength"],



            "structure": structure["structure"],

            "structure_points": structure["points"],



            "support": zones["support"],

            "resistance": zones["resistance"]

        }


        return self.result



    def get_result(self):

        return self.result