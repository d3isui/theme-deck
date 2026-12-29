# Moth, a Plasma 6 theme

A grieving young woman crossing a flooded, overgrown city in endless rain, with a guitar on her back and a moth-on-a-fern tattoo, as a desktop: wet slate and moss, fine ink linework, pale wing dust and one hard streak of red. **Rain** is dark (the default) and **Fern** light.

```sh
./install.sh             # Rain
./install.sh fern        # Fern; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a slate title band over a fern frond in fine linework, the title in thin, wide Work Sans. Buttons are worn wooden guitar picks; the close pick is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tiny inked moth rests in the top-right corner of popups; the bar has a fine moss line along its top. The active app gets a moss wash and a red mark.
- **Tattoo widget:** fine-line tattoo flash on wet slate: a moth on a fern whose four wing panels fill with colour as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) climb, six guitar strings that shiver with the load, and rain running down the glass. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "keep moving" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Rain `#1c2222`, Fern `#9aa88e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Work Sans (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
