# Curtaincall, a Plasma 6 theme

An eight-bit platformer staged like a children's play, as a desktop: red velvet curtains with gold fringe, a checkered floor, painted scenery bolted to the backdrop, chunky bolted blocks in candy colours and a run meter of arrows. **Matinee** is light (the default) and **Airship** dark.

```sh
./install.sh             # Matinee
./install.sh airship     # Airship; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band with a velvet valance and gold fringe along its foot, the title in Bigshot One. Buttons are chunky bolted blocks: green minimises, cyan maximises, orange closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Velvet tie-backs hang in the top corners of popups; the bar has velvet and gold along its top. The active app gets a gold wash and a red mark.
- **Stage widget:** a little stage with velvet curtains drawn back and swaying, a checkered floor and painted bushes and a cloud on a stick; three bolted blocks hang in the air for memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a run meter of arrows and a P fills with the processor, and the time sits in the valance. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the show is about to begin" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Matinee `#f0dcb4`, Airship `#22182a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bigshot One (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
