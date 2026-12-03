import json
from pathlib import Path


class SettingsManager:

    def __init__(self):

        self.file = Path("app/config/settings.json")

        self.defaults = {
            "chart": {
                "x": 0,
                "y": 0,
                "width": 0,
                "height": 0
            },

            "broker": "Pocket Option",

            "timeframe": "1m",

            "theme": "green"
        }

        self.load()

    def load(self):

        if not self.file.exists():

            self.data = self.defaults.copy()

            self.save()

            return

        with open(self.file, "r", encoding="utf-8") as f:

            self.data = json.load(f)

    def save(self):

        self.file.parent.mkdir(parents=True, exist_ok=True)

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                self.data,
                f,
                indent=4
            )

    def get(self, key):

        return self.data.get(key)

    def set(self, key, value):

        self.data[key] = value

        self.save()

    def get_chart(self):

        return self.data["chart"]

    def set_chart(self, region):

        self.data["chart"] = region

        self.save()