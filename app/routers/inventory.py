from fastapi import APIRouter

from app.services import inventory_service
from app.models import (
    AddItem,
    ResponseInventory,
    UpdateItem,
    DeleteItem,
    ItemOffer
)


router = APIRouter(
    prefix="",
    tags=["Inventory"]
)


@router.get("/")
def root():
    return inventory_service.root()


@router.post("/items/add")
def add_items(item: AddItem): ## НУЖЕН ТЕСТ
    return inventory_service.add_item(item)


@router.get(
    "/users/{owner}",
    response_model=ResponseInventory
)
def get_inventory(owner: str):
    return inventory_service.get_inventory(owner)


@router.patch("/items/update")
def update_item(item: UpdateItem):
    return inventory_service.update_item_property(item)


@router.delete("/items/delete")
def delete_item(item: DeleteItem):
    return inventory_service.delete_item(item)


@router.post("/users/offer")
def trade_offer(data: ItemOffer):
    return inventory_service.players_offer(data)