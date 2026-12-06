#!/usr/bin/env python3
"""Build the review page: one picture per fix, BEFORE on the left and AFTER on the right.

    .venv/bin/python scripts/review_page.py        -> preview/review/index.html
                                                      (http://localhost:8765/review/)

Each pair becomes one PNG with the two words burnt into it, so a picture
can't be mistaken for the other when it is looked at by itself.  Add a
ticket's pairs to PAIRS when it is built; paths are relative to the repo.
A pair is (caption, before, after) or (caption, before, after, crop box).
"""
import html
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "preview", "review")
DECK = "shots/deck/"
W, BAND, GAP = 1280, 64, 16

PAIRS = [
    (59, "Dialogue choice: cursor and marks on the text", "A clan trial, after picking the title (any dialogue with a choice)", [
        ("First option selected (the moment of your screenshot)", "preview/t59/before_1.png", "preview/t59/after_1.png"),
        ("Second option selected", "preview/t59/before_2.png", "preview/t59/after_2.png"),
    ]),
    (57, "Clan summary on the world map", "World map", [
        ("Region map, early save", "preview/t57/early_0.png", "preview/t57/early_5.png"),
        ("Region map, late save", "preview/t57/late_0.png", "preview/t57/late_5.png"),
        ("Map of Ivalice, late save", "preview/t57/ivalice_0.png", "preview/t57/ivalice_5.png"),
    ]),
    (55, "Smaller portraits (7/8)", "Any battle, any dialogue", [
        ("Battle: the unit's card", "preview/t55/battle_4096.png", "preview/t55/battle_3584.png"),
        ("Story dialogue", "preview/t55/story_4096.png", "preview/t55/story_3584.png"),
        ("Close-up", "preview/t55/crop_4096.png", "preview/t55/crop_3584.png"),
    ]),
    (54, "Fitting Room: the unit card covered the item list", "Shop, Fitting Room", [
        ("Item list", "preview/t54/list_before.png", "preview/t54/list_after.png"),
        ("Item list, another item", "preview/t54/list2_before.png", "preview/t54/list2_after.png"),
        ("Unit picker", "preview/t54/pick_before.png", "preview/t54/pick_after.png"),
    ]),
    (53, "Stale, cut-off panel at the left", "Item Info and Set Abilities", [
        ("Change Equipment, Item Info (before: your screenshot)",
         "preview/t53/before-iteminfo.jpg", "preview/t53/equip-info.png"),
        ("Set Abilities, reaction list (before: your screenshot)",
         "preview/t53/before-setabil.jpg", "preview/t53/setabil-reaction.png"),
    ]),
    (52, "Load screen's prompt under its bar", "Title, Load (and Save)", [
        ("Load", "preview/t52/load-before.png", "preview/t52/load-after.png"),
        ("Save", "preview/t52/save-before.png", "preview/t52/save-after.png"),
    ]),
    (50, "Unit sheet shown by itself in the clan menus", "Clan menus", [
        ("Party list", "preview/t50/party_now.png", "preview/t50/built/party.png"),
        ("Unit menu", "preview/t50/unitmenu_now.png", "preview/t50/built/unitmenu.png"),
        ("Unit menu, late save", "preview/t50/built/l_unitmenu_old.png", "preview/t50/built/l_unitmenu.png"),
        ("Fitting Room's unit picker", "preview/t50/built/fitting_old.png", "preview/t50/built/fitting.png"),
        ("Change Equipment: the unit's pieces", "preview/t50/equip_b_now.png", "preview/t50/built/equip_b.png"),
        ("The unit's pieces, late save", "preview/t50/l_equip_b_now.png", "preview/t50/built/l_equip_b.png"),
        ("Change Equipment: item list", "preview/t50/equip_list3_now.png", "preview/t50/built/list3.png"),
        ("Item list, late save", "preview/t50/l_equip_list2_now.png", "preview/t50/built/l_list2.png"),
    ]),
    (49, "Quest results screen out of place", "After any quest", [
        ("Results window (before: your screenshot, another quest)",
         DECK + "20261205000020_1.jpg", "preview/t49/deck_tree_done.png"),
        ("Results window, same quest", "preview/t49/deck_head_done.png", "preview/t49/deck_tree_done.png"),
        ("While it slides in", "preview/t49/deck_head_slide.png", "preview/t49/deck_tree_slide.png"),
    ]),
    (47, "Region map with the quest report doesn't fill the width", "Quest report, after a quest", [
        ("Quest report (before: your screenshot)", DECK + "20261205002542_1.jpg", "shots/t47/exp/x2.png"),
    ]),
    (46, "Quest list's top bar stops short of the screen edges", "Pub and clan menu quest lists", [
        ("Pub: current quests", "preview/t46/deck_head_current.png", "preview/t46/deck_fix_current.png"),
        ("Clan menu: quest list", "preview/t46/deck_head_quests.png", "preview/t46/deck_fix_quests.png"),
        ("Pub: quest roster", "preview/t46/deck_head_late_roster.png", "preview/t46/deck_fix_late_roster.png"),
        ("Clan menu: loot", "preview/t46/deck_head_loot.png", "preview/t46/deck_fix_loot.png"),
        ("Shop: buy", "preview/t46/deck_head_buy.png", "preview/t46/deck_fix_buy.png"),
        ("Shop: sell", "preview/t46/deck_head_sell.png", "preview/t46/deck_fix_sell.png"),
        ("Equipment list", "preview/t46/deck_head_equip_list.png", "preview/t46/deck_fix_equip_list.png"),
        ("Token Emporium", "preview/t46/deck_head_late_emporium.png", "preview/t46/deck_fix_late_emporium.png"),
    ]),
    (45, "Thin vertical line beside the judge", "Law Bonus panel, end of a battle", [
        ("Law Bonus panel", "shots/t45/cmp_head.png", "shots/t45/cmp_fix-deck.png"),
        ("Close-up of the judge (3x)", "shots/t45/cmp_head.png", "shots/t45/cmp_fix-deck.png",
         (260, 40, 687, 307)),
    ]),
]


