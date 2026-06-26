from fastapi.exceptions import HTTPException


class InventoryException(HTTPException):

    def __init__(
            self,
            status_code: int,
            detail: str,
            event_type: str,
            user_id: str | None = None,
    ):
        super().__init__(
            status_code=status_code,
            detail=detail
        )

        self.event_type = event_type
        self.user_id = user_id