#!/bin/sh
# The menus as the mod shows them: one screen, widescreen, 1280x800, into
# shots/solo/NAME.png (or $O; ROM picks the build).  Walks through the menus from the test states
# (docs/test-saves.md) with scripts/solo.py; scripts/preview_menus.py builds the
# page.  usage: scripts/solo_menus.sh      (about 1 min; the walks run side by side)
# *_ov = with the SELECT overlay up, *_info = with the game's Item Info panel up.
P=.venv/bin/python; O=${O:-shots/solo}; ST=${STATES:-states}; mkdir -p $O      # STATES=states/eu ROM=build/ffta2-eu.nds: another version
D="DOWN,w15"
# what differs in Japan (ticket 58): two more presses to the law announcement and seven more to
# unit placement; the "battle won" flag 0xF40 higher (regions.py save_shift), seven more presses after it, and the
# results window one press after the report, not two
case $($P -c "import sys; sys.path.insert(0, 'scripts'); import regions; print(regions.region_of('${ROM:-build/ffta2-1screen.nds}'))") in
    jp) LAW=41; PLACE=26; PRIV=9; WON=0212E736; REPORT=72; RESULTS=A,w100 ;;
    *)  LAW=39; PLACE=21; PRIV=16; WON=0212D7F6; REPORT=65; RESULTS=A,w100,A,w90 ;;
esac
rep() { n=$1; s=""; while [ $n -gt 0 ]; do s="$s,$2"; n=$((n-1)); done; echo "$s"; }
# RAW=1: plain play.py captures, both screens at DS resolution (the 4:3 preset and the
# unmodified game, ticket 02: ROM=rom/ffta2.nds gives the reference)
# NOSEL=1 also leaves out the SELECT overlay steps: the unmodified game has no overlay, and
# drawing it shifts animation timing, so a comparison with the plain game needs walks without it
# GUARD=1: no pictures; each walk runs under scripts/vram_guard.py instead (ticket 25),
# printing only clashes, each line prefixed with the walk's state
if [ -n "$GUARD" ]; then walk() {
    $P scripts/vram_guard.py "$ST/$1.dst" "$2" 2>&1 | grep -E "^(frame|  +[A-Z]|Traceback|[A-Za-z]*Error)" | sed "s|^|$1: |"; }
elif [ -n "$RAW" ]; then walk() {
    s=$2; [ -n "$NOSEL" ] && s=$(echo "$2" | sed -E 's/SELECT,w[0-9]+,s[a-z0-9_]+_ov,SELECT,w[0-9]+,//g')
    $P scripts/play.py "$ST/$1.dst" - "$s" $O > /dev/null 2>&1; }
