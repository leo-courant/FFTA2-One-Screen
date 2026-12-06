# 55: Try smaller portraits in battle and in dialogue

**What to build:** An experiment. The character portraits (the battle's unit panel, speech bubbles in dialogue and menus) look too large on the wide screen: at the view's scale their pixels show, and they read less like drawn portraits. Try drawing them slightly smaller (for example 3/4 or 2/3 size), keeping them attached to their panel or bubble, and show the user previews to pick a size or keep them as they are.

**Blocked by:** None. Asked for by the user while playing (2026-12-05). **Previews first**, the user decides.

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05) at 7/8, the user's choice; on the Deck (sha1 1b1ecc3d; save backed up as `.sav.bak-t55`), waiting for the user's look. Previews: http://localhost:8765/t55/ (`preview/t55/`)

- [x] Previews at Deck size of a battle unit panel and a dialogue bubble at two or three sizes, for the user (full size, 7/8, 3/4; melonDS at 8x)
- [x] If one is chosen: built for the battle info cards and the speech bubbles (with their text and portraits), Deck and 16:9; 4:3 unchanged. The clan menus' unit cards stay full size (see below)
- [ ] Nothing it is attached to (name, HP/MP box, bubble) overlaps or comes loose

Where: `shots/deck/20261205175136_1.jpg` (battle, portrait bottom left, cut by the view's edge), `..180515` (pub, the speaker's portrait at the right of the bubble).

## Leads

- Scaling down a pixel-art picture by a non-whole factor makes it uneven (dropped rows and columns) at DS resolution; at melonDS's raised internal resolution it is smoother. Check what the Deck (melonDS, its scale setting) actually shows, not only `solo.py`.
- Portraits are layout objects drawn through `layout_piece_draw` (0x020b0734); the mod already scales pieces there (`layout_piece`, ticket 12), which is the likely place.

## Findings (2026-12-05)

**Scope, from the user while this was built:** the pixels must not be distorted, and the speech bubbles and the battle info cards (name, HP/MP) shrink by the same amount as the portraits. So a card or a bubble shrinks as one unit, with its text and its portrait.

**The lead above was wrong:** portraits are not layout pieces. `portrait_draw` (0x020A49D4) draws them tile by tile (8/16/32 px tiles on an 8 px grid) through `portrait_tile_draw` (0x020A42D0), from an origin at the portrait's bottom corner on its panel's side. Callers: the speech window (via 0x02099EC0), and two callbacks (0x020DD5B8, the battle card's; 0x020FCD88, not looked at). Both functions are in `docs/symbols.tsv`.

**How it is built** (`rect_zoom` in `src/hook.c`): a scale about a screen anchor, sent to the 3D hardware in front of the game's own matrix commands (translate to the anchor, scale, translate back). Nothing is resized piece by piece.
- Battle info card: a root layout object. The commands go in at `layout_obj_begin`, before the object's own translate; the object's matrix is read back by the game with the scale in it, so its children, its numbers and its portrait (drawn with that matrix) follow. Told by its size (128 x 46, slid to a screen edge; the pub's Gil box, lower, is left alone).
- Speech bubble: `window_draw_with` pushes the matrix, zooms, draws the window (frame and portrait), pops.
- Text lines on either: `text_line_x` finds the line's rectangle as before; when that rectangle was zoomed (`zoom_mask`) the same commands go in before the line's translate.
- Anchor: the rectangle's bottom, at the screen edge the mod slid it to (its middle if it stayed where it was).

**Which sizes are clean:** the position matrix has no fractions of a pixel (a translate under a scale is cut to a whole pixel) while sizes scale exactly. So pieces only meet when the factor times their spacing is whole: multiples of 1/8 for the portrait's 8 px grid. 6/7 (which would make an art pixel exactly 3 screen pixels on the Deck) shows thin seams between portrait tiles; **7/8 and 3/4 are seam-free** in melonDS at 8x. At 3/4 the small text (the card's name) is a little soft; at 7/8 it is crisp.

**`solo.py` cannot judge this:** at the DS's resolution scaled text loses rows and columns and reads as broken. Use `melon_state.py` (`states/m_battle1.ml1`, `states/m_story.ml1`); output must go under the repo (`shots/`), the rig cannot write to the session's scratch folder.

**Blob room:** with the zoom on the blob is 32756 of 32768 bytes. Anything more (below) needs room freed first.

**Build a size:** `scripts/patch.py rom/ffta2.nds OUT.nds --display deck --define ZOOM_K=3584` (7/8; 3072 = 3/4).

## Built at 7/8 (2026-12-05)

The user chose 7/8. `patch.py` sets `ZOOM_K=3584` for every widescreen view (Deck, 16:9, custom sizes) and 4096 for 4:3; `--define ZOOM_K=4096` switches it off, and that build is byte-identical to the one before the ticket.

**What counts as a battle info card:** a root layout object the mod slid to a screen edge, in battle (`in_battle`), from y 140 down, 40 or more high, 132 or less wide. Each condition is there for something the menu walk caught shrinking by mistake: the world map's globe and the pub's Gil box (not in battle), the results' three EXP panels (higher up), the Gil box of a menu opened in battle (lower than 40).

**The clan menus' unit cards stay full size.** The same card in Change Equipment and Jobs is an object that also holds the pointer over the unit, so zooming it moved the pointer.

Checks:
- `solo_menus.sh` (Deck), zoom off against on, 98 screens: the battle cards (one, and the two of the forecast and of `bq3`), the placement card, and the bubbles of the pub, the shop, the auction and the quest scenes change; `equip`, `equip_list`, `jobs2`, `jobs_ov`, `lawintro` and `privpick` differ only in animation timing (the pointer's bob, clouds). Pictures: `shots/t55/walk_off`, `walk_on`, `walk_fix` (the battle walk on the final build).
- melonDS at 8x, final Deck build: `shots/t55/final/` (battle card, story bubble); 16:9 at 1920x1080: `shots/t55/16x9/`. No seams, text legible.
- Europe builds; `test_modpatch.py` passes.
- Blob: 32756 of 32768 bytes on the Deck preset.

## Left open

- Portraits outside a battle card or bubble are full size: the clan menus' unit cards, and whatever the third caller of `portrait_draw` (0x020FCD88) draws.
- A bubble under its speaker shrinks toward its bottom, away from the speaker; not looked at in a scene.
- The mist maps cut holes for the windows at their full size (`mist_holes`); the zoomed bubble is a little smaller than its hole.
- The forecast's two cards were only seen at the DS's resolution (`solo.py`), where zoomed text reads badly; no melonDS state has them.
