# Layover, a Plasma 6 theme

An early-40s wartime romance in a North African port city where everyone is waiting for papers to fly on, as a desktop: a smoky café with a piano and a ceiling fan, Moorish arches and tiles, searchlights sweeping at night and a propeller plane waiting in the fog. **Café** is dark (the default) and **Midday** light — white-wash and zellige blue.

```sh
./install.sh             # Cafe
./install.sh midday      # Midday; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a smoky title band with a colonnade of little pointed Moorish arches along its foot, the title in Satisfy. Buttons are eight-pointed zellige tile stars; the close star is fez red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small pointed arch sits at the top-right of popups; the bar has smoke grey and lamplight gold along its top. The active app gets a grey wash and a gold mark.
- **Departures widget:** a smoky café at night with a ceiling fan turning overhead and, through a Moorish arch, a searchlight sweeping a foggy airfield where a plane's beacon blinks; a departures board shows the time and date and a line each for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) with an on time / boarding / delayed status. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "waiting on the evening plane" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Cafe `#1a1816`, Midday `#f0eadc`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Satisfy (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
