# Inkflag, a Plasma 6 theme

A 2000 Atlanta hip-hop record gone psychedelic, as a desktop: bold black-and-white ink stripes, a funky imaginary nation, trunk-rattling bass and a mothership of ideas. **Inkstripe** is dark (the default) and **Bleached** light.

```sh
./install.sh             # Inkstripe
./install.sh bleached    # Bleached; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a black title band with bold white stripes along its foot and a small speaker cone every 24 px, the title in Familjen Grotesk. Buttons are subwoofer cones; the close cone has a red cap. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A red spark sits at the top-right of popups; the bar has a white stripe and a red line along its top. The active app gets a faint wash and a red mark.
- **Mothership widget:** a chrome mothership hovering in a sky of black-and-white stripes with chasing lights and a pulsing red beam, four subwoofers thumping harder with processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), and the time stencilled big in white. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "bass in the trunk, ink in the stripes" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Inkstripe `#121212`, Bleached `#f0f0ec`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Familjen Grotesk (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved album cover's look and mood, with no names, titles, logos, photographs, faces or artwork from it.
