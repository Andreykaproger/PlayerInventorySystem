from app.core.logger import api_logger
from app.core import error_utils, logging_utils
from app.repositories.inventory_repository import inventory_repository
from app.core.constants import ERRORS_GUD, ERRORS_ADD, ERRORS_TRADE


def root():
    """Начальная страница."""

    api_logger.info("API is running")

    logging_utils.log_success(
        event_type="FIRST_PAGE",
        user_id="",
        endpoint="/",
        parameters={
            "message": "API is running"
        }
    )

    return {"message": "API is running"}


def add_item(item):
    """Добавление вещи в инвентарь игрока."""

    api_logger.info(
        f"Adding item {item.item_id} "
        f"for player {item.owner}"
    )

    result = inventory_repository.add_item(item)

    error_utils.check_error(
        result,
        ERRORS_ADD,
        "ADD_ITEM",
        item.owner,
    )

    logging_utils.log_success(
        event_type="ADD_ITEM",
        user_id=item.owner,
        parameters=
            {
                "item_id": item.item_id,
                "item_name": item.name,
                "rarity": item.rarity,
            },
        endpoint="/items/add",
    )

    return {
        "message": "New Item is added",
        "result": result
    }


def get_inventory(owner: str):
    """Просмотр инвентаря игрока."""

    api_logger.info("Getting player inventory")

    result = inventory_repository.get_inventory(owner)

    if type(result) == int:
        error_utils.check_error(
            result,
            ERRORS_GUD,
            "GET_INVENTORY",
            owner,
        )

    items = []
    for item in result:
        if item[0] is None or item[1] is None:
            continue

        items.append(
            {
                "name": item[0],
                "rarity": item[1]
            }
        )

    logging_utils.log_success(
        event_type="GET_INVENTORY",
        user_id=owner,
        parameters=
            {
                "items": len(items),
                "preview": items[:3],
            },
        endpoint="/users/{owner}",
    )

    return {
        "owner": owner,
        "items": items
    }


def update_item_property(item):
    """Обновление свойства предмета игрока."""

    api_logger.info(
        f"player updating {item.property_name} "
        f"property to {item.new_property_parameter} "
        f"for {item.item_id}"
    )

    result = inventory_repository.update_item_property(item)

    error_utils.check_error(
        result,
        ERRORS_GUD,
        "UPDATE_ITEM",
        item.owner,
    )

    logging_utils.log_success(
        event_type="UPDATE_ITEM",
        user_id=item.owner,
        parameters=
            {
                "item_id": item.item_id,
                "updatable_property": item.property_name,
                "new value": item.new_property_parameter
            },
        endpoint="/items/update",
    )

    return {
        "message": "Property is updated",
        f"{item.property_name}": item.new_property_parameter,
        "result": result
    }


def delete_item(item):
    """Удаление вещи из инвентаря игрока."""

    api_logger.info(
        f"Deleting item {item.item_id} "
        f"from player {item.owner}"
    )

    result = inventory_repository.delete_item(item)

    error_utils.check_error(
        result,
        ERRORS_GUD,
        "DELETE_ITEM",
        item.owner,
    )

    logging_utils.log_success(
        event_type="DELETE_ITEM",
        user_id=item.owner,
        parameters=
            {
                "item": item.item_id
            },
        endpoint="/items/delete",
    )

    return {
        "message": "Item is deleted",
        "result": result
    }


def players_offer(data):
    """Обмен предметами игроков."""

    api_logger.info(
        f"Trade requested: "
        f"{data.first_player_name}({data.first_player_item_id}) "
        f"and "
        f"{data.second_player_name}({data.second_player_item_id})"
    )

    result = inventory_repository.trade_offer(data)

    error_utils.check_error(
        result,
        ERRORS_TRADE,
        "TRADE_OFFER",
        data.first_player_name,
    )

    logging_utils.log_success(
        event_type="TRADE_OFFER",
        user_id=data.first_player_name,
        parameters=
            {
                "from_player": data.first_player_name,
                "to_player": data.second_player_name,
                "item_1": data.first_player_item_id,
                "item_2": data.second_player_item_id,
            },
        endpoint="/users/offer",
    )

    return {
        "message": "Offer is success",
        "result": result
    }