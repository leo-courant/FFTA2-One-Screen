#!/usr/bin/env python3
"""Build the review page: one picture per fix, BEFORE on the left and AFTER on the right.

    .venv/bin/python scripts/review_page.py        -> preview/review/index.html
                                                      (http://localhost:8766/review/)

Each pair becomes one PNG with the two words burnt into it, so a picture
can't be mistaken for the other when it is looked at by itself.  Add a
ticket's pairs to PAIRS when it is built; paths are relative to the repo.
A pair is (caption, before, after) or (caption, before, after, crop box).
A fifth item, (left word, right word), replaces BEFORE and AFTER where the two pictures
are not a fault and its fix (ticket 58: the USA version beside the Japan one); the bands
are then blue, and the caption says what is compared.

The page shows only the tickets the user still has to look at: those the board
(scripts/tickets.py) lists as waiting for the user or in progress.  Done tickets keep
their pairs here but are left off the page (the user, 2026-12-06: no need to show what
is already done).  A ticket back for another review round replaces its earlier pairs
with the new round's, so the page shows only its latest changes.
"""
import html
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "preview", "review")
DECK = "shots/deck/"
T58 = "preview/t58/final/"
UJ = ("USA", "JAPAN")       # ticket 58: two versions side by side
W, BAND, GAP = 1280, 64, 16

