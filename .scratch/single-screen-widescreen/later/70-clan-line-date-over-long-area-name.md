# 70: Region map: the clan line's date drawn over a long area name

**What to build:** On a region map whose name is long, the clan line's date (ticket 57) is drawn over the end of the area's name in the top-left corner. Keep the two apart: the name whole and readable, the date and the clan line readable.

**Blocked by:** None. Found by ticket 63's agent while capturing the zoom (2026-12-06); the user has not reported it.

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD 218783d, sha1 6a12c446). Was: built (2026-12-06), waiting for the user's look

- [x] The far-west ruins area's region map (the longest name seen) and a short-named region: the name whole, the date and the clan line readable, on Deck and 16:9; 4:3 unchanged
- [x] The map of Ivalice's clan line (ticket 57) unchanged
- [x] Before-and-after pictures for the user (`scripts/review_page.py`, `#t70`)

Where: ticket 63's test state `build/t63/cap/ruins.dst` (standing on the far-west ruins area's region map; made from `states/late/l_ivalice.dst` by moving to the Ruins and pressing A; game-derived, not in git). On the Deck's screenshots of other regions (`shots/deck/20261206192311_1.jpg`, `20261206192346_1.jpg`) the name is short and the date is not shown beside it.

## Leads

- Ticket 57 and ADR 0023 (the clan line on the map of Ivalice): where the date is placed, and whether it is placed from the view's left edge or after the name.
- If the line can't fit beside the longest names, moving it is a look the user has not seen: build the preview first and ask.

## Done (2026-12-06)

**Cause.** `clan_draw` dropped the date to a second line only when its left end passed a fixed x 60 (view pixels), which ticket 57 chose for the names it had seen. The region name is a label whose width follows its text: about 53 for the short names, 105 for the far-west ruins area, so with the late save's values the date (at x 73 on the Deck) ran over the name.

**Fix** (`src/hook.c`). The name is measured instead: `label_y` (the hook already on every label's draw, 0x0204D4A4, ticket 52) takes, while the clan line is up, the label in the top-left corner (4:3 y under 24, x under 128 after the mod's slide) and records its right end in view pixels: its x plus the game's own width of its text (`text_width`, 0x02085414; the label drawer right-aligns and centres with it). `clan_draw` drops the date when it would come within 8 pixels of that end; 60 as before if no name was seen in the last four frames. The second line is the one ticket 57 planned (ADR 0023): right-aligned under Gil, the auction's days under it. No new patch site; one new game address (`docs/symbols.tsv`, `docs/regions.tsv`: Europe 0x0208541C by `region_find.py`, Japan 0x02084700 from the same call in Japan's label drawer). ADR 0023 updated.

**Checks.**
- Measured (RAM after the run): the ruins 105, a short-named region (late and early saves) 53, Japan's short-named region 63; each the name's end in the picture.
- Pictures, before against after, pixel for pixel: identical on the Deck for a short-named region (late and early saves) and the map of Ivalice, on 16:9 for a short-named region and the map of Ivalice, on 4:3 for the ruins, Europe's and Japan's late short-named region and Japan's early one. Different only on the ruins (Deck and 16:9), where the date now takes the second line.
- melonDS (`melon_state.py states/m_ivalice.ml1`, A into a region, USA Deck build): the clan line as before, the date beside the short name.
- `test_modpatch.py` passes. The 4:3 ROM differs in bytes (the code is in the blob) but not in what it does: the label hook is patched only on the widescreen presets and the clan line never runs on 4:3.
- Not run: a melonDS look at Japan (no Japan melonDS state on the world map); the new call reads only what the game's own drawer reads, and Japan's DeSmuME run measures right. No region with a long name in Europe or Japan was captured (no state for one; ticket 63's ruins state is USA).

**For the user to look at** (http://localhost:8766/review/#t70): the ruins area's region map on the Deck and 16:9, the date on its own line under Gil. This second line is the fallback ticket 57 planned but the user has not seen; if they would rather keep the date on the top line (for instance by shortening the gaps, or moving it elsewhere), that is a new round. Previews: `preview/t70/` (game-derived, not in git).

