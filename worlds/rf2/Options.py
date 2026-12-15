from dataclasses import dataclass
from Options import PerGameCommonOptions, StartInventoryPool, Range, OptionList, Choice

class RobotPartsRequirement(Range):
    """The amount of Robot Parts that need to be found to complete your goal, in percentage of the total."""
    range_start = 5
    range_end = 100
    default = 90


class RobotPartsCount(Range):
    """The total amount of Robot Parts in the item pool."""
    range_start = 10
    range_end = 100
    default = 50


class Goal(Choice):
    """robot_parts: Collect all required Robot Parts.
    robotfactory_parts: Collect all required Robot Parts and finish Robot Factory.
    gravestone_parts: Collect all required Robot Parts and obliterate yourself at the gravestone in Hellscape."""
    option_robot_parts = 0
    option_robotfactory_parts = 1
    option_gravestone_parts = 2
    default = 1


class MapWhitelist(OptionList):
    """A list of maps that can have Archipelago items spawn inside them.
    You will need to have the 'Map Pass' item for the map before the Archipelago items are able to spawn.
    You shouldn't put maps here that can't spawn items at all (e.g. Robotfactory).
    Note that the full filename of the map is not required.
    If you put 'rf2_sawmill' it will work on any version of that map as long as the map's name contains that text."""
    default = (
        "rf2_sawmill",
        "rf2_underground",
        "rf2_isolation",
        "rf2_tropics",
        "rf2_bigrock",
        "rf2_mannworks",
        "rf2_metro",
        "rf2_area_52",
        "rf2_rottenburg",
        "rf2_spybase",
    )


class MapCheckTotal(Range):
    """The total number of Archipelago locations that will be placed in each available map."""
    range_start = 5
    range_end = 50
    default = 8


class MapCheckSpawnCount(Range):
    """The amount of Archipelago checks that will attempt to spawn each time you visit a map that has them.
    This option is different from MapCheckTotal. It can potentially force you to visit a map multiple times in order to clear all the Archipelago checks."""
    range_start = 5
    range_end = 50
    default = 8


class NormalItemWeight(Range):
    """The weight of Normal quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 60


class GenuineItemWeight(Range):
    """The weight of Genuine quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 18


class UnusualItemWeight(Range):
    """The weight of Unusual quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 2


class StrangeItemWeight(Range):
    """The weight of Strange quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 10


class CollectorItemWeight(Range):
    """The weight of Collector's quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 10


class HauntedItemWeight(Range):
    """The weight of Haunted quality items in the junk item pool."""
    range_start = 0
    range_end = 100
    default = 0


@dataclass
class RF2Options(PerGameCommonOptions):
    RobotPartsCount: RobotPartsCount
    RobotPartsRequirement: RobotPartsRequirement
    Goal: Goal
    MapWhitelist: MapWhitelist
    MapCheckTotal: MapCheckTotal
    MapCheckSpawnCount: MapCheckSpawnCount
    NormalItemWeight: NormalItemWeight
    GenuineItemWeight: GenuineItemWeight
    UnusualItemWeight: UnusualItemWeight
    StrangeItemWeight: StrangeItemWeight
    CollectorItemWeight: CollectorItemWeight
    HauntedItemWeight: HauntedItemWeight
    start_inventory_pool: StartInventoryPool
