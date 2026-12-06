# 70: Region map: the clan line's date drawn over a long area name

**What to build:** On a region map whose name is long, the clan line's date (ticket 57) is drawn over the end of the area's name in the top-left corner. Keep the two apart: the name whole and readable, the date and the clan line readable.

**Blocked by:** None. Found by ticket 63's agent while capturing the zoom (2026-12-06); the user has not reported it.

**Status:** in progress (2026-12-06)

- [ ] The far-west ruins area's region map (the longest name seen) and a short-named region: the name whole, the date and the clan line readable, on Deck and 16:9; 4:3 unchanged
- [ ] The map of Ivalice's clan line (ticket 57) unchanged
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t70`)

Where: ticket 63's test state `build/t63/cap/ruins.dst` (standing on the far-west ruins area's region map; made from `states/late/l_ivalice.dst` by moving to the Ruins and pressing A; game-derived, not in git). On the Deck's screenshots of other regions (`shots/deck/20261206192311_1.jpg`, `20261206192346_1.jpg`) the name is short and the date is not shown beside it.

## Leads

- Ticket 57 and ADR 0023 (the clan line on the map of Ivalice): where the date is placed, and whether it is placed from the view's left edge or after the name.
- If the line can't fit beside the longest names, moving it is a look the user has not seen: build the preview first and ask.
