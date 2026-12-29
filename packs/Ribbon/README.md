# Ribbon, a Plasma 6 theme

The glossy black console of the late two-thousands and its flowing ribbon menu, as a desktop: piano-black gloss, a chrome edge, a cross bar of categories and a slow white ribbon over deep blue. **Piano** is dark (the default) and **Ceramic** light.

```sh
./install.sh             # Piano
./install.sh ceramic     # Ceramic; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a piano-black (white) title band with a chrome edge and a soft sheen, the title in Comfortaa. Buttons are thin chrome rings that light up when you point at them. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have a thin flowing ribbon along their foot; the bar has a chrome hairline along its top. The active app gets a soft white (blue) wash and mark.
- **Wave widget:** a slow ribbon of light over deep blue that swells with the processor, the clock and the date, and a cross bar of four categories under it, processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), with the busiest one lifted and lit. The date and time also sit small in the top-right corner, the way the ribbon menu kept them. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a quiet splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Piano `#0b1f4a`, Ceramic `#3f6fb8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Comfortaa (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
