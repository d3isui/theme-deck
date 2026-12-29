# Paperback, a Plasma 6 theme

A cheap crime-magazine cover from a spinner rack as a desktop: a red masthead with fat yellow slab capitals in a black outline, creased and scuffed paper, a ten-cent price and lurid headlines. **Dime** is dark and **Faded** light (sun-bleached newsprint). No logos, names or faces, just the vibe.

```sh
./install.sh             # Dime
./install.sh faded       # Faded; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a red masthead title bar with a price roundel and white scuffs, over a thick ink rule. Buttons are yellow slabs with a black offset shadow.
- **Panel and popups:** Bars and popups have thick ink edges worn with scuffs, and popups carry a red masthead strip. The active app gets a yellow price-sticker slab.
- **Cover Story widget:** this week's cover with the time as the masthead, an issue strip (the number is the day of the year) and a price, then a lurid headline for processor, memory, graphics load and video memory used / total that gets more dramatic as each number climbs.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "ten cents, all new stories" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dime `#b3261f`, Faded `#e8d6ae`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Alfa Slab One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
