# Mothwing, a Plasma 6 theme

An early-90s psychological thriller, as a desktop: a pale face on a cold grey-blue poster, a moth resting where it should not, specimen drawers in a museum basement and a long drive to a quiet town. **Pallor** is light (the default) and **Basement** dark — the green murk of night-vision goggles.

```sh
./install.sh             # Pallor
./install.sh basement    # Basement; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cold pale title band with a hairline along its foot and a small resting moth settled on it every 24 px, the title in Bellefair. Buttons are round wing scales with an eye-spot ring; the close spot is rust. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small moth rests at the top-right of popups; the bar has an amber line along its top. The active app gets an amber wash and mark.
- **Specimen widget:** one large moth pinned on a cream card in a specimen drawer, its four wing panels shaded darker by processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), its wings trembling very slightly; a typed label holds the time and date and a brass card holder the load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "quiet as the specimen drawers" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Pallor `#d8e0e6`, Basement `#0c160c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Bellefair (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
