import logging
from pathlib import Path

def setup_logger():

    project_root = Path(__file__).resolve().parent.parent
    log_dir = project_root / "logs"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "retailmart.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        filename=log_file,
        filemode="a" 
    )

    return logging.getLogger(__name__)
