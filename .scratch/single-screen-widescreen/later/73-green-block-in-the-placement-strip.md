# 73: Unit placement: a green block over the first unit in the strip

**What to build:** Before a battle, while choosing and placing units, the strip of unit figures at the bottom of the screen shows a solid bright green block (with a curved edge) in place of the first figure, left of the leader. Make the strip look as in the unmodified game.

**Blocked by:** None. Reported by the user while playing (2026-12-12; screenshots of 2026-12-10).

**Status:** in progress (2026-12-12)

- [ ] The placement strip as in the unmodified game on Deck and 16:9, while choosing units and while placing them, with the cursor on several units; 4:3 unchanged
- [ ] `scripts/vram_guard.py` on a placement state silent (or the clash explained and fixed)
- [ ] Checked in melonDS
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t73`)

Where (Game Mode, 1280x800, build 33c8d9a, the same as HEAD):

- `shots/deck/20261210154312_1.jpg`: choosing units (2 of 6 chosen). The strip is at the bottom middle (x 510-850, y 640-800), the cursor arrow over its first slot at x 570, y 630. The first slot (x 515-625, y 645-760) is a flat green block; below it at y 760-790 a few stray coloured pixels of a figure. Then the leader, a crossed-swords mark, and a second unit.
- `shots/deck/20261210154331_1.jpg`: placing units (6 of 6), the button hints up on both sides. The same green block in the same place; the cursor arrow is now over a later slot (x 735), so the block does not follow the cursor.
- No savestate was sent. The user's in-game save is `saves/deck/deck-2026-12-10.sav`.

## Leads

- A flat colour where a figure should be smells of video memory shared by the mod and the game (texture or palette): run `scripts/vram_guard.py` on a state at the placement screen, and look at `borrowed_vram[]` in `src/hook.c`. Test states before a battle: `states/battles/`, `states/p_battle.dst`, `states/m_battle1.ml1`, `states/late/`; check whether any stops at the placement screen.
- The strip is a sprite list scrolled under the cursor; the green block may be the slot left of the first unit drawn with another object's tiles.
