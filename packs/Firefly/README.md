# Firefly, a Plasma 6 theme

A late-80s hand-drawn film about a brother and sister in the countryside in the last summer of a long war, kept to its quiet, tender moments, as a desktop: fireflies over a pond at night, reeds and rice paddies, and a small round tin of fruit drops. **Summerdusk** is dark (the default) and **Paddy** light.

```sh
./install.sh             # Summerdusk
./install.sh paddy       # Paddy; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a deep blue-green title band with reeds along its foot and fireflies glowing among them, the title in Coming Soon. Buttons are round sugar-dusted fruit drops — orange, green, and red for close. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A single firefly glows at the top-right of popups; the bar has reed green and a faint glow along its top. The active app gets a soft glow and a red mark.
- **Pond widget:** a pond on a summer night with reeds, the moon on the water and fireflies drifting and blinking — more as the processor works — and a small red tin of fruit drops in the grass, four drops lettered with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card); the time and date are written softly in the sky. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a summer night by the pond" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Summerdusk `#0c1a1e`, Paddy `#dfe9d4`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Coming Soon (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
