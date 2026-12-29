# Boardwalk, a Plasma 6 theme

A 1983 new-wave pop debut shot on a seaside boardwalk, as a desktop: a thrift-store red dress, bangles and a big swirl of skirt, bright pink lettering, a ferris wheel and painted rides behind, salt air and pure fun. **Seaside** is light (the default) and **Nightrides** dark.

```sh
./install.sh             # Seaside
./install.sh nightrides  # Nightrides; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a candy-pale title band with a string of little pennant flags along its foot, the title in Lobster. Buttons are round carnival bulbs in mint and lemon; the close bulb is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Two pennants flutter at the top-right of popups; the bar has candy pink and mint along its top. The active app gets a pink wash and a red mark.
- **Wheel widget:** a ferris wheel turning on a seaside boardwalk with chasing rim bulbs, four candy-coloured gondolas lit as full as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and a pink carnival sign with the time and date, load and uptime listed beside. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "one more ride before the sun goes down" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Seaside `#f8eee8`, Nightrides `#1c1228`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Lobster (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
