from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from datetime import datetime

from .logger import api_logger
from app.redis_client import r
from app.models import AddItem, UpdateItem, DeleteItem, ItemOffer, ResponseInventory
from app.scripts import load_script


scripts = {}

ERRORS_OFFER = {
    1: "Игрок 1 не найден",
    2: "Предмет первого игрока не найден",
    3: "Игрок 2 не найден",
    4: "Предмет второго игрока не найден",
    5: "Первый игрок не владеет первым предметом",
    6: "Второй игрок не владеет вторым предметом",
}

@asynccontextmanager
async def lifespan(app: FastAPI):

    add_item_script = load_script("add_item.lua")
    get_inventory_script = load_script("get_inventory_player.lua")
    update_item_script = load_script("update_item.lua")
    delete_item_script = load_script("delete_item.lua")
    item_offer_script = load_script("players_offer.lua")

    scripts["add_sha"] = r.script_load(add_item_script)
    scripts["get_sha"] = r.script_load(get_inventory_script)
    scripts["update_sha"] = r.script_load(update_item_script)
    scripts["delete_sha"] = r.script_load(delete_item_script)
    scripts["offer_sha"] = r.script_load(item_offer_script)
    yield

app = FastAPI(lifespan=lifespan)

def check_error(result, errors: dict):

    if result in errors:
        api_logger.warning(
            f"Error {result}: {errors[result]}"
        )

        raise HTTPException(
            status_code=404,
            detail=errors[result]
        )

@app.get("/")
def root():
    """Начальная страница."""

    api_logger.info("API is running")
    return {"message": "API is running"}

@app.post("/items/add")
def add_item(item: AddItem):
    """Добавление вещи в инвентарь игрока."""

    api_logger.info(
        f"Adding item {item.item_id} "
        f"for player {item.owner}"
    )

    time_now = str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    result = r.evalsha(
        scripts["add_sha"],
        0,
        item.name,
        item.owner,
        item.item_id,
        item.rarity,
        time_now
    )

    check_error(result, ERRORS_OFFER)

    return {
        "message": "New Item is added",
        "result": result
    }

@app.get(
    "/users/{owner}",
    response_model=ResponseInventory
)
def get_inventory(owner: str):
    """Просмотр инвентаря игрока."""

    api_logger.info("Getting player inventory")

    result = r.evalsha(
        scripts["get_sha"],
        0,
        owner
    )

    if result == 1:
        raise HTTPException(
            status_code=404,
            detail=f"Игрок {owner} не найден"
        )

    items = [
        {
            "name": item[0],
            "rarity": item[1]
        }
        for item in result
    ]

    return {
        "owner": owner,
        "items": items
    }

@app.delete("/items/delete")
def delete_item(item: DeleteItem):
    """Удаление вещи из инвентаря игрока."""

    api_logger.info(
        f"Deleting item {item.item_id} "
        f"from player {item.owner}"
    )

    result = r.evalsha(
        scripts["delete_sha"],
        0,
        item.owner,
        item.item_id
    )

    check_error(result, ERRORS_OFFER)

    return {
        "message": "Item is deleted",
        "result": result
    }

@app.patch("/items/update")
def update_item_property(item: UpdateItem):
    """Обновление свойства предмета игрока."""

    api_logger.info(
        f"player updating {item.property_name} "
        f"property to {item.new_property_parameter} "
        f"for {item.item_id}"
    )

    result = r.evalsha(
        scripts["update_sha"],
        1,
        item.property_name,
        item.new_property_parameter,
        item.item_id,
        item.owner
    )

    check_error(result, ERRORS_OFFER)

    return {
        "message": "Property is updated",
        f"{item.property_name}": item.new_property_parameter,
        "result": result
    }

@app.post("/users/offer")
def players_offer(data: ItemOffer):
    """Обмен предметами игроков."""

    api_logger.info(
        f"Trade requested: "
        f"{data.first_player_name}({data.first_player_item_id}) "
        f"and "
        f"{data.second_player_name}({data.second_player_item_id})"
    )

    result = r.evalsha(
        scripts["offer_sha"],
        0,
        data.first_player_item_id,
        data.second_player_item_id,
        data.first_player_name,
        data.second_player_name
    )

    check_error(result, ERRORS_OFFER)

    return {
        "message": "Offer is success",
        "result": result
    }