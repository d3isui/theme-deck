# Umbral, a Plasma 6 theme

An imp from the realm of twilight, as a desktop: obsidian and slate blue-grey, glowing teal rune lines in squared spirals, a single fiery eye and black squares dissolving upward into the air. **Shadow** is dark and **Dusk** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Shadow
./install.sh dusk        # Dusk; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top with your apps centred: the launcher, your apps, the tray and a long date with the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fiery eye with squares breaking away by the title, over a band of teal runes. Buttons are square rune stones whose spirals light up (ember orange to close).
- **Panel and popups:** Bars and popups have a faint teal rune glow; popups carry a band of glowing runes across the top and squares dissolving from the corner. The active app glows with a rune line and an ember.
- **Rune Tablet widget:** a carved tablet with the time in glowing teal and a line of ten runes for processor, memory, graphics load and video memory used / total that light one by one as each climbs, while black squares drift upward faster when the processor works.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "stepping out of the twilight" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Shadow `#0e1016`, Dusk `#54646f`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Metamorphous (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
