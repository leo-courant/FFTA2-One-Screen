# 54: Fitting Room: the unit card covers the item list, and the portrait pokes out under it

**What to build:** Two faults in the shop's Fitting Room, both from ticket 50's card:
1. In the Fitting Room's item list the card (with the change column, 124 game px wide) is drawn at the left over the list's item names; the list does not slide right as it does in Change Equipment. Lay it out as in Change Equipment's item list (list slid, card beside it), or keep the card out of this screen.
2. In the Fitting Room's unit picker the card is drawn, but the top of the unit's portrait still shows under it (a tall portrait's ears, x about 210-330, y 700-800 on 1280x800): the portrait is not put far enough away, or not at all.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** ready-for-agent

- [ ] Item list: card and list don't overlap (or no card), Deck and 16:9
- [ ] Unit picker: nothing of the portrait shows, with a tall-eared unit too
- [ ] The card's EXP and HP bars end cleanly at its right edge if that is cheap (cut mid-way now, noted in ticket 50)

Where: `shots/deck/20261205180158_1.jpg` (item list, card over the names), `..180221` (unit picker, ears under the card). Deck build of fe8fbfb (sha1 a415ad44).

## Leads

- Ticket 50: "The Fitting Room's unit picker is the party list: the card shows there too." The item list's card means `JOBS_LIST`'s word is 1 there too (Change Equipment's item step), but the list is another object, so `EQ_SHIFT`'s slide misses it. The shop's own buy list (no units on screen) has no card (checked on the Deck build).
- The portrait is put away by moving the root object (-2..126 from y 144) 120 below the view; the battle showed "a tall portrait's ears showing under it" (ticket 50), so a tall portrait's pieces start higher than that test.
- `solo_menus.sh`'s `sfitting` step reaches the unit picker from `s_worldmap.dst`. The Fitting Room did not open from `late/l_shop.dst` (ticket 50).
