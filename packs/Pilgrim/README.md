# Pilgrim, a Plasma 6 theme

A wordless walk across a glowing desert toward a mountain with a beam of light at its peak, as a desktop: warm sand and gold, a long red scarf, ancient glyphs and the deep blue cold of the final climb. **Dune** is light (the default) and **Ascent** dark.

```sh
./install.sh             # Dune
./install.sh ascent      # Ascent; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sand title band with a red scarf rippling along its foot and a gold glyph woven in every 24 pixels, the title in Gilda Display. Buttons are glowing glyph rings; close glows red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A faint dune line runs along the foot of popups; the bar has a scarf-red line with gold under it. The active app gets a soft glow and a red mark.
- **Dunes widget:** a desert at golden hour: dunes rolling toward a mountain with a beam of light, a robed figure whose scarf is as long as memory is free, and four glyphs that glow with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Sand blows and the scarf ripples. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "toward the light" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Dune `#e2b47c`, Ascent `#1a2242`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Gilda Display (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
