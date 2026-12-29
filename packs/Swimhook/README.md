# Swimhook, a Plasma 6 theme

A 1991 grunge breakthrough with an underwater sleeve, as a desktop: a sunlit swimming pool seen from below, rippling nets of light across deep blue, bubbles going up and a striped swim ring floating overhead. **Deepend** is dark (the default) and **Shallows** light.

```sh
./install.sh             # Deepend
./install.sh shallows    # Shallows; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pool-blue title band with a rippling waterline along its foot and bubbles rising, the title in Hanken Grotesk. Buttons are big air bubbles; the close bubble is tinted red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A couple of bubbles rise at the top-right of popups; the bar has a light ripple line along its top. The active app gets a ripple wash and an aqua mark.
- **Pool widget:** underwater in a sunlit pool with nets of light rippling over deep blue, a striped swim ring bobbing on the surface overhead, four columns of bubbles rising as high as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time and date tiled into the pool wall like depth markers. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "sunlight on the pool floor" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Deepend `#08203a`, Shallows `#d8eef6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Hanken Grotesk (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
