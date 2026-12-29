# Routine, a Plasma 6 theme

A mid-70s European slow film about one woman's household days, shot in long, still, perfectly symmetrical frames, as a desktop: a beige-and-teal kitchen, potatoes peeled at the table, coffee made, shoes polished and a blue sign blinking outside the window at night. **Kitchen** is light (the default) and **Evening** dark.

```sh
./install.sh             # Kitchen
./install.sh evening     # Evening; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a beige title band with one exact, even row along its foot — a fine rule, a small square every 24 px and a dot halfway between — the title in Karla. Buttons are cream enamel stove knobs; the close knob is mustard. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** One small square sits at the top-right of popups; the bar has a single teal rule. The active app gets a teal wash and a mustard mark.
- **Kitchen widget:** a kitchen seen straight on and perfectly level — teal tiles, a round wall clock, the time and date, a handwritten list with a neat bar for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a bowl of potatoes peeled one for every tenth of processor load, and a window where a blue sign blinks in a slow, exact rhythm. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "everything in its place" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Kitchen `#e2d4ba`, Evening `#241c16`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Karla (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
