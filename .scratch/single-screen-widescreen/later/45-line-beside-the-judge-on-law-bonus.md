# 45: Thin vertical line beside the judge on the Law Bonus panel

**What to build:** On the Law Bonus panel after a battle, a thin straight vertical line runs down just right of the judge's circle, at Deck size in melonDS on the Deck. Remove it.

**Blocked by:** None. Found by the user while playing (2026-12-05, Deck, release build of 2026-12-04).

**Status:** done, approved by the user (2026-12-06). Was: built (2026-12-05), waiting for the user's look on the Deck

- [x] No line beside the judge on Law Bonus, Deck size; 16:9 checked; 4:3: the line was there too and is gone (see "4:3" below)

Where: `shots/deck/20261205002359_1.jpg` (Steam screenshot, 1280x800): red-brown line at x about 370, y about 120 to 265, from above the panel to below it.

## Leads

- Ticket 43 found the same kind of line inside speech bubbles: a crack between two pieces of a window, from rounding under the Deck squeeze; `ortho_whole` fixed it only for the 2D projection with its origin top left, not the sprites' centred projection. The Law Bonus panel may be drawn through the sprite queue (ticket 39: the law bar is), so the crack may be the same thing on that path.
- Ticket 42 (banner gone after the judge leaves) and 35 (judge missing) worked on the same moment.

## Findings and fix (2026-12-05)

**What the line is:** not a crack (the lead from ticket 43) but a sliver of the wrong art. The judge's circle is the star circle's picture drawn mirrored (`layout_piece_draw` 0x020b0734, polygon 41x42 game pixels, which is why the line runs above and below the bar). For a mirrored piece the game shifts both ends of the texture range half a texel back (`sub #0x800` on the 20.12 texcoords): u runs 86.5 to 45.5 instead of 87 to 46. That is right for the DS's own one sample per pixel. melonDS at a raised internal resolution takes several samples per DS pixel, and the last ones before the circle's right edge land in u 45.5..46, texel 45: a column of the neighbouring art in the texture, stretched down the polygon's full height. Found with `gxtrace` on a DeSmuME state of battle 2's Law Bonus: the polygon's right edge (x 74.24 of 256) is where the line is (x 370 of 1280).

**Not the mod's squeeze:** the 4:3 build shows the same line in melonDS at 1280x800, so the plain game has it too at a raised resolution. The fix therefore applies to every preset.

**Fix:** four instruction words in `layout_piece_draw` (`patch.py`, `layout_hflip_u_near` 0x020b0828 / `_near2` 0x020b0840, `layout_vflip_v_near` 0x020b0864 / `_near2` 0x020b0874; Europe +8): the near end of a mirrored range (where the range runs to) is no longer shifted (`sub #0`). The far end keeps the game's half texel, which stays inside the art. A first version also moved the far end (to 1/16 texel inside) and gave the same picture in melonDS, but changed more at 1x; the near end alone is enough. Each put is one instruction: a 36-byte put of the whole flip block failed `check_no_game_bytes` (it carried the game's own instructions). No code in the blob: room unchanged (32712 of 32768 at HEAD).

**4:3 and 1x:** a mirrored piece drawn at its art's size samples the same texels at the DS's resolution as before. A mirrored piece drawn scaled does not: the right end of the place-name tab on the world map's info screen (8 texels drawn 7 pixels wide) moves one step of its curve by one pixel at 1x. Its left end and the right are then one pixel less symmetric at rows 127-130 than before. No range inside the art can keep the game's 1x picks for a scaled piece, so this is the cost of the fix.

**Checks:**
- melonDS, from a state on battle 2's Law Bonus (made from `states/m_battle2.ml1` with `POKE=0212D7F6=810`, `Down:0.5 Down:0.5 x:1 x:2 x:2 x:2 x:2` and `SAVE`; the rig's timing varies, so it may land a screen early or late): Deck 1280x800, 16:9 1920x1080 and 4:3 1280x800, line gone; the whole panel otherwise the same (differences only in the clouds, the judge and the star, which animate).
- `solo_menus.sh` with `RAW=1` (DS resolution, 4:3 build) old vs new: 91 of 97 identical; the 6 others are the tab end above. Deck `solo_menus.sh`: 90 of 97 identical; the tab end, and in `late_auction_area` one mirrored bar border whose bands sample a neighbouring row (sub-pixel, nothing appears or vanishes).
- Europe build made (same words at +8, original bytes checked by the build). `make_patcher.py` (both versions, all presets) passes its game-bytes check; `test_modpatch.py` all passed.