else walk() { $P scripts/solo.py "$ST/$1.dst" "$2" $O > /dev/null; }; fi
walk s_worldmap "w10,sworldmap,SELECT,w90,sworldmap_ov,SELECT,w40,X,w60,smain,$D,$D,A,w120,ssystem,$D,$D,A,w120,sconfig,B,w90,UP,w15,UP,w15,A,w120,ssave,B,w120,B,w90,UP,w15,A,w240,sclan,A,w120,squests,B,w90,$D,A,w120,sreport,B,w120,$D,$D,$D,A,w120,sloot,B,w90,$D,A,w120,spriv,B,w90,$D,A,w120,slaws" &
walk s_party "w10,sparty,SELECT,w90,sparty_ov,SELECT,w40,A,w90,sunitmenu,A,w90,sequip,A,w90,sequip_list,B,w90,B,w90,$D,$D,A,w120,sjobs,DOWN,w30,sjobs2,DOWN,w40,sjobs3,SELECT,w90,sjobs_ov,SELECT,w40,B,w90,B,w90,X,w120,A,w60,sitemlist" &
walk s_worldmap "A,w60,stown,A,w150,w150,A,w120,spub,A,w120,scurrent,A,w120,squestdetail,B,w90,B,w90,$D,A,w120,srumors" &
walk s_worldmap "A,w60,DOWN,w20,A,w150,A,w90,A,w90,A,w90,A,w90,sshopmenu,A,w120,sbuy,SELECT,w90,sbuy_ov,SELECT,w40,B,w90,$D,A,w150,ssell,B,w90,$D,A,w300,A,w150,sfitting,A,w150,A,w150,sfitting_list" &
# the road into the second battle: quest node, 76 presses through the scene (law
# announcement before press 39, unit placement before 60), then the privilege list.
# lawintro: the judge in the circle fades out and back every 31 frames, as in the
# unmodified game, so an empty circle there is a moment of the loop (ticket 35)
walk s_worldmap "DOWN12,w60,DOWN12,w60,LEFT12,w60,LEFT12,w60,UP12,w60,RIGHT12,w60,squest,A12,w150$(rep $LAW A,w80),slawintro$(rep $PLACE A,w80),splace$(rep $PRIV A,w80),B,w30,B,w30,X8,w60,UP,w20,A,w240,sprivpick" &
walk s_battle2 "w10,sbattle,$D,A,w60,saction,A,w60,starget,UP,w30,A,w60,sforecast,B,w40,B,w40,B,w40,UP,w15,Y,w60,shelp,B,w40,X,w60,sbmenu,A,w90,slaw,B,w90,B,w60,Y,w90,sunitinfo,SELECT,w90,sunitinfo_ov,SELECT,w40,$D,A,w120,sabil,DOWN,w40,sabil2,SELECT,w90,sabil_ov,SELECT,w40,B,w90,$D,A,w120,sstatus" &
# battle 2 won (the game's "battle won" flag 0x61B, ticket 40), then through the closing
# scenes to the Quest Report on the region map (ticket 47) and the quest results window
# (ticket 49)
walk s_battle2 "w10,p$WON=810,$D,$D,A,w40$(rep $REPORT A,w100),squestreport,$RESULTS,squestresults" &
# View Abilities: the game's own ability list, opened with A on a category (six abilities
# with a scroll bar; the black mage's three)
walk s_battle2 "w10,B,w40,B,w40,B,w40,UP,w15,Y,w90,$D,A,w120,$D,w40,A,w120,sabil_items_list,RIGHT,w40,DOWN,w40,sabil_items_list2" &
walk s_battle2 "w10,B,w40,B,w40,B,w40,B,w40,LEFT,w30,Y,w90,$D,A,w120,sabil_mage,A,w120,sabil_mage_list" &
# the game's Item Info panel (R), with the stats the mod adds beside it
walk s_shop "w10,R12,w60,sbuy_info,L12,w60,sbuy_info_jobs" &
# ticket 66: the highlighted item's ability rows under the buy and sell lists (three, one,
# none and the description box back), and Item Info again from an item that has rows
walk s_shop "w10,RIGHT,w40,sbuy_rows3,$D,w30,sbuy_rows1,RIGHT,w40,RIGHT,w40,RIGHT,w40,RIGHT,w40,RIGHT,w40,sbuy_rows0,LEFT,w40,R12,w60,sbuy_rows_info,R12,w90,B,w120,$D,A,w150,$D,w30,ssell_rows3" &
# ticket 71: the window asking how many to buy, over the list (it was taken for View Abilities' list and slid right)
walk s_shop "w10,RIGHT,w40,A,w60,UP,w20,UP,w20,sbuy_qty" &
walk s_equip "A,w90,R12,w60,sequip_info" &
# ticket 53: Item Info for a unit with a short name, its second page (L: the jobs that can
# wear the item, nothing added), and a Set Abilities list with its first line (no abilities to show) highlighted
walk s_party "A,w90,A,w90,R12,w60,DOWN,w40,A,w90,R12,w60,sequip_info2,L12,w90,sequip_info_jobs" &
walk s_party "A,w90,DOWN,w15,A,w120$(rep 8 A,w60),DOWN8,w40$(rep 4 A,w90),w90,ssetabil_clear" &
# end of the tutorial battle (state kept by to_saves.sh)
[ -f $ST/s_results.dst ] && walk s_results "$(rep 5 A,w90),sresults,A,w90,A,w90,slawbonus" &
wait
# late in the game (ticket 24): the late save's screens (scripts/to_late.sh) and later
# battle maps (scripts/to_battles.sh), each captured as it is
for n in worldmap trials trial_detail pubmenu roster shop bazaar unitmenu setabil ivalice camoa camoa_town auction emporium auction_area auction_start; do
    [ -f $ST/late/l_$n.dst ] && walk late/l_$n "w10,slate_$n" &
done
# the mod's Item Info stats panel shows up here a few frames in (ticket 32)
[ -f $ST/late/l_setabil.dst ] && walk late/l_setabil "w90,slate_setabil_w90" &
for q in 3 7 11 13 17 18 19 20 21 22 23; do
    [ -f $ST/battles/b$q.dst ] && walk battles/b${q}_place "w10,sbq${q}_place" &
    [ -f $ST/battles/b$q.dst ] && walk battles/b$q "w10,sbq$q" &
done
wait
[ -n "$GUARD" ] || ls $O | wc -l
