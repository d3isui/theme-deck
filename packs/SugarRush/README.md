# Sugar Rush, a Plasma 6 theme

A cereal-box mascot gone punk: fire-engine red, a sky-blue coat studded with steel spikes, yellow trim, cereal-loop buttons and squiggles everywhere. **Breakfast** is light (milk-white windows under red title bars) and **Midnight Snack** dark. No logos or names, just the vibe.

```sh
./install.sh             # Breakfast
./install.sh snack       # Midnight Snack; run either again to switch
./install.sh --style 2   # menu bar + dock instead of the one bar
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: a studded blue coat with music controls on the left, your apps centred, the tray and the day and time on the right. **Style 2**: a menu bar along the top (the launcher, the app's menus, music controls, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a red title band over a thick ink rule, with a blue cap badge and a white star on the left. Buttons are cereal loops in pink, yellow and teal.
- **Panel and popups:** Bars are a sky-blue coat (navy at Midnight Snack) with a row of steel spikes along the top and a thick ink outline; popups are milk-white with red squiggles. The active app gets a yellow tile with a red bar.
- **Nutrition Facts widget:** the side of the cereal box. Calories are processor load, sugar is memory, sodium is the disk, food colouring is graphics load and artificial colours are video memory used / total, plus heat and uptime.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "pouring the milk" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Breakfast `#e2262a`, Midnight Snack `#1d1a24`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Luckiest Guy (Apache License 2.0, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
