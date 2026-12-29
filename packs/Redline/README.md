# Redline, a Plasma 6 theme

A manga panel on an emergency broadcast, as a desktop: orange-red scanlines, rows of repeating katakana, black ink dripping down from the top, purple halftone shading and a huge red brush character in a thick black outline. **Alarm** is dark and **Pageprint** light. Inspired by a classic giant-robot look, but no logos, organisation marks, names or characters, just the vibe.

```sh
./install.sh             # Alarm
./install.sh pageprint   # Pageprint; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a red brush seal and purple halftone dots by the title over scanlines and an orange rule. Buttons are ink-outlined squares that fill in red, orange or purple.
- **Panel and popups:** Popups have black ink dripping from the top edge over faint scanlines, with purple halftone in the corner. The active app is stamped in red brush with an ink outline.
- **Broadcast widget:** orange-red scanlines behind rows of repeating katakana, ink drips from the top, a huge red brush character, the time inked in black, and black ink bars with purple halftone tails for processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "emergency broadcast" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Alarm `#c23818`, Pageprint `#ec4a20`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Potta One (trimmed to Latin and kana) (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
