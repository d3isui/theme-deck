# Bullpen, a Plasma 6 theme

A film poster about a brokerage gone wild as a desktop: a slab of trading-floor yellow with heavy black capitals, a navy pinstripe suit, gold confetti and ticker tape in the air. **Pinstripe** is dark (the suit) and **Bonus** light (paper and yellow). No logos, names or faces, just the vibe.

```sh
./install.sh             # Pinstripe
./install.sh bonus       # Bonus; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom with labelled apps: the launcher, your apps with their names, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a solid yellow title slab with heavy black type and confetti in the corner. Buttons are ticker marks: an up arrow to maximise, a down arrow to minimise and a square to close, turning green or red when you point at them.
- **Panel and popups:** Bars and popups are pinstriped (in Pinstripe), with a yellow band across the top and gold confetti in the corner. The active app becomes a yellow slab.
- **Ticker widget:** the time on a yellow slab, then processor, memory, graphics load and video memory used / total quoted like shares, each with its last change and a small chart of recent moves, and a tape scrolling underneath.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the market is open" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Pinstripe `#1a1f2e`, Bonus `#ffc400`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Oswald (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
