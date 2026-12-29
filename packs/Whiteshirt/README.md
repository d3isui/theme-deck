# Whiteshirt, a Plasma 6 theme

A 1975 debut that fused street poetry and rock, as a desktop: a plain black-and-white photograph in soft window light against a bare white wall, a crisp white shirt, a dark jacket slung over one shoulder and a triangle of daylight on the wall. **Daylight** is light (the default) and **Negative** dark.

```sh
./install.sh             # Daylight
./install.sh negative    # Negative; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a white-wall title band with a shirt seam and running stitches along its foot, the title in Cutive. Buttons are photographic grey-card chips; the close chip is black. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A soft triangle of light falls in the top-right corner of popups; the bar has a seam-grey hairline. The active app gets a grey wash and a black mark.
- **Wallwindow widget:** a bare white wall with a triangle of daylight that swings round with the hour, dust drifting in the beam and a dark jacket on a hook; a photographic step wedge darkens with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a typed caption gives the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "light from the window, nothing else" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daylight `#efedea`, Negative `#1a1a1c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Cutive (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
