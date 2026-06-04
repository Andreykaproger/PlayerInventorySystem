from enum import Enum
from pydantic import BaseModel, Field


class Rarity(str, Enum):
    gray = "common"
    blue = "blue"
    purple = "purple"
    red = "red"
    yellow = "yellow"

class AddItem(BaseModel):
    item_id: int = Field(gt=0)
    name: str = Field(min_length=1)
    rarity: Rarity
    owner: str = Field(min_length=1)

class InventoryItem(BaseModel):
    name: str
    rarity: str

class ResponseInventory(BaseModel):
    owner: str
    items: list[InventoryItem]

class UpdateItem(BaseModel):
    item_id: int
    property_name: str
    new_property_parameter: str
    owner: str

class DeleteItem(BaseModel):
    item_id: int
    owner: str

class ItemOffer(BaseModel):
    first_player_item_id: int
    second_player_item_id: int
    first_player_name: str
    second_player_name: str




