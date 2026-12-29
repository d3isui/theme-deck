# Ward, a Plasma 6 theme

A 1960s state hospital ward, as a desktop: pale institutional green walls, a glassed-in nurses' station, little paper cups on a tray at medication time, a schedule on a clipboard, music piped over a speaker and a card game in the day room. **Dayroom** is light (the default) and **Lightsout** dark.

```sh
./install.sh             # Dayroom
./install.sh lightsout   # Lightsout; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pale-green title band over a strip of wall tile with a white paper cup on the sill every 24 px, the title in Archivo Narrow. Buttons are square push buttons in a steel plate like a call panel; the close is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A steel hinge sits at the top-left of popups; the bar has a tile strip along its top. The active app gets a green wash and mark.
- **Station widget:** the nurses' station window: a wall clock with real hands, a schedule board with the time and date, a speaker grille that pulses with the processor, a tray of paper cups filled to each core's load, and a clipboard chart of processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) with tick boxes and bars. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "lights out at nine" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dayroom `#d4e6da`, Lightsout `#121c1a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Archivo Narrow (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
