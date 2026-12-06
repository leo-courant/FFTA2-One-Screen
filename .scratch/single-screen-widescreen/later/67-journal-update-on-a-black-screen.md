# 67: The journal being updated shows only black

**What to build:** When a story moment is completed, the game writes the new part of the journal on the info screen (the DS's top screen) while the gameplay screen stays black. The mod shows only the gameplay screen, so the player sees black for the whole update. While that happens, show the info screen's journal page on the one screen instead, with the new entry being written, and go back to the gameplay screen when the game does.

**Blocked by:** None. Found by the user while playing (2026-12-06).

**Status:** done, approved by the user (2026-12-06); on the Deck (HEAD b529b94, sha1 5e77122e). Was: built (2026-12-06), waiting for the user's look. Preview: http://localhost:8766/review/#t67

- [x] Completing a story moment: the journal page and its new entry show on the one screen for as long as the game shows them, Deck and 16:9 (and 4:3 if it shows black there too)
- [x] Back to the gameplay screen, at the right moment, when the game's next scene starts
- [x] No change anywhere the gameplay screen is not black: story scenes, after-battle dialogue, menus, the title, battle (SELECT's swap still works there)
- [x] Before-and-after pictures for the user (`scripts/review_page.py`, `#t67`), and a melonDS check (`scripts/melon_state.py`)

No screenshot or savestate with the ticket. If no test state reaches the moment, ask the dispatcher for a melonDS savestate from the Deck taken just before a story moment ends (`docs/playtesting.md`, savestates).

## Leads

- **The swap already exists.** In battle a tap of SELECT swaps the two screens (`REG16(POWCNT1) ^= 0x8000` in `src/hook.c`, the SELECT handling near `info_screen_is_menu`). The same swap, done by the mod while the gameplay screen is black and the info screen shows the journal, may be all this needs. Check how the swap looks in each display preset (the info screen is 4:3; what fills the sides).
- **Telling the moment.** Candidates: the gameplay screen's layers all off or its master brightness at full black, with the info screen's layers on; or a word the game sets for the journal update (trace it: `scripts/vidregs.py` for the video registers, `register_write` watches). Whatever is used must not fire during ordinary fades to black (scene changes, the battlefield photograph of ADR 0014), or the info screen would flash up there.
- **Why the overlay doesn't help.** The info screen overlay is offered only while every shown info-screen layer is a 16-colour tile layer (`info_screen_is_menu`, ADR 0005, ticket 31); the journal page may not be. The swap shows the info screen as it is and needs none of that.
- **Test states.** `states/p_story*.dst` and `states/m_story.ml1` are story scenes; whether any reaches a journal update is not known. `docs/test-saves.md` explains how states are made.
- Ticket 51 / ADR 0021 (the title's top-screen art copied from the info screen) is the other place the mod shows info-screen pictures outside menus.

## Findings (2026-12-06)

- **Where it happens.** The closing scenes of story quests 3, 7, 11 and 13 (the `battles/b*` states won with `p0212D7F6=810`, A every 100 frames) each end with it; battle 2's closing scenes write the journal's first entries with the scene still showing (not black), and quests 17 and 23 chain into the next quest without one. Quest 3: the gameplay screen fades to black, the info screen keeps the desk about 3 s, fades to white, the book comes in out of the white (0.75 s), the entry is written (about 3.5 s), the info screen fades to black, then the region map fades in on both.
- **The signal.** Event variable 2 (0x0212D836, Japan 0x0212E776) counts the journal's entries: battle 2 sets 2, 3, 4; quest 3 sets 5 as the book opens and 6 as it closes. The script does it with opcode 0x21 just before opcode 0x6D, which rebuilds the info screen's book (variable nonzero) or desk (zero) through FUN_02104B20 / FUN_02104950. The gameplay screen is black through the game's fade (BLDCNT 0xFF, BLDY 16), whose level the game keeps at 0x0212EE00 (fade state 0x0212EB3C +0x2C4; Japan 0x0212FD3C), -16 black, +16 white. BLDY itself is write-only on the hardware, so the mod reads the game's level.
- **Not a duration rule.** "Gameplay black, info screen lit" alone also fires in the opening: a 185-frame scene change (`t_intro30`, frames 1111-1295) with the desk showing.
- **The fix** (`journal_frame` in `src/hook.c`, ADR 0024): a change of the variable from a nonzero value while the gameplay screen is at -16 and the info screen is not a menu's swaps the screens (POWCNT1 bit 15, as SELECT in battle); the swap ends on the first frame the gameplay screen is lighter than -16. A change from 0 (a save being loaded) does nothing.
- **How it looks.** The book is shown as the game draws it, stretched to the width in the widescreen presets (as SELECT's swap in battle); the 4:3 preset shows it as is. The game's page is framed with the right page running off its right edge (the same in 4:3: the game's own picture). The ~3 s of desk before the book stay black, as before: the variable changes only as the book comes in, and the swap starts on a fully white info screen (the game's own flash), from which the book fades in.
- New test save and state: `saves/q3_won.sav`, `states/m_q3.ml1` (quest 3, battle won at the next turn end, journal at 4; `docs/test-saves.md`). The `battles/b*` states have the variable at 0; for them the swap only covers the book's closing fade, so tests from them poke `p0212D836=0004` (quest 3) first.

## Checks (2026-12-06)

- DeSmuME, from quest 3's closing talk (`build/t67/j3_22.dst`, variable poked to 4): swapped from frame 429 (the variable's change at 428, info screen white) to 818 (first frame of the region map's fade-in). Before/after captures of the lower screen: black before, the book after, the region map identical.
- Swap watch on the new Deck build (every frame, POWCNT1 bit 15): no swap in the opening (`t_intro30`, 12000 frames, A every 22), `intro1`, `intro2`, `p_story`, `p_story_0..3`, `p_after1`, `s_results` (12000 frames each), battle 2's closing scenes, quests 17 and 23's endings, cold boots loading `worldmap.sav` and `late.sav` (only the boot's own first 9 frames, as on HEAD). Quests 7, 11 and 13's endings swap only for the book's closing (their states have the variable at 0). SELECT in battle 2 still swaps.
- Europe and Japan: both build; battle 2's closing scenes give the variable 2, 3, 4 and the fade levels at the addresses in `docs/regions.tsv`.
- melonDS (`states/m_q3.ml1`, `FPS=60`): Deck (1280x800), 16:9 (1920x1080) and 4:3 (1024x768) show the book through the update and go back to the region map; HEAD's Deck and 16:9 builds show black there.
- `scripts/test_modpatch.py` passes (no new patch site).

Preview: http://localhost:8766/review/#t67 (Deck and 16:9, melonDS).

**For the user's look:** end of story quest 3 (the third battle), after the closing talk; or the end of any later story quest that closes on the book.
