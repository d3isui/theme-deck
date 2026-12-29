# Quicksilver, a Plasma 6 theme

An early-90s sci-fi chase sequel, as a desktop: a machine of liquid chrome that pours, splits and flows back together, a red machine-vision overlay scanning everything and a steel mill glowing with molten metal. **Chrome** is light (the default) and **Foundry** dark — black iron and molten orange.

```sh
./install.sh             # Chrome
./install.sh foundry     # Foundry; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a silver title band with liquid metal pooling along its foot and drops beading up into it, the title in Goldman. Buttons are mirror-chrome beads; the close bead glows machine-vision red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A red target bracket sits at the top-left of popups; the bar has a liquid-metal line along its top. The active app gets a metal wash and a red mark.
- **Pour widget:** a pool of liquid chrome rippling under a red machine-vision overlay, beads of metal rising and dropping back (more as the processor works), the time in a target box, scan lines sweeping, and bracketed bars for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), plus load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "it always pulls itself back together" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Chrome `#d6dae2`, Foundry `#141212`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Goldman (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
