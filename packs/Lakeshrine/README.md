# Lakeshrine, a Plasma 6 theme

A 90s countryside sci-fi comedy, as a desktop: a sleepy shrine at the top of long stone steps above a calm lake, cherry trees, a vegetable garden and a sky that keeps dropping visitors from other worlds. **Hillside** is light (the default) and **Starlake** dark.

```sh
./install.sh             # Hillside
./install.sh starlake    # Starlake; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a pale summer title band with a garden row along its foot and a carrot top poking up every 24 px, the title in Kalam. Buttons are brass shrine bells on red cords; the close bell is lacquer red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A cherry blossom sits at the top-right of popups; the bar has shrine red and leaf green along its top. The active app gets a red wash and a green mark.
- **Garden widget:** a red shrine gate on a green hill above a lake at sunset, cherry petals drifting and the odd shooting star, four rows of carrots whose leafy tops grow as tall as processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time on a wooden wish plaque. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "another visitor fell out of the sky today" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Hillside `#eef0e0`, Starlake `#161428`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Kalam (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