def font(size):
    for p in ("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def side(path, crop):
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    if crop:
        im = im.crop(crop)
    if im.width != W:
        im = im.resize((W, round(im.height * W / im.width)), Image.NEAREST)
    return im


def pair_png(before, after, crop, dest):
    a, b = side(before, crop), side(after, crop)
    h = max(a.height, b.height)
    out = Image.new("RGB", (2 * W + GAP, BAND + h), (22, 22, 26))
    d = ImageDraw.Draw(out)
    f = font(40)
    for x, word, colour, im in ((0, "BEFORE", (190, 40, 40), a), (W + GAP, "AFTER", (30, 140, 60), b)):
        d.rectangle((x, 0, x + W - 1, BAND - 1), fill=colour)
        d.text((x + W // 2, BAND // 2), word, font=f, fill="white", anchor="mm")
        out.paste(im, (x, BAND))
    out.save(dest)


def main():
    os.makedirs(OUT, exist_ok=True)
    body, missing = [], []
    for num, title, where, pairs in PAIRS:
        body.append(f'<h2 id="t{num}">Ticket {num}: {html.escape(title)}</h2>'
                    f'<p>Where in the game: {html.escape(where)}</p>')
        for i, p in enumerate(pairs):
            caption, before, after = p[:3]
            crop = p[3] if len(p) > 3 else None
            lost = [x for x in (before, after) if not os.path.exists(os.path.join(ROOT, x))]
            if lost:
                missing += lost
                continue
            name = f"t{num}_{i + 1}.png"
            pair_png(before, after, crop, os.path.join(OUT, name))
            body.append(f'<h3>{html.escape(caption)}</h3>'
                        f'<a href="{name}"><img src="{name}" alt="before, after"></a>')
    nav = " ".join(f'<a href="#t{n}">{n}</a>' for n, *_ in PAIRS)
    page = ('<!doctype html><meta charset="utf-8"><title>Review: before and after</title>'
            '<style>body{background:#16161a;color:#ddd;font:16px/1.5 system-ui;margin:0;padding:20px}'
            'h2{margin:48px 0 0;border-top:2px solid #555;padding-top:16px}h3{margin:20px 0 6px;font-size:16px}'
            'p{color:#aaa;margin:2px 0}img{width:100%;display:block;image-rendering:pixelated}'
            'a{color:#9bf}nav{font-size:18px}</style>'
            '<h1>Review: before and after</h1>'
            '<p>Every picture is one fix: the red half is the mod before the fix, the green half after it. '
            'Click a picture for its real size.</p>'
            f'<nav>Tickets: {nav}</nav>' + "".join(body))
    with open(os.path.join(OUT, "index.html"), "w") as fh:
        fh.write(page)
    for m in missing:
        print("missing:", m, file=sys.stderr)
    print(os.path.join(OUT, "index.html"))


if __name__ == "__main__":
    main()
