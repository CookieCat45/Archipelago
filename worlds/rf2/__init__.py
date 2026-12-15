from BaseClasses import Region, Entrance, Location, MultiWorld, Item, ItemClassification
from ..AutoWorld import World
from .Options import RF2Options
from .Items import create_items
from .Regions import create_regions

class RF2World(World):
    """
    A Team Fortress 2 server mod that turns the game into an endless rogue-like adventure based on Risk of Rain 2.
    """
    game = "Risk Fortress 2"
    options_dataclass = RF2Options
    options: RF2Options

    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)

    def create_regions(self):
        create_regions(self)

    def create_items(self):
        create_items(self)