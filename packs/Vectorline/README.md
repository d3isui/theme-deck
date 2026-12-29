# Vectorline, a Plasma 6 theme

A giant-robot poster drawn entirely in hairline neon, as a desktop: pure black, thin outlines in hot pink, violet and signal green, white stencil numerals cut by a slash, and long white rules with slanted ends. **Void** is dark and **Draft** light. Inspired by a classic giant-robot look, but no logos, organisation marks, names or characters, just the vibe.

```sh
./install.sh             # Void
./install.sh draft       # Draft; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slanted white rule and a pink hairline triangle by the title over a pink hairline. Buttons are hairline rings (pink to close, green and violet for the rest).
- **Panel and popups:** Bars and popups have hairline violet edges; popups carry a white rule across the top, a pink hairline triangle and a green slash in the corners. The active app is outlined in violet with a pink underline.
- **Linework widget:** the time in big white stencil numerals between slanted white rules and over a pink hairline triangle, with outlined neon gauges for processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "synchronising" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Void `#000000`, Draft `#e8e8ee`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Big Shoulders Stencil Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
