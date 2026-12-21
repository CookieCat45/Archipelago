from ..generic.Rules import add_rule
from math import floor
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import RF2World

def set_rules(world: "RF2World"):
    for name in world.options.MapWhitelist.value:
        entrance = world.multiworld.get_entrance(f"Menu -> {name}", world.player)
        add_rule(entrance, lambda state, n=name: state.has(f"Map Pass - {n}", world.player))

    world.required_parts = floor(float(world.options.RobotPartsCount.value) * float(world.options.RobotPartsRequirement.value/100))
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Robot Part", world.player, world.required_parts)
