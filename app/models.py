from typing_extensions import Self

from enum import Enum
from pydantic import BaseModel, Field, model_validator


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

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if (
                self.property_name == "rarity"
                and self.new_property_parameter not in Rarity._value2member_map_
        ):
            raise ValueError(
                f"Invalid rarity: {self.new_property_parameter}"
            )

        return self

class DeleteItem(BaseModel):
    item_id: int
    owner: str

class ItemOffer(BaseModel):
    first_player_item_id: int
    second_player_item_id: int
    first_player_name: str
    second_player_name: str