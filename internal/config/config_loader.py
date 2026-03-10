
import json
import os

class Config:

    def __init__(self):
        env = os.getenv("ENV", "dev")
        if env == "":
            env = "dev"
        config_file = f"internal/config/{env}.json"

        with open(config_file) as f:
            self.config = json.load(f)

    def get(self, key):
        return self.config.get(key)

config = Config()