PAIRS = [
    (72, "Region map of the underground region: the corners and the place box back at the screen's edges",
     "Map of Ivalice: pick the underground region (the far-west cave area) and enter it with A, or come in by "
     "the road from the neighbouring mountain region", [
        ("Deck, your save of 2026-12-10, just in from the neighbouring mountain region. Before: the emblem, the region's name, "
         "the menu button and the place box stayed where the 4:3 game has them, so the date ran under the "
         "menu button; after: they go to the screen's edges as on every other region, and the date sits "
         "beside the name. The area's map, the figure and the markers do not move",
         "preview/t72/deck_user_before.png", "preview/t72/deck_user_after.png"),
        ("The game's own 4:3 picture (widescreen off, placed as the Deck shows the 4:3 part) beside the fix, "
         "same moment: the area's map, the figure, the X and the arrow sit the same way",
         "preview/t72/game_user.png", "preview/t72/deck_user_after.png", None, ("GAME 4:3", "AFTER")),
        ("Deck, the same, the cursor pressed up off the area (the place box closes, as in the game)",
         "preview/t72/deck_user_nobox_before.png", "preview/t72/deck_user_nobox_after.png"),
        ("melonDS, the late test save (largest CP and Gil, an auction on): the date takes its second line under "
         "Gil, with the auction's days under it (ticket 70's layout for long names)",
         "preview/t72/melon_late_before.png", "preview/t72/melon_late_after.png"),
        ("16:9 (1920x1080), your save", "preview/t72/w_user_before.png", "preview/t72/w_user_after.png"),
        ("Deck, the neighbouring mountain region (your save): unchanged", "preview/t72/deck_aldanna_before.png",
         "preview/t72/deck_aldanna_after.png"),
        ("Deck, the map of Ivalice with the underground region picked: unchanged", "preview/t72/deck_ivalice_before.png",
         "preview/t72/deck_ivalice_after.png"),
    ]),
    (71, "Shop: the window asking how many to buy or sell, back over the list",
     "Any shop: Buy (or Sell), pick an item with A; the window that asks how many opens over the list", [
        ("Deck, buying three Rods. Before: the window slid 82 pixels right, its total cut by the view's edge; "
         "after: over the list, where the game puts it",
         "preview/t71/deck_qty3_before.png", "preview/t71/deck_qty3_after.png"),
        ("The game's own 4:3 picture (widescreen off, placed as the Deck shows the 4:3 part) beside the fix, "
         "same moment: the window sits over the list the same way",
         "preview/t71/game_qty3.png", "preview/t71/deck_qty3_after.png", None, ("GAME 4:3", "AFTER")),
        ("Deck, an item that teaches nothing (the description box under the list)",
         "preview/t71/deck_qty_before.png", "preview/t71/deck_qty_after.png"),
        ("Deck, selling a Potion: the same window, the same fault", "preview/t71/deck_sell_before.png",
         "preview/t71/deck_sell_after.png"),
        ("16:9 (1920x1080), buying three Rods", "preview/t71/w_qty3_before.png", "preview/t71/w_qty3_after.png"),
        ("Europe, Deck", "preview/t71/eu_qty3_before.png", "preview/t71/eu_qty3_after.png"),
        ("Battle, View Abilities (the list the window was taken for): unchanged",
         "preview/t71/abil_before.png", "preview/t71/abil_after.png"),
    ]),
    (70, "Region map: the clan line's date no longer written over a long region name",
     "Map of Ivalice: pick the ruins area in the far west (A) and stand on its region map; the top line of "
     "date, CP and Gil is there whenever the menu button shows", [
        ("Deck, the far-west ruins area (the longest name seen; the late save's largest CP and Gil). Before: the "
         "date ran over the end of the name; after: the name is measured, and as the date would reach it, the date "
         "takes a second line, right-aligned under Gil, with the auction's days under it (the fallback ticket 57 "
         "planned for this case; you have not seen it yet)",
         "preview/t70/ruins_before.png", "preview/t70/ruins_after.png"),
        ("16:9 (1920x1080), the same region", "preview/t70/w_ruins_before.png", "preview/t70/w_ruins_after.png"),
        ("Deck, a short-named region, late save: unchanged, the date stays beside the name",
         "preview/t70/deck_short_late_before.png", "preview/t70/deck_short_late_after.png"),
        ("Deck, a short-named region, early save: unchanged", "preview/t70/deck_short_early_before.png",
         "preview/t70/deck_short_early_after.png"),
        ("Deck, the map of Ivalice: its clan line unchanged", "preview/t70/deck_ivalice_before.png",
         "preview/t70/deck_ivalice_after.png"),
    ]),
    (69, "Region map: the area's map back under the figure, the cursor and the balloons",
     "Map of Ivalice: pick an area (A) and stand on its own map; move the cursor about. Two regions had it "
     "(the port region of your 19:23:46 screenshot, and the region two areas further along with R from it)", [
        ("Deck (melonDS), the port region from your screenshot. Before: the area's map sat 55 pixels left and 18 "
         "up of where the game puts it (it went along with the region's emblem in the top-left corner), so the "
         "figure stood beside its place; after: the figure on its place",
         "preview/t69/port_melon_before.png", "preview/t69/port_melon_after.png"),
        ("Same region, cursor moved one place along", "preview/t69/port_before.png", "preview/t69/port_after.png"),
        ("The unmodified game (its lower screen, placed as the Deck shows the 4:3 part) beside the fix, same "
         "moment", "preview/t69/port_game.png", "preview/t69/port_after.png", None, ("UNMODIFIED GAME", "AFTER")),
        ("Cursor below the map: the game's own. Pressed down past the area's last place, the cursor points at "
         "the neighbouring area and the place box closes, in the unmodified game too (your 19:23:22 and "
         "19:23:46 screenshots show this, on top of the map's slide)",
         "preview/t69/port_cursor_game.png", "preview/t69/port_cursor_after.png", None, ("UNMODIFIED GAME", "AFTER")),
        ("Same moment, before and after", "preview/t69/port_cursor_before.png", "preview/t69/port_cursor_after.png"),
        ("Deck, the other region it happened on (north-west, the airship town)", "preview/t69/north_before.png",
         "preview/t69/north_after.png"),
        ("Same region, cursor off the area to the right", "preview/t69/north_d_before.png",
         "preview/t69/north_d_after.png"),
        ("Deck, the region of your 19:23:11 screenshot (west of the city): already right since ticket 63, on the "
         "Deck now; left, your build of that evening", "preview/t69/west_4c3e019.png", "preview/t69/west_after.png",
         None, ("YOUR BUILD THEN", "NOW")),
        ("Same region, cursor on another place", "preview/t69/west_c_4c3e019.png", "preview/t69/west_c_after.png",
         None, ("YOUR BUILD THEN", "NOW")),
        ("16:9 (1920x1080), the port region", "preview/t69/port_169_before.png", "preview/t69/port_169_after.png"),
    ]),
    (68, "Change Equipment: what each kind of equipment teaches (no change: every kind already shows its rows)",
     "Unit menu, Change Equipment: highlight a helm, armour, shield or accessory, then A for the item list "
     "and move through it (left/right changes category)", [
        ("Deck, early save, Helms: the hat from your screenshot (the first hat in the game: Defense +2, "
         "Resistance +5). Right, Item Info (R) on the same hat: the game's own panel lists no abilities. "
         "The hat teaches nothing, so there is no row to show",
         "preview/t68/ph_list.png", "preview/t68/ph_info.png", None, ("ITEM LIST", "ITEM INFO")),
        ("Deck, late save, Helms: a hat that teaches nothing beside one that teaches two",
         "preview/t68/hat_none.png", "preview/t68/hat_two.png", None, ("TEACHES NONE", "TEACHES TWO")),
        ("Deck, the unit's pieces, the helm highlighted: the same two hats worn",
         "preview/t68/step1_none.png", "preview/t68/step1_two.png", None, ("TEACHES NONE", "TEACHES TWO")),
        ("Deck, Armor: two and three", "preview/t68/arm_two.png", "preview/t68/arm_three.png", None,
         ("TEACHES TWO", "TEACHES THREE")),
        ("Deck, Armor: none; the one that teaches three, worn, in the unit's pieces",
         "preview/t68/arm_none.png", "preview/t68/step1_arm3.png", None, ("TEACHES NONE", "UNIT'S PIECES")),
        ("Deck, Accessories: none and two", "preview/t68/acc_none.png", "preview/t68/acc_two.png", None,
         ("TEACHES NONE", "TEACHES TWO")),
        ("Deck, the accessory that teaches two, worn", "preview/t68/acc_two.png", "preview/t68/step1_acc.png",
         None, ("ITEM LIST", "UNIT'S PIECES")),
        ("Deck, early save, a shield (three)", "preview/t68/shield_list.png", "preview/t68/shield_step1.png",
         None, ("ITEM LIST", "UNIT'S PIECES")),
        ("16:9 (1920x1080), a helm that teaches two", "preview/t68/169_hat_two.png",
         "preview/t68/169_step1_two.png", None, ("ITEM LIST", "UNIT'S PIECES")),
        ("16:9, armour that teaches three", "preview/t68/169_hat_two.png", "preview/t68/169_arm_three.png",
         None, ("HELM", "ARMOUR")),
    ]),
    (67,"Journal update: the book on the one screen instead of black",
     "End of a story quest (here story quest 3): after the closing talk the scene fades to black and the "
     "game writes the new journal entry on the top screen", [
        ("Deck (melonDS), the new entry being written: before, the screen stays black; after, the book, as the "
         "top screen shows it (stretched to the width, as SELECT's swap in battle)",
         "preview/t67/deck_book_before.png", "preview/t67/deck_book_after.png"),
        ("16:9 (melonDS), the same moment", "preview/t67/169_book_before.png", "preview/t67/169_book_after.png"),
        ("Deck, the seconds before the book opens (the top screen shows the desk, then flashes white): still black, "
         "as before; the book comes up out of the white flash",
         "preview/t67/deck_desk_before.png", "preview/t67/deck_desk_after.png"),
        ("Deck, the closing talk just before: unchanged", "preview/t67/deck_scene_before.png",
         "preview/t67/deck_scene_after.png"),
        ("Deck, after the book closes: back on the region map, as before", "preview/t67/deck_map_before.png",
         "preview/t67/deck_map_after.png"),
    ]),
    (66, "Shop: what the highlighted item teaches, under the buy and sell lists (round 1: the boxes spaced apart)",
     "Any shop: Buy (or Sell), move the cursor through the list and change category with left/right", [
        ("Deck, Buy, an item that teaches three (the most any item can): a gap now between the two boxes "
         "side by side and between the lines, so each ability is its own box",
         "preview/t66/rod_before.png", "preview/t66/rod_after.png"),
        ("Deck, an item that teaches two", "preview/t66/harp_before.png", "preview/t66/harp_after.png"),
        ("Deck, an item that teaches one: unchanged", "preview/t66/staff_before.png", "preview/t66/staff_after.png"),
        ("Deck, Sell, an item that teaches three", "preview/t66/sell_before.png", "preview/t66/sell_after.png"),
        ("16:9 (1920x1080), three", "preview/t66/rod_169_before.png", "preview/t66/rod_169_after.png"),
        ("16:9, two", "preview/t66/harp_169_before.png", "preview/t66/harp_169_after.png"),
    ]),
    (64, "Scrolled lists: each row's name on its row, the selected one on the bar",
     "Bazaar, recipe list: scroll down past the fifth recipe; Change Jobs: scroll down the job list", [
        ("Deck (melonDS), bazaar list scrolled to the end, cursor on the last row. Before: every name one row "
         "up (one over the list's top), the selected row's name hidden, the last row empty",
         "preview/t64/deck_last_before.png", "preview/t64/deck_last_after.png"),
        ("Same list, cursor on a middle row", "preview/t64/deck_mid_before.png", "preview/t64/deck_mid_after.png"),
        ("Same list, cursor on the first row shown", "preview/t64/deck_first_before.png",
         "preview/t64/deck_first_after.png"),
        ("16:9 (melonDS), cursor on the last row", "preview/t64/16x9_last_before.png",
         "preview/t64/16x9_last_after.png"),
        ("16:9, cursor on a middle row", "preview/t64/16x9_mid_before.png", "preview/t64/16x9_mid_after.png"),
        ("Deck, Change Jobs scrolled to the end, cursor on the last row", "preview/t64/jobs_j10_before.png",
         "preview/t64/jobs_j10_after.png"),
        ("Deck, Change Jobs, cursor two rows up", "preview/t64/jobs_j8_before.png",
         "preview/t64/jobs_j8_after.png"),
    ]),
    (63, "World map: the zoom into an area and back out",
     "Map of Ivalice, late save: pick an area (A) and watch the zoom to its own map; then back out (B)", [
        ("Deck, zooming into Camoa (times from the A press). Before: the area's own map flew in from the wrong "
         "place, a grey bar showed at the right edge, and the figure and arrows were left behind; after: it grows "
         "where it stands", "preview/t63/camoa_in_before.png", "preview/t63/camoa_in_after.png"),
        ("Same zoom, one moment large (1.30 s)",
         "preview/t63/camoa_078_before.png", "preview/t63/camoa_078_after.png"),
        ("The unmodified game (its lower screen, enlarged as the Deck shows the 4:3 part) beside the fix, same "
         "moments", "preview/t63/camoa_in_game.png", "preview/t63/camoa_in_after.png", None,
         ("UNMODIFIED GAME", "AFTER")),
        ("Deck, backing out of the forest region to the map. Before: the area's map jumped about and a garbled patch "
         "showed at the bottom (the edge art written over the area's picture)", "preview/t63/targ_out_before.png",
         "preview/t63/targ_out_after.png"),
        ("Deck, into an area at the map's far left (the Ruins, below the globe), ending on its region "
         "map. Before: grey and black bands at the left, and the region map slid right, off the figure",
         "preview/t63/ruins_in_before.png", "preview/t63/ruins_in_after.png"),
        ("Deck, backing out of the Ruins", "preview/t63/ruins_out_before.png", "preview/t63/ruins_out_after.png"),
        ("16:9, zooming into Camoa", "preview/t63/camoa_in_16x9_before.png",
         "preview/t63/camoa_in_16x9_after.png"),
    ]),
    (61, "Thin line through the target's portrait",
     "Battle: choose an action and a target; the target's portrait, bottom right (and a speech bubble with its speaker on the right)", [
        ("Deck size (melonDS 8x), close up. The wolf as the target of Cure (your tomato is not in a test save): "
         "the line through its snout, then none", "preview/t61/wolf_before.png", "preview/t61/wolf_after.png",
         (980, 480, 1280, 800)),
        ("Same, the whole screen", "preview/t61/wolf_before.png", "preview/t61/wolf_after.png"),
        ("A human target (Luso, Attack), Deck size: no line here before either; the portrait the same",
         "preview/t61/luso_deck_before.png", "preview/t61/luso_deck_after.png", (960, 440, 1280, 800)),
        ("Same, 16:9 (1920x1080)", "preview/t61/luso_16x9_before.png", "preview/t61/luso_16x9_after.png",
         (1440, 594, 1920, 1080)),
        ("Same, 4:3 (melonDS at 1280x800)", "preview/t61/luso_4x3_before.png", "preview/t61/luso_4x3_after.png",
         (960, 440, 1280, 800)),
        ("A speech bubble whose speaker is on the right (the same kind of portrait, drawn facing left): unchanged",
         "preview/t61/story_before.png", "preview/t61/story_after.png", (1040, 30, 1280, 340)),
    ]),
    (62,"World map: the figure stands on its area again",
     "Map of Ivalice (zoomed out), late save: the figure, the quest balloons, the cursor and the place name", [
        ("Deck. Standing on the area below the selected one: the figure, the balloons, the cursor and the place "
         "name sat about 15 game pixels above their areas (the mod slides the map down here and they stayed)",
         "preview/t62/deck_r0_before.png", "preview/t62/deck_r0_after.png"),
        ("Deck, right after moving one area up (as in your second screenshot)",
         "preview/t62/deck_m2_before.png", "preview/t62/deck_m2_after.png"),
        ("Deck, an area at the map's left side: there the map also slides sideways, and they now follow both ways",
         "preview/t62/deck_r6_before.png", "preview/t62/deck_r6_after.png"),
        ("melonDS, Deck size", "preview/t62/melon_before.png", "preview/t62/melon_after.png"),
        ("16:9, right after the move", "preview/t62/16x9_m2_before.png", "preview/t62/16x9_m2_after.png"),
        ("The unmodified game (its lower screen) beside the fix's middle 4:3 part, same moment: everything at the "
         "same place on the map", "preview/t62/game_m2.png", "preview/t62/after_m2_crop.png", None,
         ("UNMODIFIED GAME", "AFTER")),
    ]),
    (60, "Thin line through the target's card", "Battle: choose an action and a target; the target's card, bottom right", [
        ("Deck size (melonDS 8x), close up. Test battle with the card one pixel left of where it usually lands here "
         "(the place your tomato's card was): the line, then none", "preview/t60/deck_before.png", "preview/t60/deck_after.png",
         (840, 600, 1280, 800)),
        ("Same, the whole screen", "preview/t60/deck_before.png", "preview/t60/deck_after.png"),
        ("Deck size, the card four pixels further right: the line in another place, then none",
         "preview/t60/deck2_before.png", "preview/t60/deck2_after.png", (840, 600, 1280, 800)),
        ("16:9 (1920x1080), the card where the game puts it: the line, then none", "preview/t60/16x9_before.png",
         "preview/t60/16x9_after.png", (1260, 900, 1920, 1080)),
        ("Test emulator (scripts/solo.py), the forecast of the second battle: the gap shows there too, as a wider line",
         "preview/t60/solo_forecast_before.png", "preview/t60/solo_forecast_after.png", (840, 600, 1280, 800)),
        ("Same, another battle (story quest 3), whole screen", "preview/t60/solo_bq3_before.png", "preview/t60/solo_bq3_after.png"),
    ]),
    (58, "Japan version", "The Japanese game, from the title on (blue bands: USA beside Japan, to compare the layout)", [
        ("Law announcement, Japan: the bar stopped short of the right edge", T58 + "law_before.png", T58 + "law_after.png"),
        ("World map, Japan: the weather mark floated outside its circle (top left)", T58 + "camoa_before.png", T58 + "camoa_after.png"),
        ("World map with the clan line, early save", T58 + "us_early.png", T58 + "s_worldmap.png", None, UJ),
        ("World map, late save with the largest numbers: Japan's line is wider, so its date goes to a second line",
         T58 + "us_late.png", T58 + "l_worldmap.png", None, UJ),
        ("Map of Ivalice", T58 + "us_ivalice.png", T58 + "l_ivalice.png", None, UJ),
        ("Japan in melonDS (it showed a black screen there before this session): first battle, world map",
         T58 + "melon_battle1.png", T58 + "melon_worldmap.png", None, ("JAPAN, MELONDS", "JAPAN, MELONDS")),
        ("Battle", T58 + "us_battle.png", T58 + "jp_battle.png", None, UJ),
        ("Forecast", T58 + "us_forecast.png", T58 + "jp_forecast.png", None, UJ),
        ("Law panel", T58 + "us_law.png", T58 + "jp_law.png", None, UJ),
        ("Unit placement", T58 + "us_place.png", T58 + "jp_place.png", None, UJ),
        ("Unit menu", T58 + "us_unitmenu.png", T58 + "jp_unitmenu.png", None, UJ),
        ("Change Jobs", T58 + "us_jobs.png", T58 + "jp_jobs.png", None, UJ),
        ("View Abilities list", T58 + "us_abil_items_list.png", T58 + "jp_abil_items_list.png", None, UJ),
        ("Shop: buy", T58 + "us_buy.png", T58 + "jp_buy.png", None, UJ),
        ("Equipment list", T58 + "us_equip_list.png", T58 + "jp_equip_list.png", None, UJ),
        ("Pub", T58 + "us_pub.png", T58 + "jp_pub.png", None, UJ),
        ("Clan trials", T58 + "us_late_trials.png", T58 + "jp_late_trials.png", None, UJ),
        ("Quest roster", T58 + "us_late_roster.png", T58 + "jp_late_roster.png", None, UJ),
        ("Bazaar", T58 + "us_late_bazaar.png", T58 + "jp_late_bazaar.png", None, UJ),
        ("Quest report and results, Japan (its report is a speech bubble)", T58 + "questreport.png", T58 + "questresults.png",
         None, ("JAPAN", "JAPAN")),
    ]),
    (59, "Dialogue choice: cursor and marks on the text", "A clan trial, after picking the title (any dialogue with a choice)", [
        ("First option selected (the moment of your screenshot)", "preview/t59/before_1.png", "preview/t59/after_1.png"),
        ("Second option selected", "preview/t59/before_2.png", "preview/t59/after_2.png"),
    ]),
    (57, "Clan summary on the world map", "World map", [
        ("Region map, early save", "preview/t57/early_0.png", "preview/t57/early_5.png"),
        ("Region map, late save", "preview/t57/late_0.png", "preview/t57/late_5.png"),
        ("Map of Ivalice, late save", "preview/t57/ivalice_0.png", "preview/t57/ivalice_5.png"),
    ]),
    (55, "Smaller portraits (7/8)", "Any battle, any dialogue", [
        ("Battle: the unit's card", "preview/t55/battle_4096.png", "preview/t55/battle_3584.png"),
        ("Story dialogue", "preview/t55/story_4096.png", "preview/t55/story_3584.png"),
        ("Close-up", "preview/t55/crop_4096.png", "preview/t55/crop_3584.png"),
    ]),
    (54, "Fitting Room: the unit card covered the item list", "Shop, Fitting Room", [
        ("Item list", "preview/t54/list_before.png", "preview/t54/list_after.png"),
        ("Item list, another item", "preview/t54/list2_before.png", "preview/t54/list2_after.png"),
        ("Unit picker", "preview/t54/pick_before.png", "preview/t54/pick_after.png"),
    ]),
    (53, "Stale, cut-off panel at the left", "Item Info and Set Abilities", [
        ("Change Equipment, Item Info (before: your screenshot)",
         "preview/t53/before-iteminfo.jpg", "preview/t53/equip-info.png"),
        ("Set Abilities, reaction list (before: your screenshot)",
         "preview/t53/before-setabil.jpg", "preview/t53/setabil-reaction.png"),
    ]),
    (52, "Load screen's prompt under its bar", "Title, Load (and Save)", [
        ("Load", "preview/t52/load-before.png", "preview/t52/load-after.png"),
        ("Save", "preview/t52/save-before.png", "preview/t52/save-after.png"),
    ]),
    (50, "Unit sheet shown by itself in the clan menus", "Clan menus", [
        ("Party list", "preview/t50/party_now.png", "preview/t50/built/party.png"),
        ("Unit menu", "preview/t50/unitmenu_now.png", "preview/t50/built/unitmenu.png"),
        ("Unit menu, late save", "preview/t50/built/l_unitmenu_old.png", "preview/t50/built/l_unitmenu.png"),
        ("Fitting Room's unit picker", "preview/t50/built/fitting_old.png", "preview/t50/built/fitting.png"),
        ("Change Equipment: the unit's pieces", "preview/t50/equip_b_now.png", "preview/t50/built/equip_b.png"),
        ("The unit's pieces, late save", "preview/t50/l_equip_b_now.png", "preview/t50/built/l_equip_b.png"),
        ("Change Equipment: item list", "preview/t50/equip_list3_now.png", "preview/t50/built/list3.png"),
        ("Item list, late save", "preview/t50/l_equip_list2_now.png", "preview/t50/built/l_list2.png"),
    ]),
    (49, "Quest results screen out of place", "After any quest", [
        ("Results window (before: your screenshot, another quest)",
         DECK + "20261205000020_1.jpg", "preview/t49/deck_tree_done.png"),
        ("Results window, same quest", "preview/t49/deck_head_done.png", "preview/t49/deck_tree_done.png"),
        ("While it slides in", "preview/t49/deck_head_slide.png", "preview/t49/deck_tree_slide.png"),
    ]),
    (47, "Region map with the quest report doesn't fill the width", "Quest report, after a quest", [
        ("Quest report (before: your screenshot)", DECK + "20261205002542_1.jpg", "shots/t47/exp/x2.png"),
    ]),
    (46, "Quest list's top bar stops short of the screen edges", "Pub and clan menu quest lists", [
        ("Pub: current quests", "preview/t46/deck_head_current.png", "preview/t46/deck_fix_current.png"),
        ("Clan menu: quest list", "preview/t46/deck_head_quests.png", "preview/t46/deck_fix_quests.png"),
        ("Pub: quest roster", "preview/t46/deck_head_late_roster.png", "preview/t46/deck_fix_late_roster.png"),
        ("Clan menu: loot", "preview/t46/deck_head_loot.png", "preview/t46/deck_fix_loot.png"),
        ("Shop: buy", "preview/t46/deck_head_buy.png", "preview/t46/deck_fix_buy.png"),
        ("Shop: sell", "preview/t46/deck_head_sell.png", "preview/t46/deck_fix_sell.png"),
        ("Equipment list", "preview/t46/deck_head_equip_list.png", "preview/t46/deck_fix_equip_list.png"),
        ("Token Emporium", "preview/t46/deck_head_late_emporium.png", "preview/t46/deck_fix_late_emporium.png"),
    ]),
    (45, "Thin vertical line beside the judge", "Law Bonus panel, end of a battle", [
        ("Law Bonus panel", "shots/t45/cmp_head.png", "shots/t45/cmp_fix-deck.png"),
        ("Close-up of the judge (3x)", "shots/t45/cmp_head.png", "shots/t45/cmp_fix-deck.png",
         (260, 40, 687, 307)),
    ]),
]


