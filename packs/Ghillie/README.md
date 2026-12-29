# Ghillie, a Plasma 6 theme

A special-forces night raid seen through the goggles, as a desktop: phosphor green on black, a compass heading strip, bracketed reticles, a sweeping recon radar and stencilled counts. **NVG** is dark (the default) and **Desert** light, sun-bleached tan and olive.

```sh
./install.sh             # Nvg
./install.sh desert      # Desert; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a title band over a compass heading strip with a tall tick every 24 pixels, the title in Allerta Stencil. Buttons are bracketed reticles; the close one is marked hostile red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have reticle brackets in their top corners; the bar carries a processor graph. The active app gets a green (olive) wash and mark.
- **Recon widget:** a night-vision feed: a compass strip that drifts over the time, a radar that sweeps and paints one blip per processor core (farther out the busier it is), stencilled counts for graphics load, video memory used / total (disk and swap if there's no graphics card) and the load, and memory as a magazine of rounds. Scanlines sit over all of it. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "stay low" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nvg `#08120a`, Desert `#7c7a5a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Allerta Stencil (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
