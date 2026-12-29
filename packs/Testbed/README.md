# Testbed, a Plasma 6 theme

A clinical underground test facility, as a desktop: white panels on grey concrete, black-on-white signage with little pictograms, one blue opening and one orange, and rust and pipes behind the panels. **Chamber** is light (the default) and **Backstage** dark, the maintenance areas behind the walls. Starts as style 2.

```sh
./install.sh             # Chamber
./install.sh backstage   # Backstage; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a white panel title band with a joint every 24 pixels over a thin blue and orange strip, the title in Red Hat Display. Buttons are a blue oval opening (minimise), an orange one (maximise) and a black sign tile (close). The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a blue opening at the top left and an orange one at the top right; the bar has blue and orange lines along its top. The active app gets a blue wash and an orange mark.
- **Sign widget:** a test-room door sign: the time as the big room number, a progress rule that fills with the processor, ten pictograms that turn black as memory fills, and two linked openings that fill with graphics load and video memory used / total (disk and swap if there's no graphics card), their rims turning. The sign's light flickers now and then. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the next room is ready" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Chamber `#c4c6c4`, Backstage `#242322`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Red Hat Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
