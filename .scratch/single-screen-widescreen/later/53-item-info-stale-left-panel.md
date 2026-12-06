# 53: A stale, cut-off panel at the left in Item Info and Set Abilities

**What to build:** In Change Equipment with Item Info up (L/R), a panel sits at the left of the view, x about 70-460, y 140-588 on the Deck's 1280x800: it shows a piece of equipment and an ability list, cut straight off at its left edge (no frame or name), and it does not follow the selection: with a different item highlighted in Item Info it still shows the earlier piece. The same panel, unchanged, stays on screen into Set Abilities. Either show it properly and keep it current, or remove it; the user leans to removing it.

**Blocked by:** None. Found by the user while playing (2026-12-05). The panel is most likely ticket 14's Item Info stats panel (the info screen's left column, 128 px, top left, shown while `ITEM_PANEL`), which ticket 32 kept out of Set Abilities; here it is cut, stale, and back in Set Abilities.

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), on the Deck (HEAD 92118c3; sha1 8afd1876; save backed up as `.sav.bak-t53`), waiting for the user's look. Preview: http://localhost:8765/t53/ (`preview/t53/`)

- [x] No stale panel in Item Info (Change Equipment's both steps) or in Set Abilities, Deck and 16:9
- [x] Ticket 50's card and rows still right when Item Info is closed again

Where: `shots/deck/20261205174647_1.jpg` (Item Info, a weapon highlighted, the panel still shows the unit's body armour), `..174724` (Set Abilities choosing a reaction ability, same panel in the same place). Deck build of fe8fbfb (sha1 a415ad44).

## Leads

- Ticket 32: `ITEM_PANEL` is slot 26 of the resource table (the item sheet, file 0x1F), not an Item Info flag; Set Abilities loads file 0x1F as its second sheet. Its fix may not hold when Set Abilities is entered after Item Info (slot 26 still filled), or ticket 50's changes to Change Equipment may have changed what the panel crops and when it redraws (the panel shows the unit's equipment, not the highlighted item).
- The user's choice if it can't be made right: remove it (ticket 50's card and rows already give the unit's stats and the item's abilities outside Item Info).

- `late/l_setabil.dst` on the Deck build shows no such panel (`solo.py`, Set Abilities at the start), so it comes from getting there through Change Equipment and Item Info: something drawn (an `ov_quad` crop, or a put-away object not restored) is kept after its step is left. Reproduce from `s_party.dst` / `late/l_unitmenu.dst`: Change Equipment, Item Info, change item, close, back to the unit menu, Set Abilities.
- The crop's place (left edge at game x about 20, top at y 40) matches neither the card (x 0) nor the rows (x 100, y 2): check which crop of the info screen it is.

## Findings and fix (2026-12-05)

- **Not stale, not left over: two wrong tests.** The panel was the shop's crop (the info screen's item stat block, source 144,64..256,192, shown at 20,40), drawn live from the unit sheet, whose right part there is the unit's equipment and abilities. That is why it never followed the highlighted item.
  1. *Item Info in Change Equipment.* The mod told "a unit sheet is up" from the name's tiles at columns 8..10 of the info screen's row 1. A name of about four letters ends before column 8, so the test failed and the shop's crop was used. The test states' first unit has a nine-letter name, which is why ticket 14 and 50 never saw it; the second unit of `s_party` shows it.
  2. *Set Abilities.* While the highlighted line of a set list has no abilities to show (the list's first line, or a reaction list with nothing else), the game unloads the ability sheet (slot 25) and keeps the item sheet (slot 26), with the unit sheet on the info screen: exactly what `ITEM_PANEL` takes for Item Info (ticket 32's fix covered the other lines). Seen with `s_party` → Set Abilities → the reaction slot → A.
- **A third, found on the way:** in Item Info, L flips the info screen to a second page, the jobs that can wear the item (a table as wide as the screen); L again flips back, R closes Item Info. On that page the mod showed the same crop, cut through the job names, in the shop as well (the shop always had this).
- **Fix** (`item_side` in `src/hook.c`). Beside the game's Item Info panel the mod now shows:
  - in Change Equipment and the Fitting Room (`EQUIP_STEP` 1 or 2, unit sheet up): ticket 50's card, exactly where it stands in the item list, without the rows (the game's panel shows what the item teaches). So opening Item Info no longer moves or swaps the card. This replaces ticket 14's 128 px column at x 8;
  - in the shop's lists (`EQUIP_STEP` 0, no unit sheet): the item's stat block, as before;
  - on the jobs page (`JOBS_PAGE`: layer 2's tile at row 1, column 0 is 0x3FF), and anywhere else the item sheet is loaded alone (Set Abilities): nothing. The jobs table has no room beside the panel; SELECT shows the whole info screen.
  The unit sheet is told by `UNIT_SHEET` (the frame tile, ticket 50), not by the name.
- **Set Abilities' Ability Info** (R in a set list) had the 128 px column beside it too (ticket 32's preview); it has nothing now, as this ticket asks.
- **Checks.** Deck, 16:9 and Europe builds: Item Info for a short-named unit, the jobs page and back, the list again (card and rows as before), the Fitting Room, the shop, Set Abilities' lists. All 99 `solo_menus.sh` captures, previous build against this one: only `equip_info` changed (the card's place), plus two battle captures by animation phase. `vram_guard.py` silent on the Item Info and Set Abilities walks. `solo_menus.sh` gained `buy_info_jobs`, `equip_info2`, `equip_info_jobs` and `setabil_clear`.
