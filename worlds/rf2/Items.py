from BaseClasses import Region, Entrance, Location, MultiWorld, Item, ItemClassification
from typing import TYPE_CHECKING, Dict

if TYPE_CHECKING:
    from . import RF2World

class RF2Item(Item):
    game = "Risk Fortress 2"

def create_items(world: "RF2World"):
    itempool = []
    for name in world.options.MapWhitelist.value:
        itempool.append(create_item(world, f"Map Pass - {name}"))

    for i in range(world.options.RobotPartsCount):
        itempool.append(create_item(world, "Robot Part"))

    total = world.total_locations-len(itempool)
    junk = ["Normal Item", "Genuine Item", "Unusual Item", "Collector's Item", "Strange Item", "Haunted Item"]
    weights: list = [world.options.NormalItemWeight, world.options.GenuineItemWeight, world.options.UnusualItemWeight,
               world.options.CollectorItemWeight, world.options.StrangeItemWeight, world.options.HauntedItemWeight]
    for i in range(total):
        itempool.append(create_item(world, world.random.choices(junk, weights=weights, k=1)[0]))

    world.multiworld.itempool += itempool

def create_item(world: "RF2World", name: str) -> RF2Item:
    if name not in world.item_data.keys():
        create_item_data(world, name)

    return RF2Item(name, world.item_data[name]["classification"], world.item_data[name]["code"], world.player)

def create_item_data(world: "RF2World", name: str) -> Dict:
    item_data = {}
    classification = ItemClassification.filler
    if "Map Pass - " in name or name == "Robot Part":
        classification = ItemClassification.progression

    item_data["classification"] = classification
    code = len(world.item_data) + 1 + (world.player * 10000)
    item_data["code"] = code
    world.item_data[name] = item_data
    world.item_name_to_id[name] = code
    return item_data
