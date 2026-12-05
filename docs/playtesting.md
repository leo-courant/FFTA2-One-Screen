# Playtesting on the Steam Deck

How the mod is tested by playing it: the game runs on a Steam Deck in melonDS (set up with
EmuDeck), and the fixing happens on a PC with this repository. Problems seen while playing
come to the PC as screenshots and savestates over SSH. They become tickets, and the fixed
ROM goes back to the Deck the same way. The in-game save carries on across builds.

## One-time setup

**On the Deck**, in Desktop Mode (Steam button → Power → Switch to Desktop), open Konsole.
Steam + X brings up the on-screen keyboard.

```
passwd                              # only if the deck user has no password yet
sudo systemctl enable --now sshd    # SSH on now and after every restart, Game Mode included
ip -4 addr | grep 192.168           # the Deck's address on the home network
```

**On the PC**, make a key for the Deck and give it to the Deck once. The second command asks
for the Deck's password, and that's the last time:

```
ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519_deck
ssh-copy-id -i ~/.ssh/id_ed25519_deck deck@<deck address>
```

After that, `ssh -i ~/.ssh/id_ed25519_deck deck@steamdeck` logs in without a password. The
Deck's default hostname is `steamdeck`, and the address works too.

## Where things are on the Deck

EmuDeck keeps everything under one `Emulation/` folder. With the SD card as EmuDeck's storage,
that's `/run/media/deck/<SD card id>/Emulation/`. EmuDeck calls it "primary".

| What | Where |
|---|---|
| The patched ROM | `Emulation/roms/nds/` |
| In-game save (`.sav`, named after the ROM) | `Emulation/saves/melonds/saves/` |
| melonDS savestates (`.ml1`…`.ml8`) | `Emulation/saves/melonds/states/` |
| Steam screenshots of melonDS | `~/.local/share/Steam/userdata/<steam id>/760/remote/<shortcut id>/screenshots/` |

melonDS's own Config → Path settings shows the save and savestate folders. In its config file,
`~/.var/app/net.kuribo64.melonDS/config/melonDS/melonDS.toml`, they're `SaveFilePath` and
`SavestatePath`.

melonDS is a non-Steam game, so its screenshots go under a long shortcut id rather than a Steam
app id. After a session, the folder that changed last is the one:

```
ssh deck@steamdeck 'ls -td ~/.local/share/Steam/userdata/*/760/remote/*/screenshots | head -1'
```

## While playing

- **Screenshot:** Steam + R1, at the moment something looks wrong. In Game Mode the picture
  is exactly the mod's 1280x800 screen. In Desktop Mode, melonDS's menu bar takes the top 25 px
  and the game is squashed to 1280x775. Keep that in mind when measuring.
- **Savestate (better, when there's time):** View + R1 with EmuDeck's Steam Input layout. A
  savestate lets `scripts/melon_state.py` load that exact moment on the PC, with any build of the
  mod (it swaps in the build's code first), so the fault can be reproduced and the fix checked
  on the same moment.
- Note what you were doing (which menu, how you got there). A screenshot alone doesn't always
  say what's wrong in it.

## Bringing it to the PC

Game pictures and saves are game data, so they stay out of git (`shots/`, `states/` and
`*.sav` are in `.gitignore`):

```
D=deck@steamdeck
E=/run/media/deck/<SD card id>/Emulation
scp "$D:.local/share/Steam/userdata/<steam id>/760/remote/<shortcut id>/screenshots/*.jpg" shots/deck/
scp "$D:$E/saves/melonds/states/<rom name>.ml*" states/deck/
scp "$D:$E/saves/melonds/saves/<rom name>.sav" saves/deck/     # a backup of the save
```

Each fault becomes a ticket in `.scratch/single-screen-widescreen/later/` (the next free number
across `issues/` and `later/`). The ticket points to the screenshot by file name
(`shots/deck/<date>_1.jpg`) and gives coordinates, never the game's text (CLAUDE.md).

Before fixing, check that the Deck's ROM is what the repository builds. If `sha1sum` gives
the same result for the Deck's ROM and for
`scripts/patch.py rom/ffta2.nds OUT.nds --display deck` at HEAD, every fault seen is in the
current code.

## Sending a fixed build back

1. Build: `.venv/bin/python scripts/patch.py rom/ffta2.nds build/ffta2-1screen.nds --display deck`.
2. On the Deck, make an in-game save and quit melonDS. Emulator savestates don't load into a
   different build in melonDS. Only the in-game save carries over, because the mod doesn't
   change the save format.
3. Check that melonDS is closed, back up the save on the Deck, then put the new ROM in place
   under the old ROM's exact file name, so melonDS finds the same `.sav`:

```
ssh $D 'pgrep -x melonDS || echo closed'
ssh $D "cp '$E/saves/melonds/saves/<rom name>.sav' '$E/saves/melonds/saves/<rom name>.sav.bak'"
scp build/ffta2-1screen.nds "$D:$E/roms/nds/<rom name>.nds"
```

4. Start melonDS again and load the in-game save.
