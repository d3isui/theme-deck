# Celebration, a Plasma 6 theme

A 2015 jazz-funk-rap epic, as a desktop: a grainy black-and-white party on a lawn, raised arms, live horns, upright bass and a long poem read a line at a time. **Monochrome** is dark (the default) and **Newsprint** light.

```sh
./install.sh             # Monochrome
./install.sh newsprint   # Newsprint; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with a crowd in silhouette along its foot, heads and raised arms, the title in Onest. Buttons are little vinyl records; the close record has a red label. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A tiny record sits at the top-right of popups; the bar has white and grey hairlines along its top. The active app gets a grey wash and a white mark.
- **Records widget:** a grainy black-and-white party at dusk with string lights swaying and confetti drifting, four turntables spinning faster with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time set big in white condensed type with the date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "everybody out on the lawn" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Monochrome `#161616`, Newsprint `#dededa`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Onest (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
