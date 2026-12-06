# 71: Shop: the buy quantity window runs off the right edge

**What to build:** In a shop's buy list, the window that asks how many to buy runs off the right edge of the view on the Deck preset. Keep it whole on screen, where the unmodified game's layout would put it relative to the list.

**Blocked by:** None. Found by ticket 66's agent (2026-12-06); it was there before ticket 66. The user has not reported it.

**Status:** in progress (2026-12-06)

- [ ] The quantity window whole and readable when buying, on Deck and 16:9, compared with the unmodified game; 4:3 unchanged
- [ ] Ticket 66's ability rows and the buy list unchanged
- [ ] Before-and-after pictures for the user (`scripts/review_page.py`, `#t71`)

## Leads

- Ticket 66's notes: the quantity window opens over the list. The shop's list may be slid or widened by the mod (ticket 54's Fitting Room, ticket 18's panel rules), and the window may take the list's move while being placed from the 4:3 edge, or the other way round.
- Test states and walks: `states/s_shop.dst`, `states/late/l_shop.dst`; `scripts/solo_menus.sh`'s `sbuy` steps (ticket 66 added steps there).
