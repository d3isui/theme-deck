# Crosswalk, a Plasma 6 theme

A 1969 swansong recorded at a studio on a quiet London street, as a desktop: a summer morning, a black-and-white zebra crossing under leafy trees, amber globes blinking on striped poles and a white car parked on the kerb. **Summermorning** is light (the default) and **Studiotwo** dark.

```sh
./install.sh             # Summermorning
./install.sh studiotwo   # Studiotwo; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pale title band with a zebra crossing along its foot, white stripes on road grey, the title in Instrument Sans. Buttons are amber crossing globes; the close globe glows hotter. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** An amber globe glows at the top-right of popups; the bar has road grey and amber along its top. The active app gets a grey wash and an amber mark.
- **Crossing widget:** a tree-lined street on a summer morning with a zebra crossing, a white car on the kerb and four striped poles whose amber globes blink and glow brighter with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card); an enamel street sign gives the time and date, with load and uptime beneath. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more take, then out for some air" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summermorning `#e4e8e4`, Studiotwo `#1c1c1a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Instrument Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
