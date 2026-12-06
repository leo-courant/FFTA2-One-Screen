# 66: Shop: the highlighted item's abilities shown in the buy list

**What to build:** In the shop's buy list the player sees the highlighted item's stats, but not the abilities it teaches: for those they must open Item Info (L/R) on each item in turn. Show the highlighted item's abilities (what it teaches) in the buy list itself, beside or with the stats, and keep them current as the cursor moves, so comparing items needs no Item Info.

**Blocked by:** None. A wish from the user while playing (2026-12-06).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD b529b94, sha1 5e77122e). Was: built (2026-12-06), waiting for the user's look (review round 1: the ability boxes spaced apart). Preview http://localhost:8766/review/#t66

- [x] Buy list: the highlighted item's abilities readable without Item Info, updated as the cursor moves (an item with no abilities, one, and the most seen), Deck and 16:9; 4:3 unchanged
- [x] The stats shown there now, Item Info and its jobs page (ticket 53), and the Fitting Room (ticket 54) unchanged
- [x] The sell list given the same if it is the same screen and cheap, or a note says why not (same screen, same sheet: it has them)
- [x] Before-and-after pictures for the user (`scripts/review_page.py`, `#t66`)

## Leads

- **What the mod shows in the shop now.** `item_side` in `src/hook.c` (ticket 53): beside Item Info, in the shop's lists (`EQUIP_STEP` 0, no unit sheet), the info screen's stat block of the item, cropped (source 144,64..256,192, shown at 20,40). Find what the buy list shows outside Item Info and where the abilities are: on the info screen somewhere the mod does not crop yet, or only in the game's own Item Info panel on the gameplay screen. If the info screen has them, a second crop is the cheap way (as tickets 16, 33 and 50 did); if not, the names must be drawn from the item's data, which costs blob room.
- **What the user has liked before.** Ticket 16 round 1: abilities floating above a menu (a blue box, then names on a light tint) looked odd to the user. Ticket 50's rows (what each piece teaches, under the list in Change Equipment) and ticket 33's bazaar rows (info-screen rows at 1:1 under the list) were approved: lay this out as part of the screen, as those are.
- **Room.** The blob is nearly full (ticket 56; `patch.py` prints what is left). A crop through the existing overlay code costs little; drawing text does not.
- **Test states and walks.** `states/s_shop.dst`, `states/late/l_shop.dst` (more items, more abilities); `scripts/solo_menus.sh`'s `sbuy`, `sbuy_info`, `sbuy_info_jobs` steps.
- If the abilities can only be shown by changing the shop's layout in a way the user has not seen (the list moved, the stats moved), build the preview first and ask.

## Findings (2026-12-06)

