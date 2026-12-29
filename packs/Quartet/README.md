# Quartet, a Plasma 6 theme

The rounded grey console of the sixteen-bit years, the one with the four coloured buttons, as a desktop: soft cool greys, and red, yellow, green and blue turning up everywhere in short bright dashes. **Shell** is light and **Smoke** dark.

```sh
./install.sh             # Shell
./install.sh smoke       # Smoke; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the top, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soft grey title band with the four colours dashed along its foot, the title in heavy Rubik. Buttons are flat round keys with a shallow dish: red to close, green to maximise, yellow to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have the four colours dashed along their foot, and the bar along its top edge. The active app gets a blue wash with a blue mark under it.
- **Cart widget:** a grey cartridge whose paper label carries the clock and the date, with four stripes beneath in red, yellow, green and blue, each as long as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Now and then a gloss slides across the label. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "red yellow green blue" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Shell `#7a7984`, Smoke `#2c2c33`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rubik (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
