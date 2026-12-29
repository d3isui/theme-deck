# Courtyard, a Plasma 6 theme

The first great 3D platformer and the castle full of painted worlds, as a desktop: a bright blue sky, cream walls under red roofs, a red-and-cream checkerboard, gold coins and a power meter cut like a pie. **Sky** is light (the default) and **Basement** dark, a purple-black cellar lit by star yellow.

```sh
./install.sh             # Sky
./install.sh basement    # Basement; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating along the top: the launcher, your apps, centred, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a cream (violet) title band over a red-and-cream checkerboard, the title in fat, round Coiny. Buttons are milled gold coins; the close one is red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have the checkerboard along their foot; the bar has a red (yellow) line along its top. The active app gets a blue (yellow) wash and mark.
- **Power widget:** a sunny sky with the clock, a power meter cut into eight wedges for the power the processor has left (blue when fresh, then green, yellow and red), and counters of stars for memory, coins for graphics load and blue coins for video memory used (disk and swap if there's no graphics card), over a checkerboard floor. A coin spins. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "jump in" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Sky `#4aa0f0`, Basement `#1a1430`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Coiny (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
