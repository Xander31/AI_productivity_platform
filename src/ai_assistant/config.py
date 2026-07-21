import logging
import sys
from pathlib import Path

import structlog
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).parents[2]

##ENVIRONMENTAL_VARIABLES


class Settings(BaseSettings):
    environment: str
    api_key: str
    debug: bool = False
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env", env_file_encoding="utf-8"
    )


settings = Settings()


# STRUCTLOG
def configure_logging():
    logging.basicConfig(
        format="%(message)s", stream=sys.stdout, level=logging.DEBUG
    )  # Order: DEBUG, INFO, WARNING, ERROR

    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer(),
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
    )
