# Plusmark, a Plasma 6 theme

An oversized techwear character sheet, as a desktop: black streetwear with neon cyan and magenta piping, lavender accents, plus-sign marks, pixel squares, headphone rings and colour swatch chips. **Midnight** is dark and **Sheet** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Midnight
./install.sh sheet       # Sheet; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** swatch chips and plus marks by the title over magenta and cyan piping. Buttons are headphone cups with a glowing plus that light up when you point at them.
- **Panel and popups:** Bars and popups are piped in magenta and cyan; popups get a plus mark in the corner and pixel squares falling away. The active app is trimmed in cyan with a magenta bar.
- **Ref Sheet widget:** swatch chips, the time in pixel type, an expression panel whose little face goes from chillin' to dizzy with the busiest reading, and plus-mark meters that fill pixel by pixel for processor, memory, graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "loading reference sheet" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Midnight `#140e24`, Sheet `#2a1e48`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Silkscreen (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
