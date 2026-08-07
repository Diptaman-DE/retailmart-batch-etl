from .config import Config
from .logger import setup_logger

def main():
    logger = setup_logger()
    logger.info("Application started")
    config = Config()
    logger.info("Configuration Loaded Successfully")
    print(config.get())   # Temporary - will remove this later

if __name__ == "__main__":
    main()