# Wispgate, a Plasma 6 theme

A 90s supernatural brawler, as a desktop: a delinquent in a school blazer working as a detective for the other side, street fights after class, a haunted-island tournament and spirit-world gates. **Underworld** is dark (the default) and **Schoolyard** light.

```sh
./install.sh             # Underworld
./install.sh schoolyard  # Schoolyard; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a spirit-teal title band with small floating wisps along its foot, one every 24 px, the title in New Rocker. Buttons are glowing spirit orbs; the close orb burns hot orange. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A spirit orb glows at the top-right of popups; the bar has wisp teal and hot orange along its top. The active app gets a teal wash and an orange mark.
- **Crossroads widget:** a dusk crossroads with a shrine gate open onto a swirling teal other world, a flickering street lamp, four spirit wisps rising and burning brighter with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time on a glowing vending machine. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "back from the other side before the bell" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Underworld `#0e1e22`, Schoolyard `#e4e6e2`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** New Rocker (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved anime's world, look and mood, with no names, titles, logos, characters, symbols, props or artwork from it.
