# Refract, a Plasma 6 theme

A 1973 concept album about time, money and madness, taken from its sound: a heartbeat at either end, clocks chiming at once, a total eclipse and a cool spectrum of colour against black. **Eclipse** is dark (the default) and **Lens** light.

```sh
./install.sh             # Eclipse
./install.sh lens        # Lens; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with a thin six-colour spectrum along its foot, the title in Lexend. Buttons are little eclipses, a dark disc in a thin glowing ring; the close eclipse is ringed red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A thin eclipse ring sits at the top-right of popups; the bar has the six spectrum hairlines along its top. The active app gets a faint wash and a blue mark.
- **Prism widget:** a total eclipse on black, its corona swelling like a slow heartbeat that quickens as the processor works, ringed by six thin coloured rings each drawn as far round as one reading — processor, memory, graphics load, video memory used / total (disk and swap if there's no graphics card), load and one more — with the time, date and readings in thin type beneath. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a plain title splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Eclipse `#0a0a0c`, Lens `#e4e6ec`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lexend (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
