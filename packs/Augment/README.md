# Augment, a Plasma 6 theme

A nano-augmented agent at the turn of the millennium, uncovering a conspiracy under a city where it's always night, as a desktop: slate blue and gunmetal, cyan uplink text, a body diagram that shows damage limb by limb, a blue bio-energy bar and amber warnings. **Nightcity** is dark (the default) and **Clinic** light. Starts as style 2.

```sh
./install.sh             # Nightcity
./install.sh clinic      # Clinic; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, processor and memory graphs, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slate title band over a chain of nano-hex cells, the title in Saira Condensed. Buttons are octagonal augmentation ports with a cyan ring; close is an amber warning port. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** An uplink bracket sits at the top-left of popups; the bar has cyan and blue lines along its top and a processor graph. The active app gets a cyan wash and mark.
- **Body widget:** a body diagram whose head, torso, arms and legs shade from green to amber to red with the processor, memory, graphics load and load, with a scan line passing down it; a bio-energy bar for memory headroom, the time, and an uplink box that types out video memory used / total (disk and swap if there's no graphics card), swap, uptime and load. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "uplink incoming" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Nightcity `#121824`, Clinic `#8e9aa6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Saira Condensed (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
