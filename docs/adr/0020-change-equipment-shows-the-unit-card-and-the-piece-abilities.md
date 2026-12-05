# Change Equipment, the party list and the unit menu show the unit card (and Change Equipment the piece's abilities)

In Change Equipment the gameplay screen has only lists: the unit's pieces, then the items of one kind. What you need in order to choose is on the info screen: the unit's stats (in the first step only the highlighted piece's own bonuses, in the item list the stats with the change the item makes) and the abilities the piece teaches, one row per job, with the progress or the mastered star. Playing on the Deck, the user found the menu unusable without pressing SELECT for every piece (ticket 50), and asked for all of it on the one screen. That changes ticket 10's decision for this menu from the SELECT overlay to the automatic treatment ticket 16 gave Change Jobs.

The whole unit sheet (256 px) does not fit beside the lists on a 366 px view, so the mod shows two crops of the overlay texture (ADR 0005), at 1:1 and translucent as the overlay is:

- **The card**: the info screen's left column (number, name, job, level and EXP, HP/MP, the eight stats; in the item list with the change column, 124 px wide), at the view's left edge, in the portrait's place. The portrait goes below the view; its name, level, HP and MP are on the card.
- **The ability rows**: the abilities panel's filled rows (114x32 each), which the info screen's layer 3 tells by the ability name's tile. With the unit's pieces they stand above the units, one under another; in the item list two to a line under the list, in the place of the description box, which goes below the view. The list slides 59 px right to clear the card. The rows are opaque (the user's review: see-through they were hard to read over the units); the card stays see-through.
- **Messages**: a message window that shades the picture behind it (the one when another unit holds the item) stays in the centre, where the game puts it; the card and the rows step away while it is up, so it is the only thing on the shade. The shade itself, 256x192 at 0,0 in `window_frame_draw`, is widened to the whole view by `patch.py` (it ended at the old 4:3 picture: a dark square), for every window that uses it.

The user picked this from mock-ups of five options per screen (ticket 50): the card keeps the unit's numbers in one place through the menu, and nothing is drawn on top of a game panel. After the first build the user asked for the message to be centred, without the dark square, and for opaque rows.

**When.** The word at 0x021326D4 is 2 while the pieces are browsed and 1 in the item list (3 is Change Jobs). Not while Item Info is up (its own stats panel stays), and widescreen only.

**The party list and the unit menu** (and Sort Units, and the Fitting Room's unit picker) get the card alone, the same crop as the first step, at the left in the portrait's place; the portrait goes below the view and the unit menu's help box, the only full-width window there, slides 41 px right to clear the card. The user asked for it after the first build. No RAM word tells these screens apart (the word above is 0); the info screen does: its layer 2 holds the unit sheet's frame (tile 0x14A at row 1, column 0) in every unit sheet and in no other screen tried. Set Abilities also has the sheet and keeps its own layout (told by its ability sheet), and so does battle, whose unit menu shows the same sheet.

**The shop's Fitting Room** is the same three screens (ticket 54): its unit picker is the party list, and its two steps raise the same word. Its item list has a price column and is 253 px wide, so beside the 124 px card it does not fit the Deck view (366): there it slides only as far as the view's right edge, and the card lies on the 11 px of the list's empty left rim. Its Total bar sits under the list's right half, so the ability rows start under that bar.

Put-away objects go 200 px below the view: a tall portrait reaches about 80 px above the box of its own pieces, and at 120 the ears showed at the bottom of the view.

## Consequences

- The item's type and flavour text (the description box) are not shown in the item list; Item Info (L/R) and SELECT still give the item.
- The portrait is not shown in Change Equipment.
- On the Deck the Fitting Room's item list has the card over its left rim (no text or icon under it).
- On 16:9 (216 px tall) the item list's card overlaps the category bar's rim by one row and the hint's top by two.
- The portrait is not shown in the party list and the unit menu either; its name, level, HP and MP are on the card.
- DeSmuME runs the game at half rate while the overlay is up (melonDS does not): test walks there need longer waits after entering these menus.
