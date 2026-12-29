# Vacancy, a Plasma 6 theme

A 1960 black-and-white suspense classic, as a desktop: a rainy night drive off the main highway, a twelve-room roadside motel with a buzzing neon sign, room keys on diamond fobs, an old house up on the hill with one lit window, and an opening title sequence of grey bars sliding past each other. **Motel** is dark (the default) and **Daylight** light.

```sh
./install.sh             # Motel
./install.sh daylight    # Daylight; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with grey bars sliding past each other along its foot, the title in Damion. Buttons are diamond-shaped motel key fobs; the close fob is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A few grey bars sit at the top-right of popups; the bar has grey and neon red along its top. The active app gets a grey wash and a red mark.
- **Office widget:** a roadside motel on a rainy night with a neon sign that buzzes and stutters and an old house on the hill with one lit window; inside, the office clock, a pegboard of twelve keys (one gone for every twelfth of memory in use) and a guest register with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "twelve rooms, twelve vacancies" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Motel `#18181a`, Daylight `#dcdcda`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Damion (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
