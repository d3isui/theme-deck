# Bassbreak, a Plasma 6 theme

A 1979 double album from a London punk band gone wide, as a desktop: a grainy black-and-white concert photo of a bass mid-swing and big blocky lettering in hot pink and green; reggae, rockabilly, ska and jazz all crammed in. **Stage** is dark (the default) and **Pressing** light — newsprint grey.

```sh
./install.sh             # Stage
./install.sh pressing    # Pressing; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with a jagged crack along its foot, pink over green, the title in Bowlby One SC. Buttons are chunky amp knobs in pink and green; the close knob is white. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Two blocks of pink and green sit at the top-right of popups; the bar has pink over green along its top. The active app gets a pink wash and a green mark.
- **Ampstack widget:** a grainy black-and-white stage with a flickering strobe and a battered amp stack whose four VU meters kick with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), the time in big blocky pink and green, and load and uptime on gaffer tape. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more song and then the stage" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Stage `#141414`, Pressing `#dcdcd8`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bowlby One SC (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
