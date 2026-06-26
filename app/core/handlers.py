import json
import traceback

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core import logging_utils
from app.core.logger import api_logger
from app.services.exception_handler import InventoryException


def get_user_id_from_request(body: dict) -> str:
    return (
        body.get("owner")
        or body.get("first_player_name")
        or body.get("from_player")
        or body.get("username")
        or "anonymous"
    )

async def global_exception_handler(
        request: Request,
        exc: Exception
):

    tb = traceback.format_exc()

    logging_utils.log_error(
        event_type="UNHANDLED_EXCEPTION",
        user_id="system",
        error=str(
            {
                "Exception": exc,
                "Traceback": tb,
            }
        ),
        endpoint=request.url.path
    )

    return JSONResponse(
        status_code=500,
        content={"detail": "Iternal server error"}
    )

async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError
):
    body = await request.json()

    user_id = get_user_id_from_request(body)

    logging_utils.log_error(
        event_type="VALIDATION_ERROR",
        user_id=user_id,
        error=str(
            {
                "error": exc.errors()[0]["msg"]
            }
        ),
        endpoint=request.url.path
    )

    return JSONResponse(
        status_code=422,
        content=
        {
            "detail": exc.errors()[0]["msg"]
        }
    )


async def inventory_exception_handler(
        request: Request,
        exc: InventoryException
):
    api_logger.warning(
        f"Error: {exc.detail}"
    )

    logging_utils.log_error(
        event_type=exc.event_type,
        user_id=exc.user_id or "unknown",
        error=json.dumps(
            exc.detail, ensure_ascii=False
        ),
        endpoint=request.url.path
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail
        }
    )