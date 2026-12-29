# Monologue, a Plasma 6 theme

A cartoon super-villain's volcano lair, as a desktop: a swirling purple cape with a scalloped hem, a gleaming white dome striped with concentric lavender rings, acid green and a lot of talking. **Cape** is dark and **Dome** light. No logos, names or characters, just the vibe.

```sh
./install.sh             # Cape
./install.sh dome        # Dome; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a striped dome by the title over a scalloped cape hem and an acid-green rule. Buttons are little striped domes that ring in green when you point at them.
- **Panel and popups:** Popups have ring stripes across the top, a striped dome in the corner and the cape's scalloped hem along the bottom. The active app is draped in cape purple with an acid trim.
- **Evil Scheme widget:** a striped dome gauge that fills with the processor beside the time, which is the time, followed by a redundant speech for every reading, including graphics load and video memory used / total.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the plan, which is a plan, is loading" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cape `#2a1640`, Dome `#8c70b8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Titan One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
