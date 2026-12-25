"""Every shortened piece in the hammer, and how long the built ones are.

    devharness --profile Dev check game-checks/pieces.py --use bin/Release/HalfBeam.dll
"""

import math
import time

MODS = ["HalfBeam"]

# Flat, open ground in the test world.
SITE = (-283, 283)
PIECES = (
    "half_wood_pole",
    "half_wood_beam",
    "half_wood_beam_26",
    "half_wood_beam_45",
    "half_wood_beam_67",
    "half_log_pole",
    "quarter_log_pole",
    "half_worn_log_pole",
    "quarter_worn_log_pole",
    "eighth_worn_log_pole",
    "half_log_beam",
    "quarter_log_beam",
    "half_log_beam_26",
    "half_log_beam_45",
    "half_log_beam_67",
    "half_woodiron_pole",
    "quarter_woodiron_pole",
    "half_woodiron_beam",
    "quarter_woodiron_beam",
    "half_woodiron_beam_26",
    "half_woodiron_beam_45",
    "half_woodiron_beam_67",
    "half_darkwood_pole",
    "quarter_darkwood_pole",
    "half_darkwood_beam",
    "quarter_darkwood_beam",
    "half_darkwood_beam_26",
    "half_darkwood_beam_45",
    "half_darkwood_beam_67",
    "full_dvergr_pole",
    "half_dvergr_pole",
    "quarter_dvergr_pole",
    "half_ashwood_pole",
    "half_ashwood_beam",
    "half_ashwood_beam_26",
    "half_ashwood_beam_45",
    "half_ashwood_beam_67",
    "half_grausten_pillar_small",
    "half_grausten_pillar_medium",
    "half_grausten_beam_small",
    "half_grausten_beam_medium",
    "half_flametal_pillar",
    "quarter_flametal_pillar",
    "half_flametal_beam",
    "quarter_flametal_beam",
    "half_stave_pole",
    "quarter_stave_pole",
    "half_stave_beam",
    "quarter_stave_beam",
    "half_stave_beam_26",
    "half_stave_beam_45",
    "half_stave_beam_67",
    "half_stave_deco_pole",
    "quarter_stave_deco_pole",
    "half_stave_deco_beam",
    "quarter_stave_deco_beam",
    "half_stave_deco_beam_26",
    "half_stave_deco_beam_45",
    "half_stave_deco_beam_67",
)
LENGTHS = {"wood_pole": 1, "half_wood_pole": 0.5, "wood_pole_log": 2, "half_log_pole": 1, "quarter_log_pole": 0.5}
LEFTOVERS = tuple(LENGTHS)


def before_each(game):
    """Start at noon on open ground, unnoticed, with a hammer in hand that builds everything."""
    game.console("tod 0.5")
    game.console("env Clear")
    game.cheat("god", True)
    game.cheat("ghost", True)
    if not game.state()["takesInput"]:
        game.press("Escape")
    game.wait_until(lambda: game.state()["takesInput"], "the windows to close")
    if math.dist(game.state()["position"][::2], SITE) > 50:
        game.console(f"goto {SITE[0]} {SITE[1]}")
        game.wait_until(lambda: arrived(game), "the character to arrive", timeout=60)
        # The ground takes a moment to load around it.
        time.sleep(5)
    for prefab in LEFTOVERS:
        for left in game.find(prefab, radius=60):
            game.remove(left)
    game.move([SITE[0], 600, SITE[1]])
    game.console("nocost on")
    if not any(item["prefab"] == "Hammer" for item in game.state()["inventory"]):
        game.give("Hammer", equip=True)
    game.wait_until(lambda: game.state()["piece"], "the hammer to be in hand")


def arrived(game):
    """Whether the character is standing still at the site, after the teleport."""
    before = game.state()["position"]
    time.sleep(0.5)
    after = game.state()["position"]
    return math.dist(after[::2], SITE) < 5 and math.dist(before, after) < 0.01 and after[1] > 31


def check_hammer_has_every_piece(game):
    """Each of the pieces can be picked in the hammer."""
    for piece in PIECES:
        game.select(piece)
        game.expect(game.state()["piece"] == piece, f"{piece} to be picked")


def check_poles_have_their_length(game):
    """Poles are as long as their names say, found by standing on one that hangs in the air."""
    x, y, z = game.state()["position"]
    for pole, length in LENGTHS.items():
        built = game.spawn(pole, position=[x + 3, y + 3, z])
        game.move([x + 3, y + 6, z])
        # A pole reaches as far above its middle as below it.
        found = (game.state()["position"][1] - y - 3) * 2
        game.expect(abs(found - length) < 0.05, f"{pole} to be {length} m long, not {found:.2f} m")
        if game.exists(built):
            game.remove(built)


def check_build(game):
    """A shortened pole can be built."""
    x, y, z = game.state()["position"]
    game.select("half_wood_pole")
    game.look_at([x + 2.5, y, z])
    time.sleep(0.5)
    game.controls.click("left")
    game.wait_until(lambda: game.find("half_wood_pole"), "the pole to be built")
