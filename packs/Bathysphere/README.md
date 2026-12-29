# Bathysphere, a Plasma 6 theme

A utopia built at the bottom of the sea and gone badly wrong, as a desktop: art-deco brass and gold, stepped chevrons and sunbursts, cold teal water against every porthole and the glow of old neon. **Abyss** is dark (the default) and **Gilded** light, cream marble and gold. Starts as style 2.

```sh
./install.sh             # Abyss
./install.sh gilded      # Gilded; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a title band over a row of stepped gold chevrons and a gold rule, the title in thin, high-waisted Poiret One. Buttons are riveted brass portholes round dark sea glass; the close porthole glows red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small gold sunburst fans out of the top corners of popups. The active app gets a gold wash and mark.
- **Gauges widget:** a brass instrument panel: the time on an art-deco plaque, a porthole with a pressure dial whose needle follows the processor, and three glass vials glowing with memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Bubbles drift up past the porthole. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "going down" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Abyss `#0a2228`, Gilded `#1c4a52`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Poiret One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
