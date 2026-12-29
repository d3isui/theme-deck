# Popfruit, a Plasma 6 theme

A 1967 art-rock debut made in a silver-foiled pop-art studio, as a desktop: gallery-white walls, loud silkscreen prints repeated in a grid, off-register colour, drones and viola, sunglasses indoors. **Gallery** is light (the default) and **Silverfoil** dark.

```sh
./install.sh             # Gallery
./install.sh silverfoil  # Silverfoil; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a gallery-white title band with a row of off-register silkscreen dots in yellow, pink and cyan along its foot, the title in Urbanist. Buttons are silkscreen dots; the close dot is pink. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** An off-register pink dot sits at the top-right of popups; the bar has yellow and black along its top. The active app gets a yellow wash and a black mark.
- **Peel widget:** a grid of four pop-art silkscreen prints of the same simple pear, each in its own loud colour pair, the colour squeegeed up from the bottom as far as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), the black key layer sliding off-register while idle, and the time and date signed beneath. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "silkscreened one at a time" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Gallery `#f8f8f6`, Silverfoil `#18181a`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Urbanist (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
