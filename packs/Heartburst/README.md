# Heartburst, a Plasma 6 theme

A superhero cartoon for little kids with big punches, as a desktop: a burst of concentric red and pink hearts, three glowing flight streaks in pink, sky blue and lime, round black-ringed eyes and bright yellow stars. **Daytime** is light and **Bedtime** dark. No logos, names or characters, just the vibe.

```sh
./install.sh             # Daytime
./install.sh bedtime     # Bedtime; run either again to switch
./install.sh --style 1   # the one all-in-one bar instead of the menu bar + dock
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating along the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a heartburst and a star by the title over three glowing streaks. Buttons are big round eyes in pink, blue and green that shine when you point at them.
- **Panel and popups:** Bars and popups carry three glowing streaks across the top; popups have a heartburst and a star in the corners. The active app glows pink with a star-yellow bar.
- **Trio widget:** three glowing streaks shoot up through a burst of hearts, pink with the processor, blue with memory and green with graphics load, with yellow stars below for video memory used / total, disk and uptime.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts stay hidden.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "saving the day before bedtime" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daytime `#e0141e`, Bedtime `#5a0e24`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sniglet (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.
