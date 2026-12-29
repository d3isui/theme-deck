# Wirehum, a Plasma 6 theme

A late-90s cyber-psychological anime, as a desktop: power lines humming over a quiet suburb, utility poles against a washed-out sky, a lone CRT glowing in a dark room full of cables, and static between the channels. **Static** is dark (the default) and **Overcast** light.

```sh
./install.sh             # Static
./install.sh overcast    # Overcast; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a near-black title band with two power lines sagging along its foot between insulators, every fifth insulator signal red, the title in Syne Mono. Buttons are small CRT power lamps; the close lamp glows red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A short span of wire and a red insulator sit at the top-right of popups; the bar has a wire-grey and a signal-red hairline along its top. The active app gets a faint wash and a red mark.
- **Lines widget:** a washed-out evening sky crossed by poles and power lines, four lines trembling with a hum that grows with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), a red lamp blinking on the nearest pole, and a lone CRT in a dark room showing the time in pale phosphor through scanlines and drifting static. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "the lines never stop humming" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Static `#121214`, Overcast `#dcdcda`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Syne Mono (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
