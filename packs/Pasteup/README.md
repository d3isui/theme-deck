# Pasteup, a Plasma 6 theme

A late-40s neorealist picture of postwar Rome, as a desktop: a man with a ladder and paste bucket pasting posters on city walls, the bicycle he needs for the job, crowded trams and a long walk home holding his son's hand. **Neorealist** is light (the default) and **Nightrome** dark — wet cobbles under street lamps.

```sh
./install.sh             # Neorealist
./install.sh nightrome   # Nightrome; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a grey-paper title band with crooked scraps of old pasted posters along its foot, the title in Quattrocento. Buttons are round chrome bicycle bells; the close bell is enamelled faded red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A crooked poster scrap is pasted at the top-right of popups; the bar has a paper-grey line with faded red under it. The active app gets a grey wash and a red mark.
- **Hoarding widget:** a grey city wall of freshly pasted posters, one each for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) with the reading printed large; the newest poster, with the time and date, unrolls slowly, a ladder leans against the wall, and load and uptime are chalked on the bricks. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more wall before dark" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Neorealist `#dedcd2`, Nightrome `#1c1c1b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Quattrocento (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
