# 67: The journal being updated shows only black

**What to build:** When a story moment is completed, the game writes the new part of the journal on the info screen (the DS's top screen) while the gameplay screen stays black. The mod shows only the gameplay screen, so the player sees black for the whole update. While that happens, show the info screen's journal page on the one screen instead, with the new entry being written, and go back to the gameplay screen when the game does.

**Blocked by:** None. Found by the user while playing (2026-12-06).

**Status:** ready-for-agent

- [ ] Completing a story moment: the journal page and its new entry show on the one screen for as long as the game shows them, Deck and 16:9 (and 4:3 if it shows black there too)
- [ ] Back to the gameplay screen, at the right moment, when the game's next scene starts
- [ ] No change anywhere the gameplay screen is not black: story scenes, after-battle dialogue, menus, the title, battle (SELECT's swap still works there)
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t67`), and a melonDS check (`scripts/melon_state.py`)

No screenshot or savestate with the ticket. If no test state reaches the moment, ask the dispatcher for a melonDS savestate from the Deck taken just before a story moment ends (`docs/playtesting.md`, savestates).

## Leads

- **The swap already exists.** In battle a tap of SELECT swaps the two screens (`REG16(POWCNT1) ^= 0x8000` in `src/hook.c`, the SELECT handling near `info_screen_is_menu`). The same swap, done by the mod while the gameplay screen is black and the info screen shows the journal, may be all this needs. Check how the swap looks in each display preset (the info screen is 4:3; what fills the sides).
- **Telling the moment.** Candidates: the gameplay screen's layers all off or its master brightness at full black, with the info screen's layers on; or a word the game sets for the journal update (trace it: `scripts/vidregs.py` for the video registers, `register_write` watches). Whatever is used must not fire during ordinary fades to black (scene changes, the battlefield photograph of ADR 0014), or the info screen would flash up there.
- **Why the overlay doesn't help.** The info screen overlay is offered only while every shown info-screen layer is a 16-colour tile layer (`info_screen_is_menu`, ADR 0005, ticket 31); the journal page may not be. The swap shows the info screen as it is and needs none of that.
- **Test states.** `states/p_story*.dst` and `states/m_story.ml1` are story scenes; whether any reaches a journal update is not known. `docs/test-saves.md` explains how states are made.
- Ticket 51 / ADR 0021 (the title's top-screen art copied from the info screen) is the other place the mod shows info-screen pictures outside menus.
