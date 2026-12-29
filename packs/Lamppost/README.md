# Lamppost, a Plasma 6 theme

A 1950s Technicolor musical, as a desktop: dancing down a rainy street at night, swinging round a lamppost, splashing through puddles with a closed umbrella, bright yellow raincoats and tap shoes on a soundstage. **Puddle** is light (the default) and **Soundstage** dark.

```sh
./install.sh             # Puddle
./install.sh soundstage  # Soundstage; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream title band with a light patter of rain along its top and a puddle ripple every 24 px, the title in Lobster Two. Buttons are little open umbrellas: yellow, teal and cherry red for close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A few streaks of rain fall at the top-right of popups; the bar has yellow and cherry along its top. The active app gets a yellow wash and a cherry mark.
- **Puddles widget:** a rainy street at night under a glowing lamppost, rain slanting through the light and rings spreading on the puddles, the time on a theatre marquee with chaser bulbs, and four open umbrellas along the kerb filling with colour to the processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card). Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "splash through every puddle" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Puddle `#f8efdc`, Soundstage `#161c32`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lobster Two (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
