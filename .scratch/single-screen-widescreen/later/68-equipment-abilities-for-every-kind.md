# 68: Change Equipment: the abilities shown for every kind of equipment, not only weapons

**What to build:** In Change Equipment, ticket 50 shows what the highlighted piece teaches (its ability rows, with progress) beside the list. The user sees them for weapons but not for every other kind: a hat that teaches abilities shows none. Show the rows for every kind of equipment (weapons, shields, helms, armour, accessories), in both steps (the unit's pieces and the item list), the way weapons show them now.

**Blocked by:** None. Found by the user while playing (2026-12-06, 19:22).

**Status:** in progress (2026-12-06)

- [ ] The highlighted piece's ability rows shown for each kind (a weapon, a shield, a helm, a body armour, an accessory), in the unit's pieces and in the item list, on Deck and 16:9; 4:3 unchanged
- [ ] A piece that teaches nothing still shows the card alone; one with one, two and three abilities shows that many rows
- [ ] Weapons unchanged; Item Info (`item_side`), the Fitting Room (ticket 54) and the shop (ticket 66) unchanged
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t68`)

Where: `shots/deck/20261206192200_1.jpg` (Game Mode, 1280x800, the Deck's build was HEAD 4c3e019 at the time, sha1 21ae4ec1). Change Equipment's item list, the Helms category (fourth icon of the category bar lit), a Black Mage unit.

- The card stands at the left (x 0-435, y 75-735), with the change column (+2 beside Defense, +5 beside Resistance).
- The list panel spans about x 455-1240, y 140-455, three rows; the first row (a hat, held 3, equipped 2) is highlighted.
- Under the list (y 460-800) only the units stand: no ability cells where ticket 50 puts them for a weapon.
- The user says the hat teaches abilities, and weapons do show theirs.

## Leads

- Ticket 50's rule for a filled row: the info screen's layer 3 has a tile at row 11/15/19, column 19 (the ability's name). The info screen's item sheet may lay out armour differently from weapons (a different stat line, the abilities panel at other rows), so the test finds nothing. Compare the info screen (`PLAIN=1`, or the sub engine's tile map) for a weapon and for a helm at the same step.
- The code is in `src/hook.c` after "Change Equipment (ticket 50)" (`EQUIP_STEP`, `eq_panel`, the row crops). `JOBS_LIST` word: 2 for the unit's pieces, 1 for the item list.
- Test states: `states/s_party.dst` and `states/late/l_unitmenu.dst` (ticket 50's checks list the walks to Change Equipment). The late save is more likely to hold armour that teaches abilities; if no test save has one, give the unit one by memory poke for the capture and say so in the ticket.
