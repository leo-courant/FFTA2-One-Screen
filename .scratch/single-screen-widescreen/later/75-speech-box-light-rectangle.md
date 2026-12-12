# 75: A lighter rectangle behind the speech box

**What to build:** In a story scene, behind a speech box at the bottom right, the backdrop is lighter inside a rectangle that starts about 50 pixels left of the box and runs to the right edge. Make the backdrop around the box the same as elsewhere, as in the unmodified game.

**Blocked by:** None. Seen by the dispatcher in the user's screenshot (2026-12-12); the user has not reported it.

**Status:** ready-for-agent

- [ ] No lighter rectangle around speech boxes on Deck and 16:9, over a bright backdrop; 4:3 unchanged
- [ ] Ticket 43's hairline fix unchanged
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t75`)

Where (Game Mode, 1280x800, build 33c8d9a, the same as HEAD):

- `shots/deck/20261207205846_1.jpg`: a story scene on a rock island over a yellow sky. The speech box is x 625-1110, y 615-780, the speaker's portrait to its right. The sky inside x 575-1280, y 610-780 is a shade lighter than the sky around it, with a straight vertical edge at x 575 (clear with the contrast raised). Over darker backdrops (`shots/deck/20261210155854_1.jpg`) it does not show.

## Leads

- Possibly a background-layer window or the speech box's blending (the box's area dimmed or brightened by a window region set from the 4:3 layout). Ticket 43 (a hairline in speech bubbles) worked on the same boxes: read it first.
- Story scene states: `states/p_story*.dst`, `states/m_story.ml1`.
