# 68: Change Equipment: the abilities shown for every kind of equipment, not only weapons

**What to build:** In Change Equipment, ticket 50 shows what the highlighted piece teaches (its ability rows, with progress) beside the list. The user sees them for weapons but not for every other kind: a hat that teaches abilities shows none. Show the rows for every kind of equipment (weapons, shields, helms, armour, accessories), in both steps (the unit's pieces and the item list), the way weapons show them now.

**Blocked by:** None. Found by the user while playing (2026-12-06, 19:22).

**Status:** done, approved by the user (2026-12-06). Was: checked (2026-12-06), no change needed (the hat teaches nothing; every kind already shows its rows), waiting for the user's look

- [x] The highlighted piece's ability rows shown for each kind (a weapon, a shield, a helm, a body armour, an accessory), in the unit's pieces and in the item list, on Deck and 16:9; 4:3 unchanged (already so: no code changed)
- [x] A piece that teaches nothing still shows the card alone; one with one, two and three abilities shows that many rows
- [x] Weapons unchanged; Item Info (`item_side`), the Fitting Room (ticket 54) and the shop (ticket 66) unchanged (no code changed)
- [x] Pictures for the user (`scripts/review_page.py`, `#t68`): not before and after, since nothing changed. They show each kind beside each other, with the words on each side

Where: `shots/deck/20261206192200_1.jpg` (Game Mode, 1280x800, the Deck's build was HEAD 4c3e019 at the time, sha1 21ae4ec1). Change Equipment's item list, the Helms category (fourth icon of the category bar lit), a Black Mage unit.

- The card stands at the left (x 0-435, y 75-735), with the change column (+2 beside Defense, +5 beside Resistance).
- The list panel spans about x 455-1240, y 140-455, three rows; the first row (a hat, held 3, equipped 2) is highlighted.
- Under the list (y 460-800) only the units stand: no ability cells where ticket 50 puts them for a weapon.
- The user says the hat teaches abilities, and weapons do show theirs.

## Leads

- Ticket 50's rule for a filled row: the info screen's layer 3 has a tile at row 11/15/19, column 19 (the ability's name). The info screen's item sheet may lay out armour differently from weapons (a different stat line, the abilities panel at other rows), so the test finds nothing. Compare the info screen (`PLAIN=1`, or the sub engine's tile map) for a weapon and for a helm at the same step.
- The code is in `src/hook.c` after "Change Equipment (ticket 50)" (`EQUIP_STEP`, `eq_panel`, the row crops). `JOBS_LIST` word: 2 for the unit's pieces, 1 for the item list.
- Test states: `states/s_party.dst` and `states/late/l_unitmenu.dst` (ticket 50's checks list the walks to Change Equipment). The late save is more likely to hold armour that teaches abilities; if no test save has one, give the unit one by memory poke for the capture and say so in the ticket.

## Findings (2026-12-06)

**No fault in the mod: the hat in the screenshot teaches nothing.** No code was changed.

- **The hat.** Its Defense +2 and Resistance +5 match the first hat in the item table: record 313, item type 0x1D, ability slots +0x1E/+0x20/+0x22 all 0. The game's own Item Info (R on the hat in the item list, early save `s_party.dst`) shows an empty abilities box, and so does the info screen's item sheet in both steps (`PLAIN=1`). `item_abilities` (0x020EFDE8) makes one entry per non-zero slot and does not check the unit or its race, so the Black Mage in the screenshot gets the same result. The other two helms in the screenshot: one teaches nothing (its Item Info, late save); the third was not looked at.
- **Every kind already shows its rows.** The info screen lays out the abilities panel the same way for every kind (rows 11/15/19, the name at column 19), so ticket 50's test holds for all of them. Current build (HEAD 34ff914), `solo.py`, late save `late/l_unitmenu.dst`:
  - helms: none (card alone) and two, in the item list and worn in the unit's pieces;
  - armour: none, two, three (one mastered), and the three worn in the unit's pieces;
  - accessories: none, and two in the item list and worn;
  - shield (early save): three in the item list and in the unit's pieces;
  - 16:9 build: a helm in both steps, armour with three.
- **How much of each kind teaches** (item table, sysdata file 0x10, read from RAM through the pointers at 0x020CAEF4/0x020CAEF8, slot 0x10): weapons teach nearly always. Armour kinds teach about half the time (hats 0x1D: 5 of 11; shields 0x1A: 4 of 12; type 0x1B: none of 9). So the card alone is common for armour, and it is correct there.
- Found on the way: in the late save, switching the item list to Accessories from the helm slot and pressing A puts the accessory in that slot. This is the game's own behaviour, and the mod shows its rows there too.

Checks: `solo.py` of HEAD on Deck and 16:9 (pictures above). `PLAIN=1` captures of the info screen for each helm, armour and shield in the late save's lists, and for each of the early save's pieces. Since no code changed, the Fitting Room, the shop, Item Info, 4:3, Europe and Japan are as they were.

Preview: http://localhost:8766/review/#t68 (`preview/t68/`; the pairs are labelled by what they compare, not BEFORE/AFTER).

**For the user:** if a different piece showed no rows (not this hat), a screenshot with Item Info (R) open on it would tell whether the game itself lists abilities for it.
