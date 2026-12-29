# Trident, a Plasma 6 theme

The charcoal cartridge console with the three-handled pad, as a desktop: charcoal and smoke grey, chunky bevelled plastic and four bold block colours, red, green, blue and yellow. **Charcoal** is dark (the default) and **Ice** light, after the translucent ice-blue edition, on a deep blue desktop.

```sh
./install.sh             # Charcoal
./install.sh ice         # Ice; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a charcoal (ice-blue) title band with a bevelled top edge and a yellow lip along its foot, the title in round, heavy Rammetto One. Buttons are chunky round keys with a thick side: red to close, blue to maximise, green to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups stand on a chunky lip, a yellow line over a darker edge; the bar has a yellow line along its top. The active app gets a yellow (blue) wash and a thick mark.
- **Blocks widget:** four stacks of chunky cubes in red, green, blue and yellow, one cube for every tenth of its reading: processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with the clock in Rammetto One. Now and then the top cube of a stack hops. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a chunky splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Charcoal `#202024`, Ice `#0b4ea2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rammetto One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
