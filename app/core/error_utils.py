from app.services.exception_handler import InventoryException


def check_error(
        result,
        errors: dict,
        event_type: str,
        user_id: str,
):
    if result in errors:

        raise InventoryException(
            status_code=errors[result][0],
            detail=errors[result][1],
            event_type=event_type,
            user_id=user_id
        )