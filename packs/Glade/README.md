# Glade, a Plasma 6 theme

A young hero's first journey out of the forest, in the early days of 3D, as a desktop: forest green and old gold, heart containers and a magic meter, a gold-framed pause screen over deep blue night, a sun that rises over the field and a moon that follows it. **Temple** is dark (the default) and **Field** light.

```sh
./install.sh             # Temple
./install.sh field       # Field; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a forest-green (pale field) title band over a gold double rule, the title in Uncial Antiqua. Close is a red heart; minimise and maximise are cut green gems. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a gold double frame just inside their edge with a gold stud in each corner; the bar has a gold line along its top. The active app gets a gold wash and mark.
- **Hearts widget:** a gold-framed pause screen with a sun-and-moon dial that turns with the hour, the clock, the processor as ten heart containers filling by quarters, memory as a green magic meter, graphics load as a gem counter and video memory used / total as a blue meter (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "out of the forest" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Temple `#12301e`, Field `#3e7a3a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Uncial Antiqua (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
