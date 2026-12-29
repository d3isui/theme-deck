# Scrollrun, a Plasma 6 theme

A 2000s ninja adventure, as a desktop: a hidden village in an endless forest, rooftop running at dawn, training scrolls and brush-ink seals, and a noodle stand after practice. **Daybreak** is light (the default) and **Nightwatch** dark.

```sh
./install.sh             # Daybreak
./install.sh nightwatch  # Nightwatch; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a warm parchment title band with little paper talismans hanging along its foot, one every 24 px, the title in Mogra. Buttons are bamboo cut end-on; the close one is ember orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A paper talisman hangs at the top-right of popups; the bar has ember orange and forest green along its top. The active app gets an orange wash and a green mark.
- **Scroll widget:** a training scroll unrolled on wooden rods over a misty forest village, brush strokes painted as long as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), leaves blowing past, and a noodle stand whose bowl steams harder as the processor works, with the time on its cloth banner. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "never back down from the next exam" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Daybreak `#f2e6cc`, Nightwatch `#141620`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Mogra (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
