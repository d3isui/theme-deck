# Hustle, a Plasma 6 theme

A get-rich-quick summer stand at the end of the street, as a desktop: a canary-yellow shirt with a red racing stripe and a purple collar, swimming-pool cyan, bubblegum pink, hand-painted price tags, admission tickets and a jar of coins. **Boardwalk** is light and **Backroom** dark. Inspired by a classic cartoon cul-de-sac, but no logos, names or characters, just the vibe.

```sh
./install.sh             # Boardwalk
./install.sh backroom    # Backroom; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a canary title bar with a red racing stripe, a pink admission ticket by the title and purple collar trim along the bottom. Buttons are coins (red to close, gold and cyan for the rest).
- **Panel and popups:** Popups have purple collar trim across the top, a red racing stripe down the left side, a red price tag in one corner and a couple of coins in another. The active app gets a canary patch with a red stripe under it.
- **Booth widget:** a striped awning over a hand-painted board with the time and a coin jar that fills with the average load, and a price tag on a string for processor, memory, graphics load and video memory used / total that fills with pool cyan as each reading climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "step right up" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Boardwalk `#33c4de`, Backroom `#2a1430`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Shrikhand (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
