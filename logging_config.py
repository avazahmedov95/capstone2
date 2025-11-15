import logging
import sys

def get_logger():
    logger = logging.getLogger("voice_image_app")
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s — %(levelname)s — %(module)s:%(lineno)d — %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        console = logging.StreamHandler(stream=sys.stdout)
        console.setLevel(logging.INFO)
        console.setFormatter(formatter)

        file = logging.FileHandler("app.log", encoding="utf-8")
        file.setLevel(logging.DEBUG)
        file.setFormatter(formatter)

        logger.addHandler(console)
        logger.addHandler(file)

    return logger
