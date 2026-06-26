from redis.exceptions import RedisError

from app.database.redis_client import r
from app.core.logger import redis_logger
from app.core.script_registry import scripts
from app.core.logging_utils import log_error


def execute_script(
        sha_name: str,
        num_keys: int,
        *args
):
    try:
        return r.evalsha(
            scripts[sha_name],
            num_keys,
            *args
        )

    except RedisError as e:

        log_error(
            event_type="REDIS_SCRIPT_EXECUTE",
            user_id="system",
            error=str(
                {
                    "message":f"Redis script {sha_name} execute failed: {e}"
                }
            ),
            endpoint=""
        )

        redis_logger.error(
            f"Redis operation failed: {e}"
        )

        raise