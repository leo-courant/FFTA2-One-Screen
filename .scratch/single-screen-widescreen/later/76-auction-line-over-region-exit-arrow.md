# 76: Region map: the auction's days line over an exit arrow

**What to build:** On a region map, when the clan line's date drops to its second line under Gil (ticket 70) and an auction is on, the auction's days line under it covers the top of the exit arrow in the region's upper right. Keep the clan line's lines clear of the region's markers, or otherwise readable with both.

**Blocked by:** None. Found by ticket 72's agent (2026-12-12) on the late test save (largest CP and Gil, an auction on); the user has not reported it, and their save has no auction line yet.

**Status:** ready-for-agent

- [ ] With an auction on and the date on its second line: the clan line readable and the exit arrow whole, on Deck and 16:9; 4:3 unchanged
- [ ] The map of Ivalice's clan line (tickets 57, 70) unchanged
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t76`)

## Leads

- Ticket 72's notes (the Galerria Deep region, walked from `states/late/`), ticket 70 (the second line), ticket 57 and ADR 0023 (where the clan line may go). If the line must move to a place the user has not seen, build the preview first and ask.
