# Lunchbox, a Plasma 6 theme

The little cube with a carrying handle, as a desktop: deep indigo plastic, a spice-orange accent, a big green button with a small red one beside it and two grey kidney-shaped keys. **Indigo** is dark (the default) and **Platinum** light, on indigo.

```sh
./install.sh             # Indigo
./install.sh platinum    # Platinum; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** an indigo (platinum) title band on a deep indigo lip with a spice-orange seam, the title in round, heavy Baloo 2. Buttons are the pad's face: the big green button to maximise, the small red one to close and a grey kidney key to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a little carrying handle on the top-right and a spice-orange seam along the foot; the bar has an orange line along its top. The active app gets an orange wash and mark.
- **Face widget:** the pad's face as gauges: the big green button fills with the processor, the small red one with memory, and the two grey kidney keys curled round them with graphics load and video memory used / total (disk and swap if there's no graphics card), with the clock in Baloo 2. Now and then a little indigo cube rolls along the bottom. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a round, heavy splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Indigo `#3f3478`, Platinum `#4c3f91`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Baloo 2 (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
