import redis
from redis import Redis

from app.core.config import settings
from app.core.logger import redis_logger
from app.core.logging_utils import log_error, log_success


try:
    redis_logger.info("Connecting to Redis...")

    r = Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        decode_responses=True,
        socket_connect_timeout=10.0,
        socket_timeout=10.0
    )

    r.ping()

    log_success(
        event_type="REDIS_CONNECTED",
        user_id="system",
        parameters=
            {
                "message":"Redis connected successfully"
            },
        endpoint=""
    )

    redis_logger.info(
        "Redis connected successfully"
    )

except redis.ConnectionError as e:

    log_error(
        event_type="REDIS_CONNECTED",
        user_id="system",
        error=str(
            {
                "message":f"Redis connection failed: {e}"
            }
        ),
        endpoint=""
    )

    redis_logger.critical(
        f"Redis connection failed: {e}"
    )

    raise ConnectionError(
        f"Cannot start without Redis: {e}"
    )

except redis.TimeoutError as e:

    log_error(
        event_type="REDIS_CONNECTED",
        user_id="system",
        error=str(
            {
                "message":f"Redis timeout: {e}"
            }
        ),
        endpoint=""
    )

    redis_logger.critical(
        f"Redis timeout: {e}"
    )

    raise TimeoutError(
        f"Redis timeout error: {e}"
    )