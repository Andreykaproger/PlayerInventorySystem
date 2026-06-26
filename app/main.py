from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.core.lifespan import lifespan
from app.services.exception_handler import InventoryException
from app.core.handlers import (
    global_exception_handler,
    validation_exception_handler,
    inventory_exception_handler
)
from app.routers.inventory import router


app = FastAPI(lifespan=lifespan)

app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(InventoryException, inventory_exception_handler)

app.include_router(router)