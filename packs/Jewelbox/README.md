# Jewelbox, a Plasma 6 theme

A glamorous cartoon jewel thief's calling card, as a desktop: hot-pink halftone dots, velvet purple, cream and orange, purple-lensed sunglasses, sparkles and cut gems. **Pink** is light and **Vault** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Pink
./install.sh vault       # Vault; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** purple-lensed sunglasses and a sparkle by the title over hot-pink and purple rules. Buttons are cut gems (pink to close, purple and teal for the rest) that sparkle when you point at them.
- **Panel and popups:** Bars and popups carry a halftone dot screen; popups have a hot-pink trim, a gem in one corner and a sparkle in another. The active app glints hot pink.
- **Safecracker widget:** the time in hot pink over a halftone shadow, a safe dial that turns to the processor, and a velvet tray of gems for memory, graphics load, video memory used / total and disk that shine brighter as each climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "helping yourself to the shiny things" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Pink `#f04696`, Vault `#22163a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Righteous (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
