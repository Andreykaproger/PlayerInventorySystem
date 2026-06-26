from datetime import datetime

from app.repositories.redis_repository import execute_script


class InventoryRepository:

    @staticmethod
    def add_item(item):
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return execute_script(
            "add_sha",
            0,
            item.name,
            item.owner,
            item.item_id,
            item.rarity,
            time_now
        )

    @staticmethod
    def get_inventory(owner):

        return execute_script(
            "get_sha",
            0,
            owner
        )

    @staticmethod
    def update_item_property(item):

        return execute_script(
            "update_sha",
            1,
            item.property_name,
            item.new_property_parameter,
            item.item_id,
            item.owner
        )

    @staticmethod
    def delete_item(item):

        return execute_script(
            "delete_sha",
            0,
            item.owner,
            item.item_id
        )

    @staticmethod
    def trade_offer(data):

        return execute_script(
            "offer_sha",
            0,
            data.first_player_item_id,
            data.second_player_item_id,
            data.first_player_name,
            data.second_player_name
        )

inventory_repository = InventoryRepository()