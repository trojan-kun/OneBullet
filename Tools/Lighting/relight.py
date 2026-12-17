"""Optional editor recipe for a fresh LVL_One copy named LVL_LightTest.

LVL_Lit already contains these actors. This recipe is for rebuilding on
a newer blockout. Run from the editor, inspect in PIE, then save manually.
Coordinates in UE centimetres. Colour triples are sRGB bytes as in FColor.
"""
import math

# The saved menu uses #528291 for its key and #89ff9a for the sweep.
ICE = (82, 130, 145)
GREEN = (137, 255, 154)
WHITE = (192, 220, 232)
FILL = (148, 173, 196)
MINT = (159, 229, 194)
SUN, SKY = 0.65, 0.18
FOG, OPACITY = 0.004, 0.09
DRAW_DISTANCE, FADE_RANGE = 4400.0, 700.0

# Group, label, position, aim, colour, peak cd, attenuation, inner, outer, shadows
SPOTS = []


def spot(label, origin, target, colour, cd, radius, inner, outer, shadows=True):
    SPOTS.append((section, label, origin, target, colour, cd, radius, inner, outer, shadows))


section = "01 Entry"
spot("Wake", (-840, -890, 605), (-510, -1175, 100), ICE, 152, 980, 15, 49)
spot("First threshold", (-530, -1070, 560), (-179, -593, 151), GREEN, 234, 965, 4, 13)
spot("Entry rake", (-438, -1165, 618), (-131, -898, 293), FILL, 87, 785, 5, 22, False)

section = "02 Rotunda"
# Draw the eye around the east side of the core. The other door leads back here.
spot("Beyond door", (135, -458, 675), (534, -238, 100), WHITE, 98, 965, 9, 31)
spot("Core cut", (1010, -145, 1230), (714, 354, 262), ICE, 748, 1520, 8, 23)
spot("Inner arc", (1304, 1045, 868), (1070, 61, 100), MINT, 206, 1660, 5, 15)
spot("Patrol rim", (1350, 1230, 1440), (969, 905, 110), WHITE, 495, 1760, 10, 27)
spot("West rim", (-341, 865, 985), (-78, 407, 100), ICE, 282, 1410, 14, 40)
spot("Clear to exit", (745, 1040, 749), (448, 1677, 163), GREEN, 390, 1220, 4, 13)

section = "03 Dogleg"
spot("Turn right", (315, 2240, 544), (774, 2840, 101), MINT, 120, 1030, 6, 20)
spot("Turn left", (855, 2720, 472), (978, 3295, 100), ICE, 111, 930, 9, 33)
spot("Underpass lintel", (1250, 3495, 462), (1887, 3330, 156), GREEN, 192, 990, 5, 15)

section = "04 Split hall"
spot("Lower diagonal", (2340, 2795, 550), (3190, 3380, 100), WHITE, 160, 1350, 9, 28)
spot("Lower wall rake", (4780, 3690, 474), (4996, 3040, 195), ICE, 225, 995, 7, 24)
spot("Far turn", (3900, 3280, 561), (4610, 4200, 116), MINT, 420, 1570, 5, 20)
spot("Stair foot", (4505, 4010, 530), (4080, 4250, 175), GREEN, 108, 865, 5, 15)
spot("Upper flight", (3510, 4275, 1340), (3180, 4240, 628), MINT, 164, 1090, 7, 17)
spot("Crossfire", (3850, 2755, 1870), (2875, 3610, 760), ICE, 1230, 2050, 11, 29)
spot("Break silhouettes", (2150, 3630, 1505), (3530, 3230, 715), WHITE, 469, 2020, 9, 25)
spot("After four", (2910, 3515, 1480), (2437, 4398, 772), GREEN, 555, 1590, 4, 12)
spot("Airlock", (2580, 4680, 1150), (2420, 5295, 763), WHITE, 116, 985, 7, 24)

section = "05 Ascent"
# The first two pads are under the balcony. Catch the near edge as well
# as the top. From the previous pad the top face is almost edge-on.
spot("Under balcony", (2990, 5860, 1430), (4210, 6000, 705), ICE, 645, 1850, 6, 21)
spot("Wall behind ascent", (2310, 6250, 2210), (3650, 6390, 978), ICE, 1680, 2250, 6, 23)
spot("Balcony edge", (3330, 5840, 1965), (4110, 5940, 1550), MINT, 116, 1150, 4, 13)
for number, (position, landing, peak, reach) in enumerate((
    ((3890, 5960, 1360), (4375, 6145, 778), 316, 1020),
    ((4500, 6130, 1410), (4490, 5688, 932), 188, 830),
    ((4290, 5680, 1445), (3985, 5570, 1079), 109, 655),
    ((3690, 5750, 1840), (3310, 5565, 1221), 229, 955),
    ((3100, 5675, 1790), (2790, 5985, 1320), 144, 849),
    ((2750, 5770, 2090), (2881, 6090, 1427), 206, 970),
    ((3060, 6130, 2050), (3448, 6200, 1452), 221, 945),
), 1):
    spot("Landing %02d" % number, position, landing, GREEN if number == 1 else MINT,
         peak, reach, 5, 14, False)
spot("Balcony lip", (4540, 6080, 2240), (4140, 6040, 1602), WHITE, 252, 1050, 6, 21)
spot("Bridge ambush", (4305, 4760, 2260), (4695, 5490, 1630), ICE, 305, 1380, 14, 33)
spot("Bridge switch", (4580, 5190, 2090), (4862, 4716, 1770), GREEN, 135, 875, 3, 11)

section = "06 Gallery"
spot("Slit one", (4730, 4020, 2110), (4385, 3500, 1601), WHITE, 136, 995, 8, 23)
spot("Slit two", (4370, 2650, 2110), (4700, 3200, 1605), ICE, 192, 1070, 8, 31)
# The switch for the end door is inside the boss room. Lead to the side shaft.
spot("Side opening", (4360, 2410, 2130), (4785, 1940, 1610), GREEN, 205, 1100, 4, 14)
spot("Shaft reveal", (5085, 1780, 2530), (5388, 1960, 1640), ICE, 492, 1340, 9, 30)
spot("Shaft edge", (4560, 1360, 2050), (4310, 2210, 1820), ICE, 185, 1260, 7, 25)

section = "07 Service stairs"
spot("Drop exit", (5010, 1770, 1170), (5382, 1950, 496), GREEN, 187, 1110, 5, 15)
spot("Low ceiling", (5590, 1790, 840), (5695, 2610, 401), WHITE, 137, 1210, 6, 20)
spot("Hairpin", (6290, 2800, 1510), (6120, 2290, 526), MINT, 348, 1520, 6, 19)
spot("Stair crest", (6005, 1670, 1700), (6170, 1320, 1002), WHITE, 235, 1120, 8, 27)
spot("Switch alcove", (6560, 1090, 1420), (6745, 1800, 1002), MINT, 144, 1070, 6, 23)
spot("Service switch", (6910, 1490, 1425), (6760, 1984, 1230), GREEN, 91, 780, 3, 12)
spot("Climb to gate", (6820, 295, 1845), (6150, 482, 1325), WHITE, 161, 1190, 6, 17)
spot("Boss threshold", (6195, 320, 1920), (5609, 450, 1690), GREEN, 151, 900, 5, 14)

section = "08 Boss"
spot("Boss rim", (3660, 1080, 2590), (4090, 584, 1630), ICE, 815, 1620, 10, 28)
spot("Boss silhouette", (4970, -165, 2710), (3940, 809, 1750), WHITE, 754, 2150, 6, 19)
spot("Flank rim", (5330, 1000, 2490), (5120, 50, 1670), ICE, 461, 1690, 9, 26)
spot("Shortcut switch", (4570, 715, 2080), (4315, 1179, 1770), MINT, 72, 845, 3, 11)
spot("Beyond boss", (4440, 80, 2415), (3608, 451, 1715), GREEN, 409, 1570, 3, 11)

section = "09 Return"
spot("First drop", (3340, 685, 2150), (3080, 486, 1302), WHITE, 178, 1180, 7, 22)
spot("Second drop", (3140, 180, 1610), (3150, -144, 905), MINT, 138, 1020, 6, 19)
spot("West landing", (3150, -241, 1440), (2695, -93, 509), ICE, 352, 1390, 8, 19)
spot("Back to ring", (2310, 67, 596), (1809, 312, 280), GREEN, 145, 850, 3, 12)

# Reuse the 17 existing point lights. Index by actor name, never by label.
# Short radii separate the floors. Keep shadows where a slab or a corner intervenes.
# name suffix: (location, cd, radius, shadows)
BOUNCE = {
    0: ((4430, 3330, 460), 5.0, 790, True),
    1: ((3045, 3370, 495), 6.5, 968, True),
    2: ((4540, 430, 2290), 28, 1290, True),
    3: ((6590, 824, 1510), 9, 874, True),
    4: ((6160, 2120, 1430), 15, 940, True),
    5: ((3020, 460, 1970), 8, 800, True),
    6: ((2605, 179, 1000), 4, 655, True),
    7: ((2070, 165, 493), 3.3, 592, True),
    8: ((5080, 1930, 924), 6.5, 807, True),
    9: ((3150, 3460, 1410), 20, 1280, True),
    10: ((4575, 3090, 2005), 4.5, 712, True),
    11: ((3070, 5870, 1860), 20, 1170, True),
    12: ((4520, 5530, 2100), 7.0, 802, True),
    14: ((1120, 501, 865), 22, 1270, True),
    15: ((-196, 275, 794), 13, 1040, True),
    16: ((465, 2440, 438), 3.6, 593, True),
    17: ((1140, 3325, 411), 3.1, 559, True),
}