- **What the buy list showed.** Outside Item Info the mod added nothing to the buy or sell list: the gameplay screen had the list, the Gil box and the description box; the stat block (ticket 53's `item_side` 1) only comes up beside Item Info. So there were no stats "there now" to keep; Item Info and its stat block are unchanged.
- **Where the abilities are.** The info screen's item sheet already shows them, in the shop's buy and sell lists alike: up to three rows left of the stat block, one per ability, 32 px each (x 22-136 from y 96, 128, 160: icon and name, the AP number and bar, the job's tag), the same widget as the rows ticket 50 shows in Change Equipment. So a crop of the existing overlay was enough; no text drawing, no item data read.
- **Signals.** The item sheet is told by its frame: the info screen's layer 2 has tile 0x46 at row 1, column 0 in the buy and sell lists of every category (weapons, armour, shields, items), in USA, Europe and Japan; 0x320 or 0 on the shop menu, 0x14A on the unit sheets, 0 in the bazaar and the emporium. A row is filled when layer 1 has a tile at row 12/16/20, column 5 (the ability's name); every region. The Fitting Room's list is `EQUIP_STEP` 1 and keeps ticket 50's card and rows; Item Info (`ITEM_PANEL`) keeps ticket 53's stat block.
- **Room.** Deck view: list y 41-131, Gil box y 143-153 (x 270-366), description box x 58-307 y 151-217, the L/R hint x 0-94 from y 213. 16:9: the same, 12 higher. Three rows side by side (348 px) would cross the hints' corners on 16:9; two to a line with the third centred under them stays clear of the Gil box and both hints on both presets.

## Built (2026-12-06)

`src/hook.c`: `shop_list`, `shop_rows`, `SHOP_SHEET` (frame_hook), `shop_draw` (ov_draw), `eq_put_away` (now also for the shop's description box).

- While the shop's buy or sell list is up (widescreen only, not in battle) the overlay stays on, and the highlighted item's filled rows are drawn opaque at 1:1 in the description box's place, two to a line (x centre ± 116, y `2*edge_py + 119`, under the Gil box) and a third centred under them, as ticket 50's rows in Change Equipment.
- The description box is put away while the item has at least one row, and comes back for an item that teaches nothing (a potion's text is all there is to know about it). For an item that teaches something, its kind (one- or two-handed, armour type), its "On Hit" line and its flavour text go with the box while it is away: the same trade the user approved in Change Equipment's item list (ticket 50).
- Follows the cursor (the rows are counted every frame; the picture follows within the overlay's redraw, a few frames), the category change and buying (the quantity window opens over the list, not over the rows).
- The stats are still only beside Item Info: adding the stat block to the list itself would need the list to slide right as in Change Equipment (a layout the user has not seen in the shop), so it is left as a question (below).
- Blob 29620 of 32768 (+440). 4:3 build byte-identical to before.

### Checks

- `solo.py` on `states/s_shop.dst`: Buy, items with three, one and no abilities in every category, the category change, buying (quantity window, the purchase), Item Info and its jobs page, back to the list, Sell (an item with three). 16:9 (1920x1080), Europe (`states/eu/s_shop.dst`) and Japan (`states/jp/s_shop.dst`; Japan's list is a row taller and its description box lower, the rows still fit above it).
- `vram_guard.py` silent on the shop walk (Buy, Item Info, buying, Sell).
- `solo_menus.sh` on the build before and after (into `build/t66/menus_before`, `menus_after`, 108 pictures each): only the shop's lists changed (`buy_rows*`, `sell_rows3`); the other differences are animation phase (units' poses, the cursor, the category bar's icon), the same layout in each pair. New walk there: `buy_rows3`, `buy_rows1`, `buy_rows0`, `buy_rows_info`, `sell_rows3`.
- `test_modpatch.py` passes.
- melonDS: not seen. `states/m_shopmenu.ml1` is the late save, whose Buy does nothing (as `late/l_shop.dst`, ticket 50), and no other melonDS state is in a shop. No new address or patch site: the change is crops of the existing overlay (checked in melonDS for ticket 50's rows).

Preview: http://localhost:8766/review/#t66 (`scripts/review_page.py`, pictures in `preview/t66/`).

## The most abilities one item teaches: three (user's question, 2026-12-06)

The user asked what an item with four or five abilities would look like. None exists: the game's data has room for three.
- **The item table** is sysdata file 0x10, read through `item_record` (0x020CB3BC): 0x28 bytes per item, items 0..0x19B. The abilities an item teaches are three u16 slots at +0x1E/+0x20/+0x22 (0 = none), with the job of each in the bytes +0x1B..+0x1D. The next field starts at +0x24, so the record has no room for a fourth.
- **The game's own reader** `item_abilities` (0x020EFDE8) is what Item Info and the item sheet list them from. It copies exactly those three slots and loops `for (i = 0; i < 3; i++)`. The info screen's sheet has three rows (y 96, 128, 160) and nothing below them.
- **Count over the whole table** (dumped from RAM in `states/s_shop.dst`, all 412 records): 112 items teach nothing, 105 teach one, 140 two, 55 three. No item teaches more than three. Items 15-18, 20, 21, 27 and 30 are among the 55 that teach three.
- So the pictures with three rows (a three-ability weapon and Sell with a three-ability sword, Deck size, `#t66` pairs 1 and 4) already show the most there can be.
- Both functions are in `docs/symbols.tsv`.

## Found on the way

- In DeSmuME the shop list now runs at half rate (the overlay is up, as in Change Equipment, ticket 50); melonDS ran ticket 50's overlay at full speed.
- The buy quantity window (A on an item) runs off the view's right edge on the Deck (its total cut by the edge); it did before this change too.

## Question for the user

- Should the item's stats (Attack, Defense, … as the stat block beside Item Info shows them) also stand beside the buy list? There is no room without sliding the list right, as Change Equipment does with its card (stat block 112 px at the left, list 249 px: 361 of the Deck's 366).

## Review (2026-12-06), round 1

The user, on the 3-ability picture (Buy, Deck size): "can we space them out a bit better". With a crop of that picture (`shots/review/t66_round1.png`, 1070x320, from the review page's AFTER half): the two cells of the first line touch each other (no gap between them), and the third cell, centred under them, touches both from below. The three read as one block.

Wanted: visible gaps between the cells, side by side and between the lines, so each ability reads as its own box. Keep them clear of the list above and of the units and the bottom bar below; check with 1, 2 and 3 abilities, on Deck and 16:9.

### Round 1 built (2026-12-06)

- `shop_draw` (`src/hook.c`): `SHOP_GAP_X` 12 px between the two boxes of a line (was 4) and `SHOP_GAP_Y` 6 px between the lines (was 1); the pair stays centred on the view (x centre ± 126), the third centred under them. First line unchanged (y `2*edge_py + 119`, under the Gil box); the second moves down 5 px and now ends 5 px above the view's bottom edge on both presets (Deck y 192-223 of 228, 16:9 y 180-211 of 216). The boxes and their source rows are as before.
- Clear of: the list above (Deck list ends y 131, rows from 155; Japan's taller list ends about y 140), the Gil box (ends y 153), the L/R hint (x 0-94; the third box starts at x 126, as before) and the B hint on the right. The units on the shop floor stay above the rows, as before.
- Blob size unchanged on the Deck and 16:9 (29760 / 29000). 4:3: behaviour unchanged (`shop_list` is never set when `wide_x` is 4096); its binary differs from before by the new constants only (+4 bytes).

Checks:
- `solo.py` on `states/s_shop.dst`, Deck and 16:9 (SCALE=5), before (HEAD) and after: Bludgeons with three (Rod), one (White Staff, Leather Knuckles) and two (Lamia Harp) abilities, Edged Weapons and Items (description box, nothing taught: unchanged), Sell with three. Europe (`states/eu/s_shop.dst`) and Japan (`states/jp/s_shop.dst`) Deck: three, one, two; clear of the list and hints.
- `vram_guard.py` silent on the shop walk (Buy, Item Info, Sell). `test_modpatch.py` passes.
- Builds in `build/t66r1/`.

Preview: http://localhost:8766/review/#t66 (six pairs: Deck three, two, one, Sell three; 16:9 three, two; pictures in `preview/t66/`).
