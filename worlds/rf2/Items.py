from BaseClasses import Item, ItemClassification
from typing import TYPE_CHECKING, Dict, List

if TYPE_CHECKING:
    from . import RF2World

class RF2Item(Item):
    game = "Risk Fortress 2"

item_ids = {
    "Normal Item": 1,
    "Genuine Item": 2,
    "Unusual Item": 3,
    "Haunted Item": 4,
    "Collector's Item": 5,
    "Strange Item": 6,
    "Robot Part": 7,
    "Stun Trap": 8,
    "Scaventron Trap": 9,
}

trap_items = [
    "Stun Trap",
    "Scaventron Trap",
]

useful_items = [
    "Unusual Item",
    "Collector's Item",
]

prog_items = [
    "Robot Part"
]

def create_items(world: "RF2World"):
    # create this data first to avoid ID conflicts with dynamic IDs
    for item in item_ids.keys():
        create_item_data(world, item)

    itempool = []
    for name in world.options.MapWhitelist.value:
        item_name = f"Map Pass - {name}"
        if name in world.options.MapStartingPool.value:
            world.multiworld.push_precollected(create_item(world, item_name))
            continue
        itempool.append(create_item(world, item_name))

    for i in range(world.options.RobotPartsCount):
        itempool.append(create_item(world, "Robot Part"))

    total = world.total_locations-len(itempool)
    junk_weights: Dict = {"Normal Item": world.options.NormalItemWeight, "Genuine Item": world.options.GenuineItemWeight,
                          "Unusual Item": world.options.UnusualItemWeight, "Collector's Item": world.options.CollectorItemWeight,
                          "Strange Item": world.options.StrangeItemWeight, "Haunted Item": world.options.HauntedItemWeight,
                          "Stun Trap": world.options.StunTrapWeight, "Scaventron Trap": world.options.ScaventronTrapWeight}

    for i in range(total):
        itempool.append(create_item(world, world.random.choices(list(junk_weights.keys()), weights=list(junk_weights.values()), k=1)[0]))

    world.multiworld.itempool += itempool

def create_item(world: "RF2World", name: str) -> RF2Item:
    if name not in world.item_data.keys():
        create_item_data(world, name)

    return RF2Item(name, world.item_data[name]["classification"], world.item_data[name]["code"], world.player)

def create_item_data(world: "RF2World", name: str) -> Dict:
    item_data = {}
    classification = ItemClassification.filler
    code = item_ids.get(name, 1+len(world.item_data))
    if name in prog_items:
        if name == "Robot Part":
            classification = ItemClassification.progression_skip_balancing
        else:
            classification = ItemClassification.progression
    elif name in useful_items:
        classification = ItemClassification.useful
    elif name in trap_items:
        classification = ItemClassification.trap

    if "Map Pass - " in name:
        classification = ItemClassification.progression
        if name in world.item_name_to_id.keys():
            code = world.item_name_to_id[name]
        else:
            code += world.player * 10000

    item_data["classification"] = classification
    item_data["code"] = code
    world.item_data[name] = item_data
    world.item_name_to_id[name] = code
    return item_data
