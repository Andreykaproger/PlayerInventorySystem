from app.logging.ch_logger import log_event


def log_success(
        event_type: str,
        user_id: str,
        endpoint: str,
        parameters: dict | None = None
):
    log_event(
        event_type=event_type,
        user_id=user_id,
        parameters=str(parameters or {}),
        status="SUCCESS",
        endpoint=endpoint
    )

def log_error(
        event_type: str,
        user_id: str,
        endpoint: str,
        error: str
):
    log_event(
        event_type=event_type,
        user_id=user_id,
        parameters=str({"error": error}), ## Пока незнаю надо тестить может убрать str и просто в параметрс оставлять error
        status="ERROR",
        endpoint=endpoint
    )