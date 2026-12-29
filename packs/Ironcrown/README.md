# Ironcrown, a Plasma 6 theme

A grim dark-fantasy cover as a desktop: blackened iron with rivets, tarnished gold filigree framing everything, storm blue, crows wheeling and a drop of blood red. **Storm** is dark and **Ash** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Storm
./install.sh ash         # Ash; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with your apps centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** gold filigree in the title corners, crows wheeling by a centred gold title and a double gold rule. Buttons are gems in gold sockets (blood red to close, storm blue for the rest) that glow when you point at them.
- **Panel and popups:** Bars and popups have gold filigree corners, a gold inner rule and iron rivets along the edges. The active app is set in a gold frame over blood red.
- **Flasks widget:** a blood orb that fills with the processor and a mana orb with memory flank the time, with flasks below for graphics load, video memory used / total, disk and heat.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the crown is heavy" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Storm `#161b22`, Ash `#a8a49a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** IM FELL English SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
