from typing import Mapping, Any

from BaseClasses import Region, Entrance, Location, MultiWorld, Item, ItemClassification
from ..AutoWorld import World
from .Options import RF2Options
from .Items import create_items, create_item
from .Regions import create_regions
from .Rules import set_rules

class RF2World(World):
    """
    A Team Fortress 2 server mod that turns the game into an endless rogue-like adventure based on Risk of Rain 2.
    """
    game = "Risk Fortress 2"
    options_dataclass = RF2Options
    options: RF2Options
    item_name_to_id = {}
    location_name_to_id = {}

    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)
        item_data: dict
        map_locations: dict
        required_parts: int

    def create_regions(self):
        create_regions(self)

    def create_items(self):
        create_items(self)

    def set_rules(self):
        set_rules(self)

    def create_item(self, name: str):
        return create_item(self, name)

    def fill_slot_data(self) -> Mapping[str, Any]:
        slot_data = {
            "Goal": self.options.Goal.value,
            "MinimumGoalDifficulty": self.options.MinimumGoalDifficulty.value,
            "MapCheckSpawnCount": self.options.MapCheckSpawnCount.value,
            "RefreshItemsOnNewRun": self.options.RefreshItemsOnNewRun.value,
            "RefreshItemsDifficultyIncrease": self.options.RefreshItemsDifficultyIncrease.value,
            "RequiredRobotParts": self.required_parts,
            "MapLocations": self.map_locations
        }

        return slot_data
