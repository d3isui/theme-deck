# Sourzest, a Plasma 6 theme

A 2016 visual album in chapters, as a desktop: Southern gothic oaks hung with moss, water bursting from a door, a bright yellow ruffled dress and lemonade made from it all. **Zest** is light (the default) and **Southern** dark.

```sh
./install.sh             # Zest
./install.sh southern    # Southern; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a lemon-yellow title band with lemon slices in cross-section along its foot, the title in Young Serif. Buttons are lemon slices; the close slice is blood orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A lemon slice sits at the top-right of popups; the bar has lemon and rind along its top. The active app gets a yellow wash and a rind mark.
- **Slices widget:** a black-and-white live oak with Spanish moss swaying over a white porch rail, four lemon slices whose segments fill yellow with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a pitcher of lemonade with bobbing ice, and the time written as a chapter heading. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a pitcher made from what was handed over" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Zest `#faf2d4`, Southern `#181816`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Young Serif (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
