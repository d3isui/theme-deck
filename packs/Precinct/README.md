# Precinct, a Plasma 6 theme

A ruined harbour city and a detective who wakes up remembering nothing, with a head full of arguing voices, as a desktop: thick expressionist oil paint, teal and ochre, a hangover violet, and four colours for the parts of the mind. **Harbour** is light (the default) and **Hangover** dark.

```sh
./install.sh             # Harbour
./install.sh hangover    # Hangover; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the bottom: the launcher, your apps by name, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a paper title band over thick daubs of oil paint in the four colours, the title in Libre Baskerville. Buttons are wet paint blobs: blue minimises, yellow maximises, red closes. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A smear of violet paint sits at the top left of popups; the bar has four colour blocks along its top. Apps are listed by name, and the active one gets an ochre wash and a red mark.
- **Thought widget:** a harbour painted in thick oil daubs that shimmer, beside a log of the voices in your head, each naming its part of the mind in its own colour and reporting on processor, memory, graphics load or disk, and video memory used / total (disk and swap if there's no graphics card) and load, the newest line typing itself out under the time. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "you wake up" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Harbour `#7c9a90`, Hangover `#241e2c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Libre Baskerville (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
