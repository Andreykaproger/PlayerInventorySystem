from app.database.clickhouse_client import client
from app.core.logger import ch_logger


def log_event(
    event_type: str,
    user_id: str,
    parameters: str,
    status: str,
    endpoint: str
):

    try:
        client.insert(
            "logs",
            [[
                event_type,
                user_id,
                parameters,
                status,
                endpoint,
            ]],
            column_names=[
                "event_type",
                "user_id",
                "parameters",
                "status",
                "endpoint"
            ]
        )

    except Exception as e:

        ch_logger.error(
            f"Failed to write log: {e}"
        )