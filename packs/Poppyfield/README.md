# Poppyfield, a Plasma 6 theme

A 1993 novel of love and the Great War, kept to its quiet heart, as a desktop: a hot summer in a French river town, letters carried in a breast pocket, larks singing high over the fields and poppies coming back across the same ground. **Summer** is light (the default) and **Lastlight** dark.

```sh
./install.sh             # Summer
./install.sh lastlight   # Lastlight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a meadow-pale title band with grass along its foot and a red poppy nodding on a thin stem every 24 px, the title in Arapey. Buttons are poppy heads; the close poppy is the deepest red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A single poppy sits at the top-right of popups; the bar has meadow green and poppy red along its top. The active app gets a green wash and a red mark.
- **Meadow widget:** a wide summer meadow with poplars along a river and a lark hovering high; four rows of the field bloom with poppies, more open the higher processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) read, and a folded letter in the grass carries the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "larks high over the fields" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summer `#e6e6d4`, Lastlight `#1e1d1b`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Arapey (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
