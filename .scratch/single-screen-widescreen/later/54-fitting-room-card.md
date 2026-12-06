# 54: Fitting Room: the unit card covers the item list, and the portrait pokes out under it

**What to build:** Two faults in the shop's Fitting Room, both from ticket 50's card:
1. In the Fitting Room's item list the card (with the change column, 124 game px wide) is drawn at the left over the list's item names; the list does not slide right as it does in Change Equipment. Lay it out as in Change Equipment's item list (list slid, card beside it), or keep the card out of this screen.
2. In the Fitting Room's unit picker the card is drawn, but the top of the unit's portrait still shows under it (a tall portrait's ears, x about 210-330, y 700-800 on 1280x800): the portrait is not put far enough away, or not at all.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), waiting for the user's look on the Deck

- [x] Item list: card and list don't overlap (or no card), Deck and 16:9 (on the Deck the card lies on the list's empty left rim, 11 px; see Built)
- [x] Unit picker: nothing of the portrait shows, with a tall-eared unit too
- [ ] The card's EXP and HP bars end cleanly at its right edge if that is cheap (cut mid-way now, noted in ticket 50): not done, not cheap (see Built)

Where: `shots/deck/20261205180158_1.jpg` (item list, card over the names), `..180221` (unit picker, ears under the card). Deck build of fe8fbfb (sha1 a415ad44).

## Leads

- Ticket 50: "The Fitting Room's unit picker is the party list: the card shows there too." The item list's card means `JOBS_LIST`'s word is 1 there too (Change Equipment's item step), but the list is another object, so `EQ_SHIFT`'s slide misses it. The shop's own buy list (no units on screen) has no card (checked on the Deck build).
- The portrait is put away by moving the root object (-2..126 from y 144) 120 below the view; the battle showed "a tall portrait's ears showing under it" (ticket 50), so a tall portrait's pieces start higher than that test.
- `solo_menus.sh`'s `sfitting` step reaches the unit picker from `s_worldmap.dst`. The Fitting Room did not open from `late/l_shop.dst` (ticket 50).

## Built (2026-12-05)

Preview: http://localhost:8765/t54/ (`preview/t54/index.html`), before and after.

- **Why the list did not slide.** The Fitting Room's item list is not Change Equipment's: with its price column it is a root object 3..256 x 22..114 (Change Equipment's: 16..241 x 22..112), so `layout_obj_begin`'s test for the list (left edge 8..31) missed it. The card, the rows and the put-away description box (3..253 from y 115, as in Change Equipment) already worked. The test now takes a left edge of 0..31.
- **Where it goes.** 253 px of list and 124 of card are 377: 11 more than the Deck view (366), 7 less than 16:9's (384). The list slides `EQ_SHIFT` (59) but never past the view's right edge: 55 on the Deck, where the card lies on the list's left rim (11 px of frame; the item icons start 1 px right of the card), 59 on 16:9, clear of the card.
- **The rows.** The Fitting Room has a Total bar under the list's right half (136..265 x 106..119, pushed down by the view's edge), where Change Equipment's second row cell goes. The rows start under it there: y `2 * edge_py + 122`, 34 apart (158 and 192 on the Deck, 146 and 180 on 16:9; the third cell ends 4 px above the view's bottom edge on both). `eq_fit` (set where the list is recognised: its left edge under 8) tells the two lists apart.
- **The ears.** The portrait was put away (120 below the view), but a tall portrait reaches about 80 px above the box of its own pieces (-2..126 from y 144): the ears came back into the view's last 28 rows. Put-away objects now go 200 below. This was the same in the party list, the unit menu and Change Equipment's first step (seen with the third unit of `s_party.dst`), fixed with it.
- **The bars' ends** are left: the card is a straight crop of the info screen, whose bars run on past x 96; a clean end means drawing a cap over each, and the blob has no room to spare for it (ticket 56).
- **Room.** The blob was full (ticket 56). `glow_affine` is Thumb now (it runs once per glow effect; no 64-bit multiplication), about 100 bytes freed; the fix takes 36. Ticket 52, committed while this was being tested, freed more (`ov_step`, `ov_row`, `layer_draw`). With both: Deck blob 32468 of 32768.

Checked with `solo.py` from `s_worldmap.dst` (the shop walk of `solo_menus.sh`, on to the Fitting Room): the picker on every unit, the unit's pieces, the item list on four items (three, one and two abilities), another category, Item Info; the 16:9 build; Europe (`states/eu/s_worldmap.dst`); Change Equipment, the party list and the unit menu with the tall-eared unit from `s_party.dst` (layout as before, ears gone). `solo_menus.sh` on the build before and after: nothing changed apart from animation phase (the walk now ends with `sfitting_list`). `late/l_bazaar_list3.dst` (stops in the mod's code) runs the same. `test_modpatch.py` passes with a fresh patcher. The tests ran on this ticket's change alone; after ticket 52's commit landed underneath, the Fitting Room walk was run again on the two together: same pictures apart from animation phase.

Not looked at here: Item Info in the Fitting Room shows a stale panel at the left (ticket 53).

On the Deck (2026-12-05): the Deck's ROM is the deck build of 6f5c5fc (sha1 b89d14d2), put there at 22:58 by another session's send; it holds this fix.
