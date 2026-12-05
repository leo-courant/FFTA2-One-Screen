# 50: Unit sheet shown by itself in the clan menus

**What to build:** In the clan menus (party list, unit menu, Change Equipment), the info screen's unit sheet (name, job, level, stats, equipment, the abilities each piece teaches and their progress) should be on screen together with the menu while a unit is selected, without pressing SELECT. Otherwise the player has to open each piece of equipment to find out which ability it teaches or what was learned.

**Blocked by:** None. Found by the user while playing (2026-12-05). This changes ticket 10's decision for kind A (SELECT overlay, ticket 14) into the automatic treatment ticket 16 gave Change Jobs. **Confirm the layout with the user before building** (preview first): the menu and the sheet don't both fit side by side at full size (Deck view 366 game pixels wide, each is up to 256).

**Status:** ready-for-agent (design first)

- [ ] A layout agreed with the user (which part of the sheet, where, at what size)
- [ ] Shown automatically in the party list, unit menu and Change Equipment, following the selected unit and item; SELECT still gives the whole sheet
- [ ] Never more than one layer of panels (ticket 16's rule)
- [ ] The sheet's stat numbers all show (see below)

Where: `shots/deck/20261205002949_1.jpg` (item list), `..2951` (unit's equipment), `..2954` (the SELECT sheet).

Also seen in `..2954`, the SELECT sheet: most stat numbers are missing (Move, Jump, Evasion, Speed, Defense, Magick; only Attack 19 and Resistance 5 show), and the sheet is cut straight off at x about 1088. Check whether that is the overlay's redraw losing them (ADR 0005) and fix it here.

## Leads

- ADR 0005 (info screen overlay redrawn into a borrowed texture), ticket 14, ticket 16 (`JOBS_LIST` trigger at 0x021326D4: 2 and 1 in Change Equipment's two steps).
