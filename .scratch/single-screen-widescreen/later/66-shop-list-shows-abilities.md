# 66: Shop: the highlighted item's abilities shown in the buy list

**What to build:** In the shop's buy list the player sees the highlighted item's stats, but not the abilities it teaches: for those they must open Item Info (L/R) on each item in turn. Show the highlighted item's abilities (what it teaches) in the buy list itself, beside or with the stats, and keep them current as the cursor moves, so comparing items needs no Item Info.

**Blocked by:** None. A wish from the user while playing (2026-12-06).

**Status:** in progress (2026-12-06)

- [ ] Buy list: the highlighted item's abilities readable without Item Info, updated as the cursor moves (an item with no abilities, one, and the most seen), Deck and 16:9; 4:3 unchanged
- [ ] The stats shown there now, Item Info and its jobs page (ticket 53), and the Fitting Room (ticket 54) unchanged
- [ ] The sell list given the same if it is the same screen and cheap, or a note says why not
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t66`)

## Leads

- **What the mod shows in the shop now.** `item_side` in `src/hook.c` (ticket 53): beside Item Info, in the shop's lists (`EQUIP_STEP` 0, no unit sheet), the info screen's stat block of the item, cropped (source 144,64..256,192, shown at 20,40). Find what the buy list shows outside Item Info and where the abilities are: on the info screen somewhere the mod does not crop yet, or only in the game's own Item Info panel on the gameplay screen. If the info screen has them, a second crop is the cheap way (as tickets 16, 33 and 50 did); if not, the names must be drawn from the item's data, which costs blob room.
- **What the user has liked before.** Ticket 16 round 1: abilities floating above a menu (a blue box, then names on a light tint) looked odd to the user. Ticket 50's rows (what each piece teaches, under the list in Change Equipment) and ticket 33's bazaar rows (info-screen rows at 1:1 under the list) were approved: lay this out as part of the screen, as those are.
- **Room.** The blob is nearly full (ticket 56; `patch.py` prints what is left). A crop through the existing overlay code costs little; drawing text does not.
- **Test states and walks.** `states/s_shop.dst`, `states/late/l_shop.dst` (more items, more abilities); `scripts/solo_menus.sh`'s `sbuy`, `sbuy_info`, `sbuy_info_jobs` steps.
- If the abilities can only be shown by changing the shop's layout in a way the user has not seen (the list moved, the stats moved), build the preview first and ask.
