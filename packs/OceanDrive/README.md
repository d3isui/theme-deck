# Ocean Drive, a Plasma 6 theme

A hot coastal city after dark: art-deco hotel fronts, neon tubes in flamingo pink and pool cyan, palms against the sunset. **Afterhours** is dark (neon on violet) and **Daylight** light (pastel deco in the sun). No logos or names, just the vibe.

```sh
./install.sh             # Afterhours
./install.sh daylight    # Daylight; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar: a neon-lit banner floating along the bottom: music controls on the left, your apps centred, the tray and the date and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a rounded title with a little sunset and a palm on the left. Afterhours has a pink neon tube under the title and glowing ring buttons. Daylight has two pastel stripes and solid pastel buttons.
- **Panel and popups:** Afterhours bars are pink neon tubes with a cyan inner line and a pink glow. Daylight bars have pink, teal and yellow deco speed lines along the top.
- **Heat widget:** a neon clock, a heat level of up to five stars (one per 20% of processor), cash (your free memory, a dollar a megabyte), and whatever's on the radio this hour.
- **Graphics card:** The widget also shows graphics load and video memory used / total, in its own style. This works with AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "cruising" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Afterhours `#2c1440`, Daylight `#ffd6c4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Righteous (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
