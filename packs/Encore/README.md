# Encore, a Plasma 6 theme

A garage band playing its way up to sold-out arenas on plastic instruments, as a desktop: a scrolling note highway with five coloured gems, a crowd meter swinging from red to green, a glowing blue overdrive, stage lights and gaffer tape. **Arena** is dark (the default) and **Soundcheck** light.

```sh
./install.sh             # Arena
./install.sh soundcheck  # Soundcheck; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a dark title band over a strip of gaffer tape with the five note gems set into it, the title in Staatliches. Buttons are chunky fret keys: blue minimises, orange maximises, red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A strip of gaffer tape crosses the top-left corner of popups; the bar has the five gem colours along its top. The active app gets a blue wash and mark.
- **Highway widget:** a note highway on a dark stage under sweeping lights, its five lanes scrolling gems that come thicker as processor, memory, graphics load, video memory (disk and swap if there's no graphics card) and load climb; beside it a score (memory in use), a streak multiplier, a crowd meter for processor headroom and an overdrive bar. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more song" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Arena `#141218`, Soundcheck `#8e8e8a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Staatliches (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
