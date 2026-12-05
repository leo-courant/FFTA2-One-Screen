# 55: Try smaller portraits in battle and in dialogue

**What to build:** An experiment. The character portraits (the battle's unit panel, speech bubbles in dialogue and menus) look too large on the wide screen: at the view's scale their pixels show, and they read less like drawn portraits. Try drawing them slightly smaller (for example 3/4 or 2/3 size), keeping them attached to their panel or bubble, and show the user previews to pick a size or keep them as they are.

**Blocked by:** None. Asked for by the user while playing (2026-12-05). **Previews first**, the user decides.

**Status:** ready-for-agent

- [ ] Previews at Deck size of a battle unit panel and a dialogue bubble at two or three sizes, for the user
- [ ] If one is chosen: built for the battle panel, speech bubbles and the menus' portraits, Deck and 16:9; 4:3 unchanged
- [ ] Nothing it is attached to (name, HP/MP box, bubble) overlaps or comes loose

Where: `shots/deck/20261205175136_1.jpg` (battle, portrait bottom left, cut by the view's edge), `..180515` (pub, the speaker's portrait at the right of the bubble).

## Leads

- Scaling down a pixel-art picture by a non-whole factor makes it uneven (dropped rows and columns) at DS resolution; at melonDS's raised internal resolution it is smoother. Check what the Deck (melonDS, its scale setting) actually shows, not only `solo.py`.
- Portraits are layout objects drawn through `layout_piece_draw` (0x020b0734); the mod already scales pieces there (`layout_piece`, ticket 12), which is the likely place.
