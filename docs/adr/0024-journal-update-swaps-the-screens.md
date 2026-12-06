# The journal update swaps the screens

When a story quest ends the game fades the gameplay screen to black and writes the new journal entry in the book on the info screen, for about ten seconds. The mod shows one screen, so the player saw black (ticket 67). While that happens the mod now swaps the two screens with POWCNT1 bit 15, as a tap of SELECT does in battle, and swaps them back when the game starts lighting the gameplay screen for its next scene.

**The signal.** Event variable 2 (0x0212D836) counts the journal's entries. The scene's script sets it (event opcode 0x21) just before it opens the book (opcode 0x6D) and again as it closes it. A change of it while the gameplay screen is held at full black, with the info screen showing the story's picture layers (not a menu), is the update. The black is read from the game's own fade level (fade state 0x0212EB3C +0x2C4, -16 = black) together with BLDCNT, not from BLDY, which the hardware does not let be read back. A change from 0 is a save being loaded and is left alone.

We chose this over a duration rule ("gameplay black and info screen lit for N frames"): the opening has a 185-frame scene change with the desk showing on the info screen and the gameplay screen black, which such a rule would have brought up.

## Consequences

- The book is shown as the game draws it, stretched to the display's width in the widescreen presets, as SELECT's swap in battle is. Nothing fills side areas; the 4:3 preset shows it unstretched.
- The swap starts when the variable changes, which is just as the info screen, faded to white, starts bringing the book in. The few seconds before it, when the game's top screen shows the desk and flashes white, stay black as before.
- The first entries are written after battle 2 with the scene still showing on the gameplay screen; they are not swapped (nothing was black there).
- No game code or data is changed; no new patch site.
