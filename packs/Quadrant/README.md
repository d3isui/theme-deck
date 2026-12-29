# Quadrant, a Plasma 6 theme

The white console with the ring of light, as a desktop: glossy white curves, chrome, pale greys, a ring of four green lights and the bright green of its blade menu, with glossy jewel buttons in four colours. **Arctic** is light (the default), on green, and **Elite** dark, after the black model.

```sh
./install.sh             # Arctic
./install.sh elite       # Elite; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a glossy white (black) title band with a chrome edge, a soft sheen and a fine green foot, the title in Signika. Buttons are glossy jewels: red to close, green to maximise, blue to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a little ring of four lights, one lit green, in the top-right corner; the bar has a green line along its foot. The active app gets a green wash with a green mark.
- **Ring widget:** a glossy white disc with the clock in the middle and a ring of four quadrants around it, each lit green as far round as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with the readings beside each quadrant. A soft glint travels round the ring. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "ring of light" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Arctic `#4f9a1a`, Elite `#111311`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Signika (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
