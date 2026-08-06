from pathlib import Path

import yaml

class Config:
    # Reads application configuration from config/config.yaml

    def __init__(self):
        project_root = Path(__file__).resolve().parent.parent
        config_file = project_root / "config" / "config.yaml"

        with open(config_file, "r", encoding="utf-8") as file:
            self.settings = yaml.safe_load(file) #This will load the YAML file into a Python dictionary

    def get(self):
        return self.settings


