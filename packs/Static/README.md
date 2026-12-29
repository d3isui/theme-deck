# Static, a Plasma 6 theme

A man walks into a fog-bound lakeside town after a letter from someone who shouldn't be able to write one, as a desktop: thick grey-white fog, rust and peeling paint, chain-link mesh, a pocket radio that hisses when something is near, a typewritten note and one red square. **Fog** is light (the default) and **Otherworld** dark.

```sh
./install.sh             # Fog
./install.sh otherworld  # Otherworld; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a fog-grey title band over a strip of chain-link mesh, the title in Courier Prime. Buttons are knurled radio dials, and a flat red square closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A rust stain bleeds down from the top-right corner of popups; the bar has two mesh rails along its top. The active app gets a faint red wash and mark.
- **Radio widget:** a pocket radio lying on a typewritten note in the fog: a tuning needle that follows the processor, static in the speaker that thickens with the load, a red light when busy, and the note with the time and memory, graphics load, video memory (disk and swap if there's no graphics card) and uptime typed out. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the fog never lifts" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Fog `#b8b8b2`, Otherworld `#1e1614`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Courier Prime (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
