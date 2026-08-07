from pathlib import Path

import yaml

class Config: ## Class is something like a blueprint for creating objects. It defines the properties and behaviors that the objects created from it will have. In this case, the Config class is designed to read and store configuration settings from a YAML file.
    # Reads application configuration from config/config.yaml

    def __init__(self):  ## This is the constructor, it initializes the object. self means 'this object'.The __init__ method is a special method in Python classes. It is called when an object is created from the class and allows the class to initialize the attributes of the class. In this case, it initializes the settings attribute by reading from a YAML configuration file.
        project_root = Path(__file__).resolve().parent.parent
        config_file = project_root / "config" / "config.yaml" #contains the path to our YAML configuration file.

        with open(config_file, "r", encoding="utf-8") as file:
            self.settings = yaml.safe_load(file) #This will load the YAML file into a Python dictionary

    def get(self):
        return self.settings


