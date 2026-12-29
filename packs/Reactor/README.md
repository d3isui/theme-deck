# Reactor, a Plasma 6 theme

The heavy black console of the early two-thousands with the glowing green core, as a desktop: black and gunmetal, a translucent toxic-green jewel, glowing tubes and a slightly alien feel. **Core** is dark (the default) and **Crystal** light, after the see-through green edition.

```sh
./install.sh             # Core
./install.sh crystal     # Crystal; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with cut corners, a gunmetal bevel along its top and a glowing green tube along its foot, the title in stencilled Black Ops One. Buttons are translucent green jewels; the close jewel burns red when you point at it. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have cut corners, a small glowing core in the top-left and a green tube along the foot; the bar has a glowing green line along its top. The active app gets a green wash with a lime mark.
- **Core widget:** a glowing green core feeds four glass tubes, each filled as high as its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with the clock in Black Ops One above. The core breathes and bubbles rise in the tubes. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "core online" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Core `#0e1a0a`, Crystal `#3c6e1a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Black Ops One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
