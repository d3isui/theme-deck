# Snowglobe, a Plasma 6 theme

The rise and fall of a newspaper magnate, told by everyone except him, as a desktop: deep-focus black and white, banner headlines and newsprint, a vast palace on a hill, and a little glass snow globe. **Newsprint** is light (the default), paper and ink, and **Palace** dark, noir grey.

```sh
./install.sh             # Newsprint
./install.sh palace      # Palace; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps by name, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a paper title band over a masthead rule with columns of grey print, the title in Old Standard TT. Buttons are little snow globes on black wooden bases; the close globe has a red ribbon. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a masthead rule along their top, and so does the bar. Apps are listed by name, and the active one gets a grey wash and an ink mark.
- **Globe widget:** a front page in black and white: the time and date as the banner headline under a masthead, the readings as sub-headlines — processor, memory, graphics load or disk, load and uptime — and a glass snow globe with a tiny cabin whose snow swirls harder the busier the processor. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "late edition" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Newsprint `#b4b0a6`, Palace `#1c1c1c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Old Standard TT (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
