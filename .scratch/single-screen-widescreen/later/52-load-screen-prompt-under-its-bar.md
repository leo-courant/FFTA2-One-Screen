# 52: Load screen's prompt sits under its bar

**What to build:** On the load screen (title → Load) the one-line prompt belongs inside the red bar at the top, but the mod draws it below the bar, and the bar stays empty. Put it back in its bar. Check the save screen too, which likely shares the layout.

**Blocked by:** None. Found by the user while playing (2026-12-05).

**Status:** ready-for-agent

- [ ] The prompt inside its bar on the load screen, Deck and 16:9; 4:3 unchanged
- [ ] The save screen (and the copy/delete prompts, if any) checked the same way

Where: `shots/deck/20261205174559_1.jpg` (Game Mode, 1280x800): bar x 15-1265, y 20-82; the prompt at y about 100-135, centred.

## Leads

- Same kind of fault as ticket 46 (quest list's top bar) and 49 (results screen's empty red bar): the bar was stretched or moved by the panel rules and its text, drawn as a separate piece, followed another rectangle (`text_line_x`, ticket 50's review round). Compare with the unmodified game (`rom/ffta2.nds`) at the same moment.
- `states/t_title.dst` reaches it with Down, A.
