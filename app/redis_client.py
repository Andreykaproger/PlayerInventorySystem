import redis

from .logger import redis_logger
from settings import settings
from redis import Redis


try:
    redis_logger.info("Connecting to Redis...")

    r = Redis(
        host= settings.redis_host,
        port= settings.redis_port,
        decode_responses=True,
        socket_connect_timeout=10.0,
        socket_timeout=5.0
    )

    r.ping()
    redis_logger.info(
        "Redis connected successfully"
    )
except redis.ConnectionError as e:
    redis_logger.error(
        f"Redis connection failed: {e}"
    )
except redis.TimeoutError as e:
    redis_logger.error(
        f"Redis timeout: {e}"
    )







