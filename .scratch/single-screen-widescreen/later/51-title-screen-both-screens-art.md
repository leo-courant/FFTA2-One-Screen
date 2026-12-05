# 51: Title screen shows both screens' art as one picture

**What to build:** On the title screen the mod shows only one screen's background art (mirrored out to the sides, ticket 12). The user wants the art of both DS screens, top and bottom, joined into one picture on the one screen, with the sides extended to fill the wide view, and the game's logo kept on top of it as now. The menu and the copyright line stay readable over it.

**Blocked by:** None. Found by the user while playing (2026-12-05). **Preview first and confirm the look with the user** before building.

**Status:** ready-for-agent

- [ ] Both screens' title art on the one screen, one picture, no seam between them
- [ ] The sides filled (no black, no visible mirroring), in a way fit for publishing (no game art in git)
- [ ] Logo, menu and copyright line in place on Deck, 16:9; 4:3 unchanged
- [ ] The difficulty menu, which uses the same background (ticket 12), checked

Where: `shots/deck/20261205174553_1.jpg` (Game Mode, 1280x800), the title with the menu up.

## Leads

- Ticket 12: the title background is one layout object with one 256x192 piece, stretched by `layout_piece` and mirrored at its edges; the menu and copyright line don't slide (`layout_obj_begin`'s centring rule). Test state `states/t_title.dst`.
- Two screens' art stacked is 256x384: fitted to the Deck view's 228 rows it is about 152 wide, so most of the width is new edge. ADR 0018 (the map of Ivalice's edges, AI-extended art kept in `work/map_art/`, built in by `patch.py` when present) is the precedent; the release needs the same "missing art" refusal (`make_release.py`). Alternatives to show the user: the two screens side by side, or the top art scaled to the view's height with the bottom art's strip below.