def font(size):
    for p in ("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def side(path, crop):
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    if crop:
        im = im.crop(crop)
    if im.width != W:
        im = im.resize((W, round(im.height * W / im.width)), Image.NEAREST)
    return im


def pair_png(before, after, crop, dest, words=None):
    a, b = side(before, crop), side(after, crop)
    h = max(a.height, b.height)
    out = Image.new("RGB", (2 * W + GAP, BAND + h), (22, 22, 26))
    d = ImageDraw.Draw(out)
    f = font(40)
    left, right = ((words[0], (40, 90, 160)), (words[1], (40, 90, 160))) if words else \
        (("BEFORE", (190, 40, 40)), ("AFTER", (30, 140, 60)))
    for x, (word, colour), im in ((0, left, a), (W + GAP, right, b)):
        d.rectangle((x, 0, x + W - 1, BAND - 1), fill=colour)
        d.text((x + W // 2, BAND // 2), word, font=f, fill="white", anchor="mm")
        out.paste(im, (x, BAND))
    out.save(dest)


def open_tickets():
    """Numbers of the tickets waiting for the user's look or being built."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tickets
    return {t["n"] for t in tickets.board() if t["state"] in ("review", "building")}


def main():
    os.makedirs(OUT, exist_ok=True)
    body, missing = [], []
    shown = open_tickets()
    for f in os.listdir(OUT):                 # pictures of tickets no longer shown
        if f.endswith(".png") and f.split("_")[0][1:].isdigit() and int(f.split("_")[0][1:]) not in shown:
            os.remove(os.path.join(OUT, f))
    todo = [t for t in PAIRS if t[0] in shown]
    if not todo:
        body.append("<p>Nothing is waiting for your look.</p>")
    for num, title, where, pairs in todo:
        body.append(f'<h2 id="t{num}">Ticket {num}: {html.escape(title)}</h2>'
                    f'<p>Where in the game: {html.escape(where)}</p>')
        for i, p in enumerate(pairs):
            caption, before, after = p[:3]
            crop = p[3] if len(p) > 3 else None
            lost = [x for x in (before, after) if not os.path.exists(os.path.join(ROOT, x))]
            if lost:
                missing += lost
                continue
            name = f"t{num}_{i + 1}.png"
            pair_png(before, after, crop, os.path.join(OUT, name), p[4] if len(p) > 4 else None)
            body.append(f'<h3>{html.escape(caption)}</h3>'
                        f'<a href="{name}"><img src="{name}" alt="before, after"></a>')
    nav = " ".join(f'<a href="#t{n}">{n}</a>' for n, *_ in todo)
    page = ('<!doctype html><meta charset="utf-8"><title>Review: before and after</title>'
            '<style>body{background:#16161a;color:#ddd;font:16px/1.5 system-ui;margin:0;padding:20px}'
            'h2{margin:48px 0 0;border-top:2px solid #555;padding-top:16px}h3{margin:20px 0 6px;font-size:16px}'
            'p{color:#aaa;margin:2px 0}img{width:100%;display:block;image-rendering:pixelated}'
            'a{color:#9bf}nav{font-size:18px}</style>'
            '<h1>Review: before and after</h1>'
            '<p>Every picture is one fix: the red half is the mod before the fix, the green half after it. '
            'Blue bands are two versions of the game side by side, not a fix. '
            'Click a picture for its real size.</p>'
            f'<nav>Tickets: {nav}</nav>' + "".join(body))
    with open(os.path.join(OUT, "index.html"), "w") as fh:
        fh.write(page)
    for m in missing:
        print("missing:", m, file=sys.stderr)
    print(os.path.join(OUT, "index.html"))


if __name__ == "__main__":
    main()
