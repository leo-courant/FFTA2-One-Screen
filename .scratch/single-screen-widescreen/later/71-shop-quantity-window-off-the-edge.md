# 71: Shop: the buy quantity window runs off the right edge

**What to build:** In a shop's buy list, the window that asks how many to buy runs off the right edge of the view on the Deck preset. Keep it whole on screen, where the unmodified game's layout would put it relative to the list.

**Blocked by:** None. Found by ticket 66's agent (2026-12-06); it was there before ticket 66. The user has not reported it.

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD ffafff2, sha1 2e74877b)

- [x] The quantity window whole and readable when buying, on Deck and 16:9, compared with the unmodified game; 4:3 unchanged
- [x] Ticket 66's ability rows and the buy list unchanged
- [x] Before-and-after pictures for the user (`scripts/review_page.py`, `#t71`)

## Leads

- Ticket 66's notes: the quantity window opens over the list. The shop's list may be slid or widened by the mod (ticket 54's Fitting Room, ticket 18's panel rules), and the window may take the list's move while being placed from the 4:3 edge, or the other way round.
- Test states and walks: `states/s_shop.dst`, `states/late/l_shop.dst`; `scripts/solo_menus.sh`'s `sbuy` steps (ticket 66 added steps there).

## Findings

- **Cause.** The quantity window is a layout object, -7..262 x 64..112 (wider than the 4:3 picture on both sides), so the
  "as wide as the 4:3 picture" rule keeps it centred, over the list (3..256, also unmoved), as the game has it. But on the
  frame it opens one of its pieces lies at x 313: its box that frame, -7..313, met the test for View Abilities' ability
  list (`ABIL_WIDE`: left end -16..2, right end 272 or more; ticket 22). From then on it was taken for that list
  (`abil_obj`, kept while drawn) and slid right by `edge_shift() - 1 + 2 * ABIL_TIGHT`: 82 px on the Deck, 91 on 16:9.
  Its total ran off the right edge. Not the list's move nor ticket 66's rows: the list never moved.
- The ability list's box when first caught is -6..289 x 32..200 (both battle walks, items and black magic), 168 high;
  the window is 48 high. Selling uses the same window and had the same fault.
- Japan's quantity window is another shape (a small box at the list's right end, 174..256) and Japan's `ABIL_WIDE`
  already asks for a list from the top edge: not affected, and its build is byte for byte the same.

## Decisions

- `ABIL_WIDE` (USA and Europe) also asks for more than half the picture's height (`b[3] - b[1] >= 96`). No new
  address, patch site or variable; 4:3 never takes the branch (`edge_shift()` is 0 there).

## Checks

- `solo.py` on `states/s_shop.dst`, before (HEAD) and after, Deck and 16:9 (SCALE=5): Buy (Dagger, no abilities;
  Rod x1 and x3, three ability rows), Sell (Potion, the same window). Only the quantity window's rows differ; the
  buy list, ticket 66's rows, the Gil box and the hints are the same pixel for pixel. After: the window where the
  game's own 4:3 picture (`PLAIN=1`) has it relative to the list, Rod and 180 at the same x.
- Europe (`states/eu/s_shop.dst`, Deck): the same fault before, fixed after. Japan (`states/jp/s_shop.dst`):
  the window whole beside the list's right end, as in its 4:3 picture; Japan build identical before and after.
- View Abilities (`states/s_battle2.dst`, the items list and its second page, the black mage's list): identical
  before and after, still compacted and slid as ticket 22 made it.
- The Fitting Room (Buy -> Fitting Room -> a unit's list, A): no quantity window there; unchanged apart from the
  category arrows' animation phase.
- `vram_guard.py` silent on a shop walk that buys and sells with the window. `test_modpatch.py` passes.
  4:3 builds. Blob +4 bytes on the Deck (30224) and 16:9.
- melonDS: not seen (no melonDS state in a shop whose Buy works, as ticket 66). The change is a test on a box the
  mod already measures; no new address.
- New walk step in `scripts/solo_menus.sh`: `sbuy_qty` (three Rods, the window up).

## Preview

http://localhost:8766/review/#t71 (Deck before/after, the game's 4:3 picture beside the fix, no-ability item,
selling, 16:9, Europe, View Abilities unchanged). Pictures in `preview/t71/`.
