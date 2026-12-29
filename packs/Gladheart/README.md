# Gladheart, a Plasma 6 theme

A late-90s Italian tragicomedy, kept to its sunny first half and its tender heart, as a desktop: a waiter cycling down Tuscan lanes, cypress rows on golden hills, terracotta roofs, a hat that keeps being swapped and an evening at the opera. **Tuscany** is light (the default) and **Opera** dark — red velvet and gilt.

```sh
./install.sh             # Tuscany
./install.sh opera       # Opera; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sun-gold title band with golden hills rolling along its foot and a slim cypress on every crest, the title in Playball. Buttons are little daisies; the close daisy has rose-red petals. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small hat sits at the top-right of popups; the bar has terracotta and cypress green along its top. The active app gets a gold wash and a terracotta mark.
- **Piazza widget:** a Tuscan hill town in the sun with cypresses and terracotta roofs, a bicycle freewheeling down the lane and clouds drifting; the time and date hang on a ribbon banner, four window boxes bloom with more flowers the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read, and a café board carries load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "downhill on a borrowed bicycle" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Tuscany `#f4e6c4`, Opera `#2c0c10`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Playball (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
