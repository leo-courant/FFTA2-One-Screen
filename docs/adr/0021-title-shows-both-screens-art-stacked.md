# The title shows both screens' art, stacked, copied from the info screen while it runs

On the DS the title's picture runs over both screens: its top half is the info screen's (two 256-colour tile layers, BG0 the left half and BG2 the right, in the info screen's BG palette), its bottom half the gameplay screen's background (one 256x192 layout piece, a 256-colour texture), with the logo, the menu and the copyright line over the bottom half. The mod showed the bottom half alone, mirrored at its edges (ticket 12). Playing on the Deck, the user asked for both halves (ticket 51).

In the wide view the halves are stacked as one 256x384 picture (they join without a seam), drawn the view's height tall (0.59x: 152x228 on the Deck, 144x216 on 16:9), centred, and the side areas show it mirrored at its edges, as ticket 12 does. The logo, the menu and the copyright line keep their size and place. The user chose this from previews of: the top half alone behind the logo, the stack with mirrored sides, and the stack with AI-extended sides (LaMa: a plain fill; mirrored then repainted; framed); the mirrored stack shows the figure three times across the screen, and they took it.

**How.** The game's quad becomes the lower half (`title_art` sets its corners from `layout_piece`); `still_edges` draws that half's side bands, then switches to the top half's texture and palette and draws its middle and sides (a polygon group of its own). The top half is copied from the info screen's tile memory while the title is up: 4 tile rows a frame, put together in main memory and written in one burst with bank A lent to the CPU (`ov_safe`, as the overlay does), then the palette. It goes to texture 0x2000-0xDFFF (bank A) and palette 0x3E00-0x3FFF, which the title and the difficulty menu leave empty (`TITT` and `TITP` in `borrowed_vram`); half a second off the title and it is copied again next time. Nothing is added to the patch but code: everything comes from the player's ROM while the game runs.

**When.** A single 256x192 piece at 0,0 with a 256-colour texture, while the info screen is in tile mode with BG0 and BG2 showing and both 256-colour. The difficulty menu has the same background and info screen, and is stacked too. Widescreen only, and only where the side bands are no wider than the picture (`STACK_OK`; both presets).

## Considered

- **The top half alone** behind the logo: the figure's head is under the logo and its body around the menu.
- **AI-extended sides** (ADR 0018's way): would ship art much larger than the map's, with no room for it; a plain fill or a mirrored-then-repainted band were the best results.

## Consequences

- Room: about 800 bytes of code. Made by compiling more functions as Thumb (`SMALL`): `sprite_fix`, `dual_photo`, `ov_texture`, `ov_quad`, `ov_copy`, `tall_widen`, `auction_project`, `info_screen_is_menu`. Tried and put back to ARM because each cost lag frames (the mod's `frame_no` against emulated frames over a walk): the battle banner's helpers (`quad`, `textured`, `textured4`, `hud_begin`, `proj_begin`, `battle_hud_present`, `run_width`; 28 against 27 in 1288 frames of battle menus) and the overlay's `ov_row` (481 against 478 in 1352 frames of party menus). With this set: battle 27, party menus 474, party menus with SELECT 608 (HEAD 27, 478, 609). With ticket 55's 7/8 cards on top it no longer fitted, so `quad_grow` (the mist and Scion layers) went Thumb too, with `scale12` kept ARM for its 64-bit multiply. Blob: Deck 32648 of 32768.
- Code after the converted functions moved: melonDS states parked inside the mod's code freeze (as `m_q17.ml1` in `docs/test-saves.md`).
- `scripts/vram_guard.py` now reads stores made by Thumb code; before, it missed every 3D command the mod's `SMALL` functions write (the map art's quads too).
- 4:3 builds are unchanged.
