# Windowsill, a Plasma 6 theme

A 1971 singer-songwriter album from a warm canyon living room, as a desktop: a window seat in afternoon light, a tabby cat, a hand-stitched tapestry and potted ferns. **Afternoon** is light (the default) and **Lamplight** dark.

```sh
./install.sh             # Afternoon
./install.sh lamplight   # Lamplight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a warm cream title band with a woven tapestry zigzag in rust and olive along its foot, the title in Delius. Buttons are macramé rings; the close ring is wrapped in rust. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Three woven threads hang at the top-right of popups; the bar has rust, olive and mustard along its top. The active app gets a rust wash and a mustard mark.
- **Sill widget:** a sunny window seat with a tabby cat flicking its tail and a fern swaying in a macramé hanger, a woven tapestry whose four stripes are woven as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a stitched sampler with the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the afternoon light comes through" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Afternoon `#f2e6d0`, Lamplight `#241a14`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Delius (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
