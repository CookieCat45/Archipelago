from .Types import LocData, LogicFlags
from typing import Dict, TYPE_CHECKING
from .Options import SpecialStageUnlockItemCount

if TYPE_CHECKING:
    from . import Sonic3AIRWorld

giant_rings = {
    "Angel Island Zone: Act 1 - Giant Ring (First Area, Behind Rock Wall)":
        LocData(466093248, "Angel Island Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Angel Island Zone: Act 1 - Giant Ring (Burning Area, Above Red Spring)":
        LocData(37749712, "Angel Island Zone: Act 1", flags=LogicFlags.WALL_SMASH),

    "Angel Island Zone: Act 2 - Giant Ring (Sonic/Tails Route, Near Start, Behind Rock Wall)":
        LocData(431490128, "Angel Island Zone: Act 2", flags=LogicFlags.WALL_SMASH,
                char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Giant Ring (Sonic/Tails Route, Upper Path, Right of Waterfall Pond)":
        LocData(918029776, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),

    "Hydrocity Zone: Act 1 - Giant Ring (Left of Checkpoint, Below Crumbling Floor)":
        LocData(339740096, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Giant Ring (Before Boss, Left of Checkpoint)":
        LocData(826279096, "Hydrocity Zone: Act 1"),

    "Hydrocity Zone: Act 2 - Giant Ring (Left of Snake Blocks, Below Moving Cylinders)":
        LocData(650118720, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Giant Ring (Before Boss, Top Right of Twin Moving Cylinders)":
        LocData(935331008, "Hydrocity Zone: Act 2"),

    "Marble Garden Zone: Act 1 - Giant Ring (Top Path, Right of Fake Spikes)":
        LocData(247467196, "Marble Garden Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Marble Garden Zone: Act 1 - Giant Ring (Top Path, Left Pointing Sign on Ledge)":
        LocData(113248572, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Giant Ring (Top Path, Behind Extra Life)":
        LocData(222300092, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Giant Ring (Top Path, Behind Breakable Wall)":
        LocData(264243772, "Marble Garden Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Marble Garden Zone: Act 1 - Giant Ring (Left of Right Arrow Sign on Ledge)":
        LocData(415238460, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Giant Ring (Left of Tar Pit)":
        LocData(356516412, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Giant Ring (Left of Spinning Platform Above Steep Slope)":
        LocData(624951868, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Giant Ring (Above Red Spring Slope)":
        LocData(448791740, "Marble Garden Zone: Act 1"),

    "Marble Garden Zone: Act 2 - Giant Ring (Top Area)":
        LocData(138413248, "Marble Garden Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Marble Garden Zone: Act 2 - Giant Ring (Bottom Area, Past Spike Crusher)":
        LocData(356518208, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Giant Ring (Left of Crumbling Floor)":
        LocData(641730240, "Marble Garden Zone: Act 2"),

    "Carnival Night Zone: Act 1 - Giant Ring (Knuckles Route, Before Boss)":
        LocData(784337612, "Carnival Night Zone: Act 1", char_whitelist=["Knuckles"]),
    "Carnival Night Zone: Act 1 - Giant Ring (Sonic/Tails Route, Below Pole Slope)":
        LocData(230688840, "Carnival Night Zone: Act 1", char_whitelist=["Sonic", "Tails"]),
    "Carnival Night Zone: Act 1 - Giant Ring (Sonic/Tails Route, Top Left of Map)":
        LocData(213909836, "Carnival Night Zone: Act 1", char_whitelist=["Sonic", "Tails"]),
    "Carnival Night Zone: Act 1 - Giant Ring (Sonic/Tails Route, Bottom Right of Checkpoint)":
        LocData(457180108, "Carnival Night Zone: Act 1", char_whitelist=["Sonic", "Tails"]),
    "Carnival Night Zone: Act 1 - Giant Ring (Sonic/Tails Route, Right of Double Pillars)":
        LocData(599786056, "Carnival Night Zone: Act 1", char_whitelist=["Sonic", "Tails"]),
    "Carnival Night Zone: Act 1 - Giant Ring (Sonic/Tails Route, Right of Triple Pillars)":
        LocData(767559244, "Carnival Night Zone: Act 1", char_whitelist=["Sonic", "Tails"]),

    "Carnival Night Zone: Act 2 - Giant Ring (Near Beginning, Right of Vertical Moving Barrel)":
        LocData(255854668, "Carnival Night Zone: Act 2"),
    "Carnival Night Zone: Act 2 - Giant Ring (Left of Double Monitor Platform)":
        LocData(373294412, "Carnival Night Zone: Act 2"),
    "Carnival Night Zone: Act 2 - Giant Ring (Left of Crusher Barrel Above Tube)":
        LocData(331350604, "Carnival Night Zone: Act 2"),
    "Carnival Night Zone: Act 2 - Giant Ring (Top Right of Intersecting Pole Slopes)":
        LocData(817889996, "Carnival Night Zone: Act 2"),
    "Carnival Night Zone: Act 2 - Giant Ring (Knuckles Route, Near End)":
        LocData(1170213324, "Carnival Night Zone: Act 2", char_whitelist=["Knuckles"]),

    "IceCap Zone: Act 1 - Giant Ring (Right of Breakable Platform Switch)":
        LocData(1119356488, "IceCap Zone: Act 1"),
    "IceCap Zone: Act 1 - Giant Ring (Right of Endless Slide)":
        LocData(1194852808, "IceCap Zone: Act 1"),

    "IceCap Zone: Act 2 - Giant Ring (Knuckles Route, Underwater)":
        LocData(339741512, "IceCap Zone: Act 2", char_whitelist=["Knuckles"]),
    "IceCap Zone: Act 2 - Giant Ring (Underwater, Below Checkpoint)":
        LocData(834669384, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Giant Ring (Before Boss, Right of Trampoline Rings)":
        LocData(1094714440, "IceCap Zone: Act 2"),

    "Launch Base Zone: Act 1 - Giant Ring (Near Beginning, Below Spinning Cylinder)":
        LocData(46139200, "Launch Base Zone: Act 1"),
    "Launch Base Zone: Act 1 - Giant Ring (Top Left Area)":
        LocData(146800960, "Launch Base Zone: Act 1"),
    "Launch Base Zone: Act 1 - Giant Ring (Below Conveyor Platform Building)":
        LocData(599787585, "Launch Base Zone: Act 1"),

    "Launch Base Zone: Act 2 - Giant Ring (Knuckles Route, Behind Booster)":
        LocData(490736320, "Launch Base Zone: Act 2", char_whitelist=["Knuckles"]),
    "Launch Base Zone: Act 2 - Giant Ring (Sonic/Tails Route, Near Beginning, Underwater)":
        LocData(113247936, "Launch Base Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Launch Base Zone: Act 2 - Giant Ring (Sonic/Tails Route, Left of Spinning Platform Elevator)":
        LocData(163578304, "Launch Base Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Launch Base Zone: Act 2 - Giant Ring (Sonic/Tails Route, Above Booster)":
        LocData(817890496, "Launch Base Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Launch Base Zone: Act 2 - Giant Ring (Sonic/Tails Route, Between Double Spinning Cylinders)":
        LocData(809501248, "Launch Base Zone: Act 2", char_whitelist=["Sonic", "Tails"]),

    "Mushroom Hill Zone: Act 1 - Giant Ring (Knuckles Cave Cutscene)":
        LocData(29361792, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Giant Ring (Knuckles Route, Beginning)":
        LocData(79694336, "Mushroom Hill Zone: Act 1", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 1 - Giant Ring (Ledge Right of Swing Rope)":
        LocData(574620736, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Giant Ring (Right of Pulley and Yellow Spring)":
        LocData(759170752, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Giant Ring (Right of Red Spring, Before Boss)":
        LocData(952108864, "Mushroom Hill Zone: Act 1"),

    "Mushroom Hill Zone: Act 2 - Giant Ring (Above Pulley)":
        LocData(272630720, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Giant Ring (Right of Mushroom Weight Trampoline)":
        LocData(482346560, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Giant Ring (Between Brown and Gray Areas)":
        LocData(692060864, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Giant Ring (Behind Rooster, Before Boss)":
        LocData(968885824, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Giant Ring (Knuckles Route, Behind Breakable Blocks)":
        LocData(599787584, "Mushroom Hill Zone: Act 2", flags=LogicFlags.WALL_SMASH, char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 2 - Giant Ring (Knuckles Route, After Cave Exit)":
        LocData(767560128, "Mushroom Hill Zone: Act 2", flags=LogicFlags.WALL_SMASH, char_whitelist=["Knuckles"]),

    "Flying Battery Zone: Act 1 - Giant Ring (Below Pushable Spikes)":
        LocData(490735040, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Giant Ring (Left of 5 Capsules, Before Boss)":
        LocData(616564672, "Flying Battery Zone: Act 1"),

    "Flying Battery Zone: Act 2 - Giant Ring (Left of Rising Pillar Elevator)":
        LocData(406849344, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Giant Ring (Top Left of Spinning Cylinder)":
        LocData(633341760, "Flying Battery Zone: Act 2"),

    "Sandopolis Zone: Act 1 - Giant Ring (Right of First Sand Slide)":
        LocData(180357040, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 1 - Giant Ring (Below Sandfall, After Checkpoint)":
        LocData(423626160, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 1 - Giant Ring (Below Sand Slide, Above Sand Pit)":
        LocData(473958576, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 1 - Giant Ring (Upper Area)":
        LocData(624951600, "Sandopolis Zone: Act 1", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Sandopolis Zone: Act 1 - Giant Ring (Behind Moving Spike Pillar)":
        LocData(683672880, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 1 - Giant Ring (Near Protruding Spikes)":
        LocData(931137504, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 1 - Giant Ring (Near End, Inside Pillar)":
        LocData(1042285568, "Sandopolis Zone: Act 1", char_whitelist=["Knuckles"]),

    "Sandopolis Zone: Act 2 - Giant Ring (Knuckles Alternate Route #1)":
        LocData(113247920, "Sandopolis Zone: Act 2", char_whitelist=["Knuckles"]),
    "Sandopolis Zone: Act 2 - Giant Ring (Right of Endless Sand Slide)":
        LocData(356517296, "Sandopolis Zone: Act 2"),
    "Sandopolis Zone: Act 2 - Giant Ring (Knuckles Alternate Route #2)":
        LocData(960497152, "Sandopolis Zone: Act 2", char_whitelist=["Knuckles"]),
    "Sandopolis Zone: Act 2 - Giant Ring (Sonic/Tails Route, Behind Timed Gate)":
        LocData(1346372416, "Sandopolis Zone: Act 2", char_whitelist=["Sonic", "Tails"]),

    "Lava Reef Zone: Act 1 - Giant Ring (Sonic/Tails Route, After Drill Robot, Left of Elevator)":
        LocData(289408700, "Lava Reef Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles"]),
    "Lava Reef Zone: Act 1 - Giant Ring (Sonic/Tails Route, Right of Falling Spikes Platform)":
        LocData(381683136, "Lava Reef Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles"]),
    "Lava Reef Zone: Act 1 - Giant Ring (Above Checkpoint with Rings)":
        LocData(440402492, "Lava Reef Zone: Act 1", char_whitelist=["Tails", "Sonic & Tails"]),

    "Lava Reef Zone: Act 2 - Giant Ring (Knuckles Route, Left of Spike Platform Conveyor)":
        LocData(339741504, "Lava Reef Zone: Act 2", char_whitelist=["Knuckles"]),
    "Lava Reef Zone: Act 2 - Giant Ring (Sonic/Tails Route, Left of Moving Block, Above Red Spring)":
        LocData(364906176, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Lava Reef Zone: Act 2 - Giant Ring (Sonic/Tails Route, Top Left of Spike Platform Conveyor)":
        LocData(465569856, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Lava Reef Zone: Act 2 - Giant Ring (Sonic/Tails Route, Right of Twin Moving Blocks, Above Yellow Spring)":
        LocData(557842880, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
    "Lava Reef Zone: Act 2 - Giant Ring (Sonic/Tails Route, Right of Spike Pit)":
        LocData(641730112, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"]),
}

monitors = {
    "Angel Island Zone: Act 1 - Monitor (Knuckles Spawn Area - Far Left)": LocData(378535944, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Knuckles Spawn Area - Loop Top #1)": LocData(442499075, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Knuckles Spawn Area - Loop Top #2)": LocData(440664067, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Knuckles Spawn Area - Top of Tree)": LocData(541327365, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Secret Area Near Beginning #1)": LocData(397410307, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Secret Area Near Beginning #2)": LocData(395313156, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Right of 3 Rock Piles)": LocData(573308936, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Below Waterfall)": LocData(601096199, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Below Pushable Rock #1)": LocData(681836547, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Below Pushable Rock #2)": LocData(683671560, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Below Pushable Rock #3)": LocData(685506563, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Left of Big Tree, Top of Loop)": LocData(725090307, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Big Tree Branch)": LocData(745537537, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Burning Area - Above Waterfall #1)": LocData(84934659, "Angel Island Zone: Act 1",
                                                                                                       char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Monitor (Burning Area - Above Waterfall #2)": LocData(135331848, "Angel Island Zone: Act 1",
                                                                                                      char_whitelist=["Tails","Sonic & Tails","Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Monitor (Burning Area - Top of Loop with Platform)": LocData(213385222, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 1 - Monitor (Burning Area - Sonic/Tails Route, Before Boss)": LocData(231735301, "Angel Island Zone: Act 1",
                                                                                                   char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Monitor (Burning Area - Right of Loop)": LocData(231735299, "Angel Island Zone: Act 1"),

    "Angel Island Zone: Act 2 - Monitor (Knuckles Route, Near Start)": LocData(328204293, "Angel Island Zone: Act 2", char_whitelist=["Knuckles"]),
    "Angel Island Zone: Act 2 - Monitor (Knuckles Route, Below Moving Platforms)": LocData(433061891, "Angel Island Zone: Act 2", char_whitelist=["Knuckles"]),
    "Angel Island Zone: Act 2 - Monitor (Knuckles Route, Left of Spiked Plant Bot)": LocData(504365062, "Angel Island Zone: Act 2", char_whitelist=["Knuckles"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Between Rocks)": LocData(470286343, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Hidden in Water)": LocData(500170753, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Secret Above Waterfall)": LocData(431490129, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Behind Rock Wall)": LocData(574619654, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, On Ledge Behind Plant Bot)": LocData(651427845, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Below Flipping Platforms)": LocData(735182854, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Below Flipping Platforms Underwater #1)": LocData(768671747, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Below Flipping Platforms Underwater #2)": LocData(801112071, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Area Above Loops)": LocData(795738113, "Angel Island Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Underwater Between Spikes)": LocData(839909377, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Right of Giant Waterfall #1)": LocData(932446211, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Right of Giant Waterfall #2)": LocData(934281217, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Left of Giant Waterfall #1)": LocData(836501507, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Left of Giant Waterfall #2)": LocData(834666503, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Left of Giant Waterfall #3)": LocData(832831491, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 2 - Monitor (Sonic/Tails Route, Top of Tree)": LocData(918880261, "Angel Island Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),

    "Hydrocity Zone: Act 1 - Monitor (Beginning Area)": LocData(57681683, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Beginning Area Left Side)": LocData(19408659, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (After Flood Wall #1)": LocData(179250963, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (After Flood Wall #2)": LocData(177153816, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (After Flood Wall #3)": LocData(277882643, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (After Flood Wall #4)": LocData(303179539, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Behind Wall Underwater #1)": LocData(350234391, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top of Loop #1)": LocData(312485655, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top of Loop #2)": LocData(314582803, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top Area, Below Slope)": LocData(330311441, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top Area, Dead End #1)": LocData(271591187, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top Area, Dead End #2)": LocData(269494038, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top of Loop, Next to Slope)": LocData(497231638, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top of Loop, Waterfall #1)": LocData(720381715, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Top of Loop, Waterfall #2)": LocData(722478865, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Behind Wall Underwater #2)": LocData(736110353, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Below 2nd Giant Ring)": LocData(837822227, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Underwater, Below 2nd Giant Ring #1)": LocData(825173783, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Underwater, Below 2nd Giant Ring #2)": LocData(823142163, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Behind Wall Underwater #3)": LocData(895493907, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Behind Wall, Before Boss)": LocData(765208339, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 1 - Monitor (Above Loop, Before Boss)": LocData(838870808, "Hydrocity Zone: Act 1", char_whitelist=["Sonic & Tails", "Tails", "Knuckles"]),

    "Hydrocity Zone: Act 2 - Monitor (Moving Wall Trap)": LocData(166668049, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Near Snake Blocks #1)": LocData(437266195, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Behind Wall #1)": LocData(471869201, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Top of Spikes #1)": LocData(303048472, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Next to Spikes)": LocData(497035025, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Behind Wall Underwater)": LocData(559949587, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Behind Wall #2)": LocData(505423640, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Above Loop w/Slide)": LocData(543172375, "Hydrocity Zone: Act 2", char_whitelist=["Sonic & Tails", "Tails", "Knuckles"]),
    "Hydrocity Zone: Act 2 - Monitor (Next to Fans)": LocData(697313048, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Above Fans)": LocData(688924435, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Behind Wall #3)": LocData(853550872, "Hydrocity Zone: Act 2", char_whitelist=["Sonic & Tails", "Tails", "Knuckles & Tails"]),
    "Hydrocity Zone: Act 2 - Monitor (Top of Spikes #2)": LocData(747644690, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Above Loop, Below Slide)": LocData(813704979, "Hydrocity Zone: Act 2", char_whitelist=["Sonic & Tails", "Tails", "Knuckles & Tails"]),
    "Hydrocity Zone: Act 2 - Monitor (Above Underwater Snake Blocks #1)": LocData(875570963, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Above Underwater Snake Blocks #2)": LocData(873473809, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Below Underwater Snake Blocks)": LocData(913319703, "Hydrocity Zone: Act 2"),
    "Hydrocity Zone: Act 2 - Monitor (Tall Ledge #1)": LocData(288368407, "Hydrocity Zone: Act 2", char_whitelist=["Tails", "Knuckles"]),
    "Hydrocity Zone: Act 2 - Monitor (Tall Ledge #2)": LocData(286271251, "Hydrocity Zone: Act 2", char_whitelist=["Tails", "Knuckles"]),
    "Hydrocity Zone: Act 2 - Monitor (Tall Ledge #3)": LocData(284174099, "Hydrocity Zone: Act 2", char_whitelist=["Tails", "Knuckles"]),
    "Hydrocity Zone: Act 2 - Monitor (Tall Ledge #4)": LocData(282076947, "Hydrocity Zone: Act 2", char_whitelist=["Tails", "Knuckles"]),

    "Marble Garden Zone: Act 1 - Monitor (First Area, After Slope)": LocData(120606243, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (First Area, Behind Wall)": LocData(138432038, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Forward Path, Front of Giant Ring #1)": LocData(229658152, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Forward Path, Above Spinning Platforms)": LocData(157568549, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Forward Path, Next to Crumble Floor)": LocData(186076707, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Forward Path, Front of Giant Ring #2)": LocData(191909409, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Forward Path, Front of Giant Ring #3)": LocData(282086948, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Vertical Moving Platform #1)": LocData(326389283, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Vertical Moving Platform #2)": LocData(328355363, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Vertical Moving Platform #3)": LocData(330321443, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Arrow Trap #1)": LocData(256658982, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Spinning Platforms #1)": LocData(380653095, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (After Moving Wall)": LocData(542264869, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Between Breakable Walls #1)": LocData(660622883, "Marble Garden Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Marble Garden Zone: Act 1 - Monitor (Between Breakable Walls #2)": LocData(662720035, "Marble Garden Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Marble Garden Zone: Act 1 - Monitor (Between Breakable Walls #3)": LocData(664817187, "Marble Garden Zone: Act 1", flags=LogicFlags.WALL_SMASH),
    "Marble Garden Zone: Act 1 - Monitor (Above Moving Platforms)": LocData(712003105, "Marble Garden Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Marble Garden Zone: Act 1 - Monitor (Lone Platform #1)": LocData(512249379, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Lone Platform #2)": LocData(510152227, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Spin Top Elevator)": LocData(481381926, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Spinning Platforms #2)": LocData(506678821, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Behind Spike Crusher)": LocData(469782054, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Moving Floor #1)": LocData(721440294, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Moving Floor #2)": LocData(369118758, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Below Arrow Trap #2)": LocData(411061793, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Lone Ledge #1)": LocData(561008163, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Lone Ledge #2)": LocData(558911011, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Lone Platform #3)": LocData(611339813, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 1 - Monitor (Secret Cave #1)": LocData(269766179, "Marble Garden Zone: Act 1", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Marble Garden Zone: Act 1 - Monitor (Secret Cave #2)": LocData(271666726, "Marble Garden Zone: Act 1", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),

    "Marble Garden Zone: Act 2 - Monitor (Top Path, Next to Spike Ball)": LocData(17845795, "Marble Garden Zone: Act 2", char_whitelist=["Tails","Sonic & Tails","Knuckles & Tails"]),
    "Marble Garden Zone: Act 2 - Monitor (Top Area Ledge #1)": LocData(183520803, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Top Area Ledge #2)": LocData(181423654, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave A #1)": LocData(332942881, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave A #2)": LocData(335564323, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Bottom Path, Next to Spike Ball)": LocData(392187430, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave B #1)": LocData(594562595, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave B #2)": LocData(596659747, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave B #3)": LocData(598756901, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Between Spike Balls)": LocData(547376680, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Below Arrow Trap)": LocData(500190757, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave C #1)": LocData(706760227, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave C #2)": LocData(704663079, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Secret Cave C #3)": LocData(702565923, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Near Spike Pillar)": LocData(609242664, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Beneath Loop)": LocData(675827223, "Marble Garden Zone: Act 2"),
    "Marble Garden Zone: Act 2 - Monitor (Knuckles Area)": LocData(768626212, "Marble Garden Zone: Act 2", char_whitelist=["Knuckles"]),
    "Marble Garden Zone: Act 2 - Monitor (Sonic/Tails Area, Near Moving Slope)": LocData(810569251, "Marble Garden Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Marble Garden Zone: Act 2 - Monitor (Sonic/Tails Area, Secret Cave)": LocData(918572582, "Marble Garden Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Marble Garden Zone: Act 2 - Monitor (Sonic/Tails Area, Near Spike Bot)": LocData(938495525, "Marble Garden Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),

    "IceCap Zone: Act 1 - Monitor (Above First Red Spring)": LocData(1218036566, "IceCap Zone: Act 1"),
    "IceCap Zone: Act 1 - Monitor (Bottom of Slide, Near Spikes)": LocData(1408287571, "IceCap Zone: Act 1"),
    "IceCap Zone: Act 1 - Monitor (Knuckles Route, Near Spike Balls)": LocData(1330168662, "IceCap Zone: Act 1", char_whitelist=["Knuckles"]),
    "IceCap Zone: Act 1 - Monitor (Sonic/Tails Route, Before Boss)": LocData(1744159576, "IceCap Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),

    "IceCap Zone: Act 2 - Monitor (Sonic/Tails Route, Near Start)": LocData(201900886, "IceCap Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "IceCap Zone: Act 2 - Monitor (Sonic/Tails Route, Hidden in Wall)": LocData(483443544, "IceCap Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "IceCap Zone: Act 2 - Monitor (Sonic/Tails Route, Next to Frozen Switch)": LocData(539018065, "IceCap Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "IceCap Zone: Act 2 - Monitor (Underground, Frozen Near Trampoline #1)": LocData(885769042, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Monitor (Underground, Frozen Near Trampoline #2)": LocData(882623314, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Monitor (Frozen Above Trampoline Pit #1)": LocData(870368083, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Monitor (Frozen Above Trampoline Pit #2)": LocData(867222358, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Monitor (Frozen Above Trampoline Pit #3)": LocData(927515475, "IceCap Zone: Act 2"),
    "IceCap Zone: Act 2 - Monitor (Near End, Left of Top Bridge)": LocData(888456017, "IceCap Zone: Act 2"),

    "Mushroom Hill Zone: Act 1 - Monitor (After Knuckles Cave #1)": LocData(103879027, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (After Knuckles Cave #2)": LocData(105976179, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Lone Platform)": LocData(136384888, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Knuckles Start Area #1)": LocData(161026421, "Mushroom Hill Zone: Act 1", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 1 - Monitor (Knuckles Start Area #2)": LocData(256971128, "Mushroom Hill Zone: Act 1", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 1 - Monitor (Knuckles Start Area #3)": LocData(254873971, "Mushroom Hill Zone: Act 1", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 1 - Monitor (Lone Platform w/Spring)": LocData(136384888, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Near Mole Bot)": LocData(271651188, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Between Tree Trunks)": LocData(329322867, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Above Hidden Spring #1)": LocData(326177139, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Above Hidden Spring #2)": LocData(324079986, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Secret Cave, Near Mushroom Kite)": LocData(526455153, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Below Mushroom Trampoline #1)": LocData(705761651, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Below Mushroom Trampoline #2)": LocData(707858808, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Above Checkpoint #1)": LocData(758452595, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Above Checkpoint #2)": LocData(760549747, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Near Swing Rope)": LocData(817959286, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Before Boss #1)": LocData(942739829, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Before Boss #2)": LocData(940642675, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 1 - Monitor (Secret Cave, Before Boss)": LocData(952177009, "Mushroom Hill Zone: Act 1"),

    "Mushroom Hill Zone: Act 2 - Monitor (Knuckles Start Area, Cave)": LocData(157356408, "Mushroom Hill Zone: Act 2", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 2 - Monitor (Knuckles Start Area, Near Rooster)": LocData(196153715, "Mushroom Hill Zone: Act 2", char_whitelist=["Knuckles"]),
    "Mushroom Hill Zone: Act 2 - Monitor (Lone Platform w/Spring #1)": LocData(317264248, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Monitor (Lone Platform w/Spring #2)": LocData(315167091, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Monitor (Near Rooster w/Yellow Spring)": LocData(107024759, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Monitor (Behind Sonic Spawn Point)": LocData(60363128, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Monitor (Sky Platform #1)": LocData(1, "Mushroom Hill Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Mushroom Hill Zone: Act 2 - Monitor (Sky Platform #2)": LocData(116461939, "Mushroom Hill Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles & Tails"]),
    "Mushroom Hill Zone: Act 2 - Monitor (Cave #1)": LocData(463540595, "Mushroom Hill Zone: Act 2"),
    "Mushroom Hill Zone: Act 2 - Monitor (Cave #2)": LocData(509677942, "Mushroom Hill Zone: Act 2"),

    "Flying Battery Zone: Act 1 - Monitor (Near Start, Top of Ledge #1)": LocData(121150534, "Flying Battery Zone: Act 1", char_whitelist=["Tails", "Knuckles", "Sonic & Tails"]),
    "Flying Battery Zone: Act 1 - Monitor (Near Start, Top of Ledge #2)": LocData(123247688, "Flying Battery Zone: Act 1", char_whitelist=["Tails", "Knuckles", "Sonic & Tails"]),
    "Flying Battery Zone: Act 1 - Monitor (Below Flamethrower #1)": LocData(70818885, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Below Flamethrower #2)": LocData(68721731, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Hidden in Ceiling)": LocData(91266113, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Ledge Near Propellers #1)": LocData(298622019, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Ledge Near Propellers #2)": LocData(300719169, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Behind Pillar)": LocData(524328006, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Magnet Pit #1)": LocData(407411779, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Magnet Pit #2)": LocData(409508936, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 1 - Monitor (Near Pushable Spikes)": LocData(518560833, "Flying Battery Zone: Act 1"),

    "Flying Battery Zone: Act 2 - Monitor (Below Spikes)": LocData(135306310, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Next to Spring Trapdoor #1)": LocData(265067585, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Next to Spring Trapdoor #2)": LocData(267164741, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Near Double Flamethrower #1)": LocData(548969544, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Near Double Flamethrower #2)": LocData(546872387, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Next to Switch)": LocData(404003910, "Flying Battery Zone: Act 2"),
    "Flying Battery Zone: Act 2 - Monitor (Before Boss)": LocData(863018051, "Flying Battery Zone: Act 2"),

    "Lava Reef Zone: Act 2 - Monitor (Near Start, Above Spring)": LocData(193027989, "Lava Reef Zone: Act 2"),
    "Lava Reef Zone: Act 2 - Monitor (Robotnik #1)": LocData(273768338, "Lava Reef Zone: Act 2"),
    "Lava Reef Zone: Act 2 - Monitor (Robotnik #2)": LocData(275865490, "Lava Reef Zone: Act 2"),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Secret Cave #1)": LocData(232611731, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Secret Cave #2)": LocData(228941715, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Above Red Springs + Spikes)": LocData(293691288, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Before Rock Crab Trio)": LocData(309419927, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Below Flamethrower)": LocData(416374677, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Secret Cave #3)": LocData(492658579, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Secret Cave #4)": LocData(488988565, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Spike Pit #1)": LocData(594632598, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Sonic/Tails Route, Spike Pit #2)": LocData(592535443, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Below Exit #1)": LocData(980508561, "Lava Reef Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Below Exit #2)": LocData(982605715, "Lava Reef Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Below Exit #3)": LocData(984702867, "Lava Reef Zone: Act 2", char_whitelist=["Tails", "Sonic & Tails", "Knuckles"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Knuckles Route, Above Yellow Spring)": LocData(243359637, "Lava Reef Zone: Act 2", char_whitelist=["Knuckles"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Knuckles Route, Next to Bouncy Spike Ball)": LocData(424763285, "Lava Reef Zone: Act 2", char_whitelist=["Knuckles"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Boss Area, Right Side)": LocData(216750950, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"], flags=LogicFlags.WALL_SMASH),
    "Lava Reef Zone: Act 2 - Monitor (Boss Area, Center)": LocData(183196517, "Lava Reef Zone: Act 2", char_whitelist=["Sonic", "Tails"], flags=LogicFlags.WALL_SMASH),

    "Hidden Palace Zone - Monitor (Right of Teleporter)": LocData(204692323, "Hidden Palace Zone", char_whitelist=["Sonic", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #1)": LocData(57891684, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #2)": LocData(55794536, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #3)": LocData(53697383, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #4)": LocData(51600230, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #5)": LocData(49503077, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #6)": LocData(47405923, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #7)": LocData(158554979, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #8)": LocData(160652131, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),
    "Hidden Palace Zone - Monitor (Tails Secret Area #9)": LocData(162749281, "Hidden Palace Zone", char_whitelist=["Sonic & Tails", "Tails"]),

    "Sky Sanctuary Zone - Monitor (Near Beginning)": LocData(246515366, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Inside Tower w/Spring)": LocData(180455080, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Hidden in Tall Tower #1)": LocData(323061411, "Sky Sanctuary Zone", char_whitelist=["Sonic & Tails", "Tails", "Knuckles"]),
    "Sky Sanctuary Zone - Monitor (Hidden in Tall Tower #2)": LocData(325158561, "Sky Sanctuary Zone", char_whitelist=["Sonic & Tails", "Tails", "Knuckles"]),
    "Sky Sanctuary Zone - Monitor (After 1st Boss, Below Falling Bridge)": LocData(50431655, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Below Ground #1)": LocData(145852067, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Below Ground #2)": LocData(143754915, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Left of Teleporter #1)": LocData(257001123, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Left of Teleporter #2)": LocData(254903976, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Near Moving Ground)": LocData(251758243, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Near Spinning Platform)": LocData(224757413, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (After 2nd Boss, Below Checkpoint)": LocData(345081505, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Near Moving Bar #1)": LocData(191989411, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Near Moving Bar #2)": LocData(189892259, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Behind Non-Solid Wall)": LocData(169969313, "Sky Sanctuary Zone"),
    "Sky Sanctuary Zone - Monitor (Before 3rd Boss, Below Crumbling Bridge)": LocData(282166947, "Sky Sanctuary Zone"),
}

sign_monitors = {
    "Angel Island Zone: Act 1 - Signpost Monitor (Sonic/Tails Route #1)": LocData(300417031, "Angel Island Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Signpost Monitor (Sonic/Tails Route #2)": LocData(288358408, "Angel Island Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Signpost Monitor (Sonic/Tails Route #3)": LocData(293339141, "Angel Island Zone: Act 1", char_whitelist=["Sonic", "Tails", "Knuckles & Tails"]),
    "Angel Island Zone: Act 1 - Signpost Monitor (Knuckles Route #1)": LocData(296747009, "Angel Island Zone: Act 1", char_whitelist=["Knuckles"]),
    "Angel Island Zone: Act 1 - Signpost Monitor (Knuckles Route #2)": LocData(289406984, "Angel Island Zone: Act 1", char_whitelist=["Knuckles"]),
    "Angel Island Zone: Act 1 - Signpost Monitor (Knuckles Route #3)": LocData(292552711, "Angel Island Zone: Act 1", char_whitelist=["Knuckles"]),
}

act_completions = {
    "Angel Island Zone: Act 1 - Complete": LocData(1000, "Angel Island Zone: Act 1"),
    "Angel Island Zone: Act 2 - Complete": LocData(1500, "Angel Island Zone: Act 2"),
    "Hydrocity Zone: Act 1 - Complete": LocData(2000, "Hydrocity Zone: Act 1"),
    "Hydrocity Zone: Act 2 - Complete": LocData(2500, "Hydrocity Zone: Act 2"),
    "Marble Garden Zone: Act 1 - Complete": LocData(3000, "Marble Garden Zone: Act 1"),
    "Marble Garden Zone: Act 2 - Complete": LocData(3500, "Marble Garden Zone: Act 2"),
    "Carnival Night Zone: Act 1 - Complete": LocData(4000, "Carnival Night Zone: Act 1"),
    "Carnival Night Zone: Act 2 - Complete": LocData(4500, "Carnival Night Zone: Act 2"),
    "IceCap Zone: Act 1 - Complete": LocData(6000, "IceCap Zone: Act 1"),
    "IceCap Zone: Act 2 - Complete": LocData(6500, "IceCap Zone: Act 2"),
    "Launch Base Zone: Act 1 - Complete": LocData(7000, "Launch Base Zone: Act 1"),
    "Launch Base Zone: Act 2 - Complete": LocData(7500, "Launch Base Zone: Act 2"),
    "Mushroom Hill Zone: Act 1 - Complete": LocData(8000, "Mushroom Hill Zone: Act 1"),
    "Mushroom Hill Zone: Act 2 - Complete": LocData(8500, "Mushroom Hill Zone: Act 2"),
    "Flying Battery Zone: Act 1 - Complete": LocData(5000, "Flying Battery Zone: Act 1"),
    "Flying Battery Zone: Act 2 - Complete": LocData(5500, "Flying Battery Zone: Act 2"),
    "Sandopolis Zone: Act 1 - Complete": LocData(9000, "Sandopolis Zone: Act 1"),
    "Sandopolis Zone: Act 2 - Complete": LocData(9500, "Sandopolis Zone: Act 2"),
    "Lava Reef Zone: Act 1 - Complete": LocData(10000, "Lava Reef Zone: Act 1"),
    "Lava Reef Zone: Act 2 - Complete": LocData(10500, "Lava Reef Zone: Act 2"),
    "Hidden Palace Zone: Complete": LocData(22500, "Hidden Palace Zone"),
    "Sky Sanctuary Zone: Complete": LocData(11000, "Sky Sanctuary Zone"),
    "Death Egg Zone: Act 1 - Complete": LocData(12000, "Death Egg Zone: Act 1"),
    "Death Egg Zone: Act 2 - Complete": LocData(12500, "Death Egg Zone: Act 2"),
    "Doomsday Zone: Complete": LocData(13000, "Doomsday Zone"),
}

location_table = {
    **giant_rings,
    **act_completions,
    #**monitors,
    #**sign_monitors
}

compass_locs = [
    *giant_rings,
    *monitors,
]

def get_total_locations(world: "Sonic3AIRWorld") -> int:
    count = 0
    for reg in world.multiworld.regions:
        if reg.player == world.player:
            for loc in reg.locations:
                if loc.address is not None and not loc.locked:
                    count += 1

    return count


def get_location_names() -> Dict[str, int]:
    names = {name: data.id for name, data in location_table.items()}
    loc_id = 1
    for i in range(SpecialStageUnlockItemCount.range_end):
        for a in range(10):
            blue_name = f"Special Stage {i+1}: {(a+1)*10}% Blue Spheres"
            ring_name = f"Special Stage {i+1}: {(a+1)*10}% Rings"
            names[blue_name] = loc_id
            names[ring_name] = loc_id+1
            loc_id += 2

    return names