def aim(origin, target):
    x, y, z = (b - a for a, b in zip(origin, target))
    return math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x))


def rebuild():
    import unreal as u
    actors = u.get_editor_subsystem(u.EditorActorSubsystem)
    world = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
    test_map = "/Game/System/Level/Level_One/LVL_LightTest.LVL_LightTest"
    if not world or world.get_path_name() != test_map:
        raise RuntimeError("Open a fresh LVL_One duplicate named " + test_map)
    scene = {a.get_name(): a for a in actors.get_all_level_actors()}
    if any(str(a.get_folder_path()).startswith("Route/") for a in scene.values()):
        raise RuntimeError("Route lighting already exists. Start from a fresh duplicate.")
    # Avoid applying world-space anchors to a different version of the course.
    for name, pos in (
        ("PlayerStart_0", (-663, -1080, 237)),
        ("BP_BaseDoorOpenerButton_C_1", (1790, 320, 280)),
        ("BP_BaseDoorOpenerButton_C_3", (4315, 1205, 1770)),
        ("BP_BaseDoorOpenerButton_C_5", (6760, 2010, 1230)),
        ("BP_BaseDoorOpenerButton_C_7", (4865, 4690, 1770)),
        ("StaticMeshActor_67", (3600, 4350, 100)),
        ("StaticMeshActor_26", (3576, 6200, 700)),
    ):
        loc = scene[name].get_actor_location() if name in scene else None
        if loc is None or math.dist((loc.x, loc.y, loc.z), pos) > 5:
            raise RuntimeError("Layout changed. Review anchor " + name)
    points = {key: scene["PointLight_%d" % key] for key in BOUNCE}
    sun = scene["DirectionalLight_0"].get_component_by_class(u.DirectionalLightComponent)
    sky = scene["SkyLight_0"].get_component_by_class(u.SkyLightComponent)
    fog = scene["ExponentialHeightFog_0"].get_component_by_class(u.ExponentialHeightFogComponent)

    def setup(component, rgb, cd, radius, shadow, size):
        component.modify()
        component.set_mobility(u.ComponentMobility.MOVABLE)
        component.set_intensity_units(u.LightUnits.CANDELAS)
        component.set_intensity(float(cd))
        component.set_attenuation_radius(float(radius))
        component.set_source_radius(float(size))
        component.set_light_color(u.LinearColor(*(c / 255 for c in rgb), 1.0), False)
        component.set_cast_shadows(shadow)
        component.set_editor_property("max_draw_distance", DRAW_DISTANCE)
        component.set_editor_property("max_distance_fade_range", FADE_RANGE)

    with u.ScopedEditorTransaction("OneBullet - Route lighting"):
        for component, intensity in ((sun, SUN), (sky, SKY)):
            component.modify()
            component.set_intensity(intensity)
        fog.modify()
        fog.set_editor_property("fog_density", FOG)
        fog.set_editor_property("fog_max_opacity", OPACITY)
        for key, (pos, cd, radius, shadow) in BOUNCE.items():
            actor = points[key]
            actor.modify()
            setup(actor.get_component_by_class(u.PointLightComponent), FILL, cd, radius, shadow, 40)
            actor.set_actor_location(u.Vector(*pos), False, True)
            actor.set_actor_label("Fill %02d" % key)
            actor.set_folder_path("Route/00 Fill")
        for group, label, pos, target, colour, cd, radius, inner, outer, shadows in SPOTS:
            pitch, yaw = aim(pos, target)
            actor = actors.spawn_actor_from_class(
                u.SpotLight, u.Vector(*pos), u.Rotator(pitch=pitch, yaw=yaw))
            if not actor:
                raise RuntimeError("Could not create " + label + ". Undo or reopen without saving.")
            actor.set_actor_label(label)
            actor.set_folder_path("Route/" + group)
            beam = actor.get_component_by_class(u.SpotLightComponent)
            setup(beam, colour, cd, radius, shadows, 6 if outer <= 16 else 16)
            beam.set_outer_cone_angle(float(outer))
            beam.set_inner_cone_angle(float(inner))
    u.log("Route lights ready. Test in Play before saving LVL_LightTest.")


if __name__ == "__main__":
    rebuild()
