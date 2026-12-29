# Mercy, a Plasma 6 theme

A late-90s drama set in a 1930s Southern summer, told gently, as a desktop: a long corridor of faded green linoleum, warm lamps, a tiny clever mouse rolling a wooden spool, and small lights rising like fireflies when something is healed. **Linoleum** is light (the default) and **Nightwatch** dark.

```sh
./install.sh             # Linoleum
./install.sh nightwatch  # Nightwatch; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pale-green title band over a strip of linoleum with small warm lights drifting up from it every 24 px, the title in Rosarivo. Buttons are little wooden thread spools seen end-on; the close spool has red thread. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small warm light glows at the top-right of popups; the bar has a linoleum-green line over warm wood. The active app gets a green wash and a wood mark.
- **Corridor widget:** a long green corridor running away to a far door, with four hanging lamps glowing as strongly as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card); a little wooden spool rolls slowly along the floor and small lights rise like fireflies, more as the processor works, and a duty board by the door holds the time, date, load and uptime. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "small lights in a long hallway" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Linoleum `#dfe6d6`, Nightwatch `#162018`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Rosarivo (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
