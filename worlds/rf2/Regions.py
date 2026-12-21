from BaseClasses import Region, Location
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import RF2World

def create_regions(world: "RF2World"):
    menu = create_region(world, "Menu")
    for name in world.options.MapWhitelist.value:
        region = create_region_and_connect(world, name, f"Menu -> {name}", menu)
        world.map_locations[name] = []
        total_checks = world.options.MapCheckTotal
        if name in world.options.MapCheckPlando.value.keys():
            total_checks = world.options.MapCheckPlando.value[name]

        for i in range(total_checks):
            loc_name = f"{name} - Crate Item {i + 1}"
            code = world.total_locations + 1
            if loc_name in world.location_name_to_id.keys():
                code = world.location_name_to_id[loc_name]
            else:
                code += world.player * 10000

            location = Location(world.player, loc_name, code, region)
            location.game = "Risk Fortress 2"
            region.locations.append(location)
            world.location_name_to_id[loc_name] = code
            world.map_locations[name].append(code)
            world.total_locations += 1


def create_region(world: "RF2World", name: str) -> Region:
    reg = Region(name, world.player, world.multiworld)
    world.multiworld.regions.append(reg)
    return reg


def create_region_and_connect(world: "RF2World",
                              name: str, entrancename: str, connected_region: Region, is_exit: bool = True) -> Region:

    reg: Region = create_region(world, name)
    entrance_region: Region
    exit_region: Region

    if is_exit:
        entrance_region = connected_region
        exit_region = reg
    else:
        entrance_region = reg
        exit_region = connected_region

    entrance_region.connect(exit_region, entrancename)
    return reg
