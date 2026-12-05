# 51: Title screen shows both screens' art as one picture

**What to build:** On the title screen the mod shows only one screen's background art (mirrored out to the sides, ticket 12). The user wants the art of both DS screens, top and bottom, joined into one picture on the one screen, with the sides extended to fill the wide view, and the game's logo kept on top of it as now. The menu and the copyright line stay readable over it.

**Blocked by:** None. Found by the user while playing (2026-12-05). **Preview first and confirm the look with the user** before building.

**Status:** done (2026-12-05; ADR 0021)

- [x] Both screens' title art on the one screen, one picture, no seam between them
- [x] The sides filled (no black, no visible mirroring), in a way fit for publishing (no game art in git): filled by mirroring, which the user chose over AI-extended sides knowing the mirror shows; nothing but code in the patch
- [x] Logo, menu and copyright line in place on Deck, 16:9; 4:3 unchanged
- [x] The difficulty menu, which uses the same background (ticket 12), checked

Where: `shots/deck/20261205174553_1.jpg` (Game Mode, 1280x800), the title with the menu up.

## Leads

- Ticket 12: the title background is one layout object with one 256x192 piece, stretched by `layout_piece` and mirrored at its edges; the menu and copyright line don't slide (`layout_obj_begin`'s centring rule). Test state `states/t_title.dst`.
- Two screens' art stacked is 256x384: fitted to the Deck view's 228 rows it is about 152 wide, so most of the width is new edge. ADR 0018 (the map of Ivalice's edges, AI-extended art kept in `work/map_art/`, built in by `patch.py` when present) is the precedent; the release needs the same "missing art" refusal (`make_release.py`). Alternatives to show the user: the two screens side by side, or the top art scaled to the view's height with the bottom art's strip below.

## 2026-12-05: the user's choice of direction

While the preview was being made the user changed the ask: **use the top screen's art instead of the bottom screen's, with the game's logo kept on top of it** (not both screens joined). The joined 256x384 picture and AI-extended edges are dropped, so the edges stay ticket 12's mirroring and no art is added to the release.

### Findings

- The top screen's art is the info screen's BG0 (left half, x 0..127) and BG2 (right half), both 8bpp, sharing the info screen's standard 256-colour BG palette (0x05000400; no extended palettes). Together they fill 256x192 with no index 0; 147 distinct colours. BG1 and BG3 are empty at the title.
- The gameplay screen's background is one 256x256 fmt4 (256-colour) texture at 0x11780 in texture slot 0 (bank A), palette 0x19B0 (bank G), polygon alpha 31, drawn at site 0x020B0A18 with the menu and copyright pieces (texture 0x1DB80). The logo is separate translucent pieces at site 0x01FF8628 (textures 0x42000..0x4D400) plus two faint glow quads, so swapping the background texture leaves the logo, the menu and the copyright line as they are. Same addresses in the original game and in the mod's `states/t_title.dst`.
- So the build can be: at the title, write the info screen's two layers into the texture, detiled (192 rows of 256 bytes, 48 KB, 16-bit writes), and the 256-entry info-screen palette over the texture's palette. That is the game's own art, read while it runs, so publishing needs nothing new. Still to check: when the texture is uploaded (the copy has to happen after it, and again if the game uploads it again), the difficulty menu (`states/t_diff.dst`), and what the info screen shows once the mod blanks it.
- **Code room:** a clean HEAD build is at 32744 of 32768 bytes of blob. Room has to be made first (ADR 0017).
- `solo.py` on `states/t_title.dst` with a HEAD build gives broken pictures (black gaps, pieces repeated), with or without the new art; ticket 12 had it working. Use melonDS (`melon_state.py` needs a `.ml1` title state) for the build's checks, or find why.

### Preview

`preview/t51.html` (composed, not captured: the original game's 4:3 gameplay screen with the top art in its texture, placed in the Deck and 16:9 views with the mirrored edges `still_edges` draws; the "now" picture made the same way matches the Deck screenshot). Tools in the session scratchpad: `orig_title.py` (original-ROM title state), `inject.py` (art from the info screen into the texture), `compose.py`. Waiting for the user's verdict.

### 2026-12-05: both screens stacked, previewed too (user's request)

- The two screens' art joins without a seam (256x384). Fitted to the view's height it is drawn at 0.59x (Deck: 533 of 1280 screen columns; 16:9: 720 of 1920). The logo, the menu and the copyright line keep their size and place (taken from the game as a layer with alpha: the background's palette set all black, then all white; white comes out at 248).
- Mirrored sides: three copies of the figure, a kaleidoscope. LaMa (`work/t24/ai/`, the map art's model and virtualenv, art extended from 256 to 688 wide at 1x and 2x): soft, almost plain teal sides, the art a centred emblem.
- Cost if chosen: the two halves use different palettes (info screen BG palette, title texture palette), so two textures, one of them 48 KB of borrowed texture memory for the top art; AI sides would be shipped art (ADR 0018's way) and far bigger than the map's 5.7 KB unless the sides are nearly flat colour, which the mod could draw itself (a fill, no art).
- Preview: `preview/t51.html`, options 1-5 (now, top art, stacked mirrored, stacked AI 2x, stacked AI 1x), made by the session scratchpad's `compose_stack.py` and `page.py`.

### 2026-12-05: more AI extensions of the stacked art (user: "put a bit more thought into it")

Why the first LaMa fill was flat: a band 216 texels wide on each side, nearly the picture's width, is far past what LaMa can continue from the edges, so it fills with the mean colour. Tried (scratchpad `outpaint2.py`, `outpaint3.py`; all at 2x like the map art; 688 wide, Deck crops to 614):
- **Step by step** (24 texels a step, nine steps): smears sideways, left a grey streak in a top corner. Dropped.
- **AI over the mirror**: mirror the art to the edges, then repaint only a 36-texel band outside each edge of the picture and a 112-wide band at each mirrored copy's middle (the figure and the book). The thorny arms run on to the edges, no copied figure. Best so far.
- Its variations: **framed** (sides darkened to half towards the edges), **art colours** (painted parts quantised to the stack's own 256 colours, no dither; barely visible at Deck size), **wider repaint** (56 + 160): too little texture to go on, back to the plain fill.
- Not tried: a diffusion model (none on this machine; a multi-GB download, slow on the CPU).

## 2026-12-05: built (the user chose "both screens, mirrored sides")

The two halves stacked, the view's height tall (152x228 on the Deck, 144x216 on 16:9), centred, the sides mirrored; the logo, the menu and the copyright line where they were. ADR 0021 has the design.

- `layout_piece` -> `title_art`: the title's background piece (256-colour texture; info screen in tile mode with BG0 and BG2 256-colour) becomes the lower half; `still_edges` -> `stack_row` draws its side bands, then the top half (own texture and palette, a polygon group of its own). `title_art_frame` (each frame) copies the top half from the info screen: 4 tile rows a frame into `title_buf` (2 KB, a variable), then into texture 0x2000-0xDFFF with bank A lent (`ov_safe(4)`), then the palette into 0x3E00. `TITT`/`TITP` in `borrowed_vram`. Texture 0x00000-0x0FFFF is empty at the title and the difficulty menu; 0x50000 (bank D), the first idea, holds 39 KB of something the title does not draw from.
- Room: Thumb for `sprite_fix`, `dual_photo`, `ov_texture`, `ov_quad`, `ov_copy`, `tall_widen`, `auction_project`, `info_screen_is_menu`. Tried and put back: the battle banner's helpers (`quad`, `textured`, `textured4`, `hud_begin`, `proj_begin`, `battle_hud_present`, `run_width`) and the overlay's `ov_row`, each a lag cost (`frame_no` against emulated frames: battle menu walk from `states/s_battle2.dst`, 1288 frames, 27 HEAD and 28 with the banner's; party menu walk from `states/s_party.dst`, 1352 frames, 478 HEAD and 481 with `ov_row`). Final: battle 27, party 474, party with SELECT 608 of 1644 (HEAD 609). `title_art` lost its `wide_y` test (the presets set both scales together; `edge_shift()` covers 4:3 and auctions). Blob 32760 of 32768 (HEAD 32500), variables 24876.
- Room left: 8 bytes. Ticket 55's portrait zoom (`--define ZOOM_K=...`, off by default) fits on HEAD c5a9443 alone (32756) but not with this ticket (33016, 248 over): whichever size the user picks, room has to be made first. Untried candidates: `glow_affine` (336 bytes, Scion scenes only, reached by a `b` from a stub, so the linker adds an ARM-to-Thumb thunk) and other rarely run ARM functions; measure lag as above.
- `scripts/vram_guard.py` read only ARM stores, so it never saw the 3D commands of `SMALL` functions (the map art's quads included); it now decodes Thumb stores too.

Checks:
- melonDS, Deck: title (`shots/t51/melon_title.png`), difficulty menu (`melon_diff.png`), Load and New Game into the opening after it (`melon_load.png`, `melon_new*.png`). 16:9: `melon_title_16x9*.png` (the centre's haze in one capture is the game's own glow pulse; other moments are clear). Europe: `melon_title_eu.png`.
- 4:3: title and difficulty menu identical to HEAD's 4:3 build, both screens.
- The menu walks (`RAW=1 scripts/solo_menus.sh`, 98 captures) against HEAD: see below.
- `vram_guard.py` on `t_title`, `t_diff` and a cold boot through the title into a new game: clean (with the Thumb fix: 837 draws of the top half seen and checked). `vram_guard_all.sh`: see below.
- melonDS states `m_battle1`, `m_story`, `m_ivalice`, `m_shopmenu`, `m_auction`, `m_battle2` load and run on the new build (code after the converted functions moved).
- `test_modpatch.py`: all passed.
- New melonDS base state `states/m_title.ml1` (`docs/test-saves.md`).
- `solo.py` still draws `t_title` broken on HEAD and on this build (black gaps, repeated pieces); not looked into.

## 2026-12-05: on top of ticket 55's 7/8 cards, and sent to the Deck

- Ticket 55's 7/8 commit (3965980) left no room: the two together were 33032, 264 over. Made room by compiling `quad_grow` as Thumb (only the mist of quests 18, 23, 24 and the Scions' layers reach it), with `scale12` kept ARM (64-bit multiply). Blob 32648 of 32768.
- Not checked, by the user's call (the session was the title only): lag, and the mist quests. Scion 0 is identical to HEAD at frames 250-700. Scion 6's tiled background is offset from about frame 520 on (the creature looks the same); not looked into. If a Scion or mist background looks wrong in play, look here first.
- `vram_guard_all.sh` (on the build before the merge): `l_ivalice.dst` gives one GAME-DRAW in OVTX at frame 152, a 6x5 game piece under the overlay for one frame, only when SELECT falls on frame 120 (clean at 22 other timings; HEAD clean at all 23; the raw pictures identical). Timing, not the title's ranges. The menu walks' lines (`s_worldmap` frame 937 MAPA, `s_battle2` frames 7066 MAPA and 7106 HUDT) are on HEAD too (937 is in ticket 44).
- Menu walks (`RAW=1`): 97 of 98 identical to HEAD; `fitting.png` differs by a unit's idle frame.
- Sent to the Deck (USA, deck preset, the build before the merge: c5a9443 + this ticket, sha1 472131ed); save backed up as `.sav.bak-t51`.

