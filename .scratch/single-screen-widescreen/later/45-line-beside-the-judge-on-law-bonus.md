# 45: Thin vertical line beside the judge on the Law Bonus panel

**What to build:** On the Law Bonus panel after a battle, a thin straight vertical line runs down just right of the judge's circle, at Deck size in melonDS on the Deck. Remove it.

**Blocked by:** None. Found by the user while playing (2026-12-05, Deck, release build of 2026-12-04).

**Status:** ready-for-agent

- [ ] No line beside the judge on Law Bonus, Deck size; 16:9 checked; 4:3 unchanged

Where: `shots/deck/20261205002359_1.jpg` (Steam screenshot, 1280x800): red-brown line at x about 370, y about 120 to 265, from above the panel to below it.

## Leads

- Ticket 43 found the same kind of line inside speech bubbles: a crack between two pieces of a window, from rounding under the Deck squeeze; `ortho_whole` fixed it only for the 2D projection with its origin top left, not the sprites' centred projection. The Law Bonus panel may be drawn through the sprite queue (ticket 39: the law bar is), so the crack may be the same thing on that path.
- Ticket 42 (banner gone after the judge leaves) and 35 (judge missing) worked on the same moment.
