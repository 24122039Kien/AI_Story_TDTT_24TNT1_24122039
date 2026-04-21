from __future__ import annotations
import random
import uuid

from app.domain.models import Item, GameState


class LootEngine:
    def generate_loot(self, game_state: GameState) -> list[Item]:
        loot: list[Item] = []

        # tỉ lệ rơi đồ
        if random.random() < 0.7:
            loot.append(self._random_weapon())

        if random.random() < 0.5:
            loot.append(self._random_consumable())

        return loot

    def _random_weapon(self) -> Item:
        names = [
            "Kiếm lạ", "Rìu chiến", "Dao cổ", "Cung săn",
        ]
        return Item(
            item_id=str(uuid.uuid4()),
            name=random.choice(names),
            item_type="weapon",
            power=random.randint(3, 10),
            quantity=1,
        )

    def _random_consumable(self) -> Item:
        return Item(
            item_id=str(uuid.uuid4()),
            name="Thuốc hồi phục",
            item_type="consumable",
            power=random.randint(10, 25),
            quantity=1,
        )