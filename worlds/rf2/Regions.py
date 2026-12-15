from BaseClasses import Region, Entrance, Location, MultiWorld, Item, ItemClassification
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import RF2World

def create_regions(world: "RF2World"):
    for name in world.options.MapWhitelist.value:
        pass