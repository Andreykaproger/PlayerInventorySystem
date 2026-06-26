import clickhouse_connect
from clickhouse_connect.driver.exceptions import OperationalError
from urllib3.exceptions import TimeoutError

from app.core.config import settings
from app.core.logger import ch_logger


try:
    ch_logger.info("Connecting to ClickHouse...")

    client = clickhouse_connect.get_client(
        host=settings.ch_host,
        port=settings.ch_port,
        username=settings.ch_username,
        password=settings.ch_password,
        database=settings.ch_db,
    )

    ch_logger.info(
        "ClickHouse connected successfully"
    )

except OperationalError as e:

    ch_logger.critical(
        f"ClickHouse connection error: {e}"
    )

    raise ConnectionError(
        f"Cannot start without ClickHouse: {e}"
    )

except TimeoutError as e:

    ch_logger.critical(
        f"ClickHouse server timeout: {e}"
    )

    raise TimeoutError(
        f"ClickHouse timeout error: {e}"
    )