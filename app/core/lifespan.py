from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.redis_client import r
from lua.scripts import load_script
from app.core.script_registry import SCRIPT_FILES, scripts


@asynccontextmanager
async def lifespan(app: FastAPI):

    for key, value in SCRIPT_FILES.items():
        scripts[key] = r.script_load(
            load_script(value)
        )
    yield