import structlog

from ai_assistant.config import configure_logging

configure_logging()

logger = structlog.get_logger()

logger.info(
    "app_started",
    environment="development",
)

logger.info(
    "user_login",
    user_id=42,
    username="Xander",
)

logger.warning(
    "low_disk_space",
    disk="dev/sda1",
    remaining_gb=2,
)

logger.error(
    "database_connection_failed",
    database="postgres",
    retries=3,
)

logger.debug("app_entered_in_A_mode", environment="Deveeeelopment")
