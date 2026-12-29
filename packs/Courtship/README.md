# Courtship, a Plasma 6 theme

An early-19th-century novel of manners, as a desktop: country assemblies and ballrooms, muslin gowns, long walks across muddy fields and letters sealed with wax and read twice. **Assembly** is light (the default) and **Candlelit** dark.

```sh
./install.sh             # Assembly
./install.sh candlelit   # Candlelit; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an ivory title band with a looped ribbon swagged along its foot and a small rosette where the loops meet, the title in Sorts Mill Goudy. Buttons are round wax seals; the close seal is deep red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small wax seal sits at the top-right of popups; the bar has sage and blush hairlines along its top. The active app gets a sage wash and a red mark.
- **Dancecard widget:** an evening's dance card engraved with the time and date, each dance promised to one meter — processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) — with a ribbon filled to its reading, beside a stirring candle and a sealed letter with load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the next dance is promised" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Assembly `#f2e8da`, Candlelit `#18201c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Sorts Mill Goudy (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
