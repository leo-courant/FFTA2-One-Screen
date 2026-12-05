# 53: A stale, cut-off panel at the left in Item Info and Set Abilities

**What to build:** In Change Equipment with Item Info up (L/R), a panel sits at the left of the view, x about 70-460, y 140-588 on the Deck's 1280x800: it shows a piece of equipment and an ability list, cut straight off at its left edge (no frame or name), and it does not follow the selection: with a different item highlighted in Item Info it still shows the earlier piece. The same panel, unchanged, stays on screen into Set Abilities. Either show it properly and keep it current, or remove it; the user leans to removing it.

**Blocked by:** None. Found by the user while playing (2026-12-05). The panel is most likely ticket 14's Item Info stats panel (the info screen's left column, 128 px, top left, shown while `ITEM_PANEL`), which ticket 32 kept out of Set Abilities; here it is cut, stale, and back in Set Abilities.

**Status:** ready-for-agent

- [ ] No stale panel in Item Info (Change Equipment's both steps) or in Set Abilities, Deck and 16:9
- [ ] Ticket 50's card and rows still right when Item Info is closed again

Where: `shots/deck/20261205174647_1.jpg` (Item Info, a weapon highlighted, the panel still shows the unit's body armour), `..174724` (Set Abilities choosing a reaction ability, same panel in the same place). Deck build of fe8fbfb (sha1 a415ad44).

## Leads

- Ticket 32: `ITEM_PANEL` is slot 26 of the resource table (the item sheet, file 0x1F), not an Item Info flag; Set Abilities loads file 0x1F as its second sheet. Its fix may not hold when Set Abilities is entered after Item Info (slot 26 still filled), or ticket 50's changes to Change Equipment may have changed what the panel crops and when it redraws (the panel shows the unit's equipment, not the highlighted item).
- The user's choice if it can't be made right: remove it (ticket 50's card and rows already give the unit's stats and the item's abilities outside Item Info).

- `late/l_setabil.dst` on the Deck build shows no such panel (`solo.py`, Set Abilities at the start), so it comes from getting there through Change Equipment and Item Info: something drawn (an `ov_quad` crop, or a put-away object not restored) is kept after its step is left. Reproduce from `s_party.dst` / `late/l_unitmenu.dst`: Change Equipment, Item Info, change item, close, back to the unit menu, Set Abilities.
- The crop's place (left edge at game x about 20, top at y 40) matches neither the card (x 0) nor the rows (x 100, y 2): check which crop of the info screen it is.
