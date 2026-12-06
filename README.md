# FFTA2 One Screen

A mod for *Final Fantasy Tactics A2: Grimoire of the Rift* (Nintendo DS, US, European
and Japanese versions) that puts the whole game on one big screen, for playing in an emulator on a PC, a
handheld like the Steam Deck, or a phone. **[How to use it](#how-to-use)**.

![Before and after: the DS's two screens on the left, the same battle on one wide screen with this mod on the right](docs/pictures/battle.png)

*Left: the game as the DS shows it, on two screens. Right: the same moment with this mod, on
one 1280x800 screen (the Steam Deck patch).*

## Why

The DS splits the game over two screens: you play on the bottom one, and the top one shows the
battle's objective, the law, the turn order and the details of whatever you're looking at. An
emulator has to show those as two small pictures side by side, stacked, or with one in a
corner, so you never see the game big. This mod puts everything on the gameplay screen and
widens it to fill a modern display.

## What it does

**Battles fill the screen.** The battle map, the backdrop and the game's panels reach out to the
edges of a wide screen. On the Deck you see about 14% more of the scene each way than on the DS.
The top screen's essentials move into a **banner** at the top right (the objective, the law and
the clan privilege), and the **turn order** sits at the bottom centre. Hold SELECT to hide or
show the banner.

**Tap SELECT to see the top screen's page.** In battle it swaps in at full size. In menus it
drops over the menu as a see-through sheet, so you can check a unit's equipment and abilities
without leaving the list:

![Before and after: the party room with the unit sheet on the top screen, then the same sheet laid over the party room on one screen after a tap of SELECT](docs/pictures/info-overlay.png)

**Menus show what matters next to the list.** Where the top screen held information you need
while choosing, the mod shows it beside the list instead. In Change Jobs, the stat changes of
the highlighted job sit at the top left:

![Before and after: Change Jobs with the stat column on the top screen, then the same stat column at the top left of the one screen, next to the job list](docs/pictures/change-jobs.png)

**Everything else is widened too.** The world map, towns, shops, the bazaar, auctions, story
scenes and the title screen all fill the wide screen.

![Before and after: the world map on the DS's bottom screen, then widened to the edges of the one screen](docs/pictures/world-map.png)

**The Scions' summons play whole.** They are the only animations the game draws across both
screens at once. With the mod they play as one tall picture on the one screen:

![Belias's summon: on the DS its picture runs across both screens; with the mod it plays whole on one screen](docs/pictures/belias.webp)

*Pictures: left, the unmodified game on the DS's two screens (2x); right, the Steam Deck patch
at 1280x800. Each pair comes from the same savestate.*

**See more:** [the before-and-after catalogue](docs/catalogue.md) has 33 more pairs, from
battles and menus to towns, shops and the late game.

It is made for emulators. Real DS hardware is not supported.

## How to use

You set this up once. At the end, the modded game opens in your emulator and fills your
screen.

**What you need:**

- **Your game as a file.** A DS game copied from your own cartridge is one file ending in
  `.nds` (people call it a **ROM**). It must be the US, European or Japanese version, unchanged. This
  project can't give you one.
- **A DS emulator**, the app that plays the game. [melonDS](https://melonds.kuribo64.net/) is the
  one tested with the mod. It's free on Windows, Mac, Linux and Android; on Linux (and the
  Steam Deck) it's in the software store. Other emulators work too: see
  [the setup guide](docs/setup-guide.md#other-emulators-pc-and-phones).
- **A web browser**, for step 1.

**The steps:**

1. [Turn your game file into the modded game](#1-turn-your-game-file-into-the-modded-game)
2. [Show one screen, stretched to fill](#2-show-one-screen-stretched-to-fill)
3. [Put SELECT on an easy button](#3-put-select-on-an-easy-button)
4. [Play](#4-play)

### 1. Turn your game file into the modded game

The mod doesn't contain the game. It's a small **patch file**: a list of changes to make to your
game file. A website applies those changes and gives you a new game file with the mod in it.
Your original file stays as it was.

**a. Download the patch for your screen's shape.** The mod makes the picture as wide as your
screen, so the patch has to match the screen's shape. Take one file from the
[Releases page](https://github.com/leo-courant/FFTA2-One-Screen/releases) (under "Assets"):

| Your screen | File |
| --- | --- |
| 16:10, a little taller than a TV (1280x800, 1920x1200, 2560x1600): Steam Deck, many laptops | `ffta2-1screen-deck.bps` |
| 16:9, the TV shape (1920x1080, 2560x1440, 3840x2160): most monitors, TVs and laptops; also phones | `ffta2-1screen-16x9.bps` |
| You want the DS's original shape, or your emulator can't stretch the picture (step 2) | `ffta2-1screen-4x3.bps` |

- **Not sure of your shape?** Look up your screen's resolution and divide the first number by
  the second. About 1.6 is 16:10. About 1.78 or more is 16:9.
- **European or Japanese game?** Take the same file with `-eu` or `-jp` in its name, such as
  `ffta2-1screen-eu-deck.bps` or `ffta2-1screen-jp-deck.bps`.

**b. Apply it.**

1. Open [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in your browser.
2. For **ROM file**, choose your `.nds` game file.
3. For **Patch file**, choose the `.bps` file you downloaded.
4. Click **Apply patch**. Your browser saves a new `.nds` file: the modded game. You can rename
   it, for example to `ffta2-1screen.nds`.

**Check it worked:** the patcher shows no error. If it says the **checksum** doesn't match, your
game file isn't the one this patch expects. Try another region's file (with `-eu`, with `-jp`, or with neither).
If all three fail, see [Troubleshooting](#troubleshooting).

Keep your original game file. You'll need it for updates, or to try a different shape.

### 2. Show one screen, stretched to fill

An emulator normally shows the DS's two screens, each one small. The mod has moved everything
onto the bottom screen and made it wide. So the emulator should show only that screen,
stretched over your whole display.

Look for these four settings in your emulator. The names change a little from one emulator to
another.

| Set this | Why | Usually called |
| --- | --- | --- |
| Show only the bottom screen | The top screen isn't needed any more. | Screen layout or screen sizing: "Bottom only" |
| Stretch it to fill the display | Otherwise the picture looks squeezed, with black bars at the sides. | Aspect ratio: "Window", "Full" or "Stretch". Turn integer scaling off. |
| Draw 3D at a high resolution | Otherwise the stretched picture looks blurry and shaky. | Internal resolution: 8x, or as high as your device runs smoothly |
| Play in fullscreen | Otherwise the window's menu bar covers part of the picture. | Fullscreen |

With the `4x3` patch you only need the first one.

<details>
<summary>The exact settings in melonDS</summary>

| Where | Setting | Value |
| --- | --- | --- |
| Config → Video settings | 3D renderer | OpenGL (Classic) |
| Config → Video settings | Internal resolution | 8x (9x for the `16x9` patch) |
| Config → Video settings | Improved polygon splitting | on |
| View → Screen sizing | | Bottom only |
| View → Aspect ratio → Bottom | | Window |
| View | Force integer scaling | off |
| View | Screen filtering | off |
| Config → Input and hotkeys → General hotkeys | Toggle fullscreen | any key or button |

</details>

### 3. Put SELECT on an easy button

The mod adds two actions to the SELECT button: a tap and a half-second hold (step 4). You'll use
them a lot. In your emulator's controls settings, put SELECT on a button you can press and hold
without moving your thumbs, such as a shoulder button or a back button.

### 4. Play

Open the new `.nds` file in your emulator. You play with the game's normal buttons, plus:

| Do this | In battle | In menus (shops, party, equipment, world map) |
| --- | --- | --- |
| **Tap SELECT** | Shows the top screen's page full size. Tap again to go back. | Lays the top screen's page over the menu, see-through. The D-pad keeps it open. A, B, X, Y or START close it. |
| **Hold SELECT** (half a second) | Hides or shows the banner and the turn order. | Same |

- A tap counts when you **let go** of SELECT. SELECT pressed together with another button does
  nothing in the mod, so emulator shortcuts that use SELECT still work.
- Use the buttons, not touch. Touch isn't adjusted for the wider picture.
- **Bringing an old save:** the emulator keeps the in-game save next to the game file, with the
  same name (for example `ffta2-1screen.sav`). Copy your old save there and give it that name.
- **Savestates** (the emulator's own quick saves) from the unmodded game don't work with the mod.
  Use an in-game save to switch.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| The patcher says the checksum doesn't match | Try another region's patch (with `-eu`, with `-jp`, or with neither). If all three fail, your game file is a different version, trimmed, or already modded. [Which game files work](#which-game-files-work) lists the exact ones. For a game file with another mod in it, see [With other mods](#with-other-mods). |
| You still see two screens | Set the layout to bottom screen only (step 2). |
| The picture is squeezed, with black bars at the sides | Set the aspect ratio to stretch, and turn integer scaling off (step 2). Check that the patch matches your screen's shape (step 1). |
| The picture looks blurry or shaky | Raise the internal 3D resolution (step 2). |
| A menu bar or window border takes part of the screen | Play in fullscreen (step 2). |
| SELECT does nothing, or it also fast-forwards | Another program has SELECT as a shortcut button. EmuDeck and RetroArch do this: see [If you use EmuDeck](docs/setup-guide.md#if-you-use-emudeck). |
| Tapping the touch screen hits the wrong place | Use the buttons. Touch isn't adjusted for the wider picture. |

## More details

### Which game files work

The patches work only on these exact game files. A tool that shows a file's **CRC32** or
**SHA-1** (many file managers and 7-Zip can) tells you which one you have.

| | US (`A6FE`) | Europe (`A6FP`) | Japan (`A6FJ`) |
| --- | --- | --- | --- |
| Size | 134,217,728 bytes (128 MiB) | 134,217,728 bytes (128 MiB) | 134,217,728 bytes (128 MiB) |
| CRC32 | `5826b0b0` | `adb2d534` | `765172f6` |
| SHA-1 | `7ec7646c527be6af87e3c7ab0ed454f952842001` | `09a4a90eb05d187e7cd896497866d58da36353b0` | `2b640ad9c7e6c5945bd93c2d9b24b657acfda1bc` |

[The setup guide](docs/setup-guide.md) explains each shape in detail, and how to make a patch
for a screen size that isn't listed.

### With other mods

The `.bps` files only work on the unchanged game. To add this mod to a game file that already
has another mod in it, use `ffta2-1screen-patcher.py` from the Releases page. It needs
[Python 3](https://www.python.org/downloads/) and nothing else.

1. Apply the other mod to your game file first, the way that mod says to.
2. Then run this in a terminal, in the folder with both files (`--display` takes `deck`, `16x9`
   or `4x3`, as in step 1):

   ```sh
   python3 ffta2-1screen-patcher.py your-modded-ffta2.nds ffta2-1screen.nds --display deck
   ```

The patcher checks only the places in the game code this mod changes. If the other mod changed
one of them too, the patcher lists them and writes nothing.

- **Expected to work:** mods that change only the game's data (unit, job, ability or item
  stats). Tested with *Promise Rewritten* 0.9.7 up to the first battle.
- **May clash:** mods that change screens, menus or text, or that add code of their own. Text
  mods can also get cut off: the banner and the ability list were sized for the original texts.
- **Not detectable when patching:** this mod uses 64 KB of the game's main memory (from
  0x02143E20, where the game's heap used to start) and some video memory while the game runs.
  Another mod that adds code and uses the same memory would break in play, not when patching.
- Apply this mod **last**, and only once.

### Building it yourself

The release files are built from this repository with Python 3, `ziglang` and `keystone-engine`
(see [Building for another size](docs/setup-guide.md#building-for-another-size), which also makes
patches for display sizes the release doesn't cover), plus one file that isn't in it: the
extended edges of the map of Ivalice. That art is made from the game's own map picture, so it
stays out of the repository; [docs/adr/0018](docs/adr/0018-map-of-ivalice-edges-are-ai-extended.md)
describes how it is made. A build without it is the same mod, except that the map of Ivalice
shows the game's flat sea at its far left and right. `scripts/make_release.py` builds every
release file, and refuses the release if the map art is missing or if any file contains bytes
of the original game.
How the mod works inside is written up in `docs/adr/`, and `CLAUDE.md` is the guide for working
on the code.

## Legal

- This is an unofficial fan project. It is not affiliated with, endorsed by or connected to
  Square Enix or Nintendo. *Final Fantasy Tactics A2* and all of its content belong to their
  owners.
- You must dump the game from a cartridge you own. This project does not provide ROMs, does not
  link to them, and will not help you find them.
- The patches and the patcher contain only the mod's own code. They don't contain any part of
  the original game: every release is checked for that automatically. The pictures in
  `docs/pictures/` (the original game next to the mod, shown here and in the
  [catalogue](docs/catalogue.md)) are the only game images in the repository.
- The mod's code and documents are under the [MIT License](LICENSE).
