# Ma 間 — a Plasma 6 theme

*Ma* is the Japanese idea of meaningful empty space. Quiet warm neutrals,
hairline edges, soft shadows, and one vermilion (*shu*) accent used the way
a seal is used on a print: once, small.

Two variants:

- **Sumi** (dark): ink-black with warm off-white text
- **Washi** (light): paper-white with ink text

## Install / switch / remove

```sh
tar xf Ma.tar.gz && cd Ma
./install.sh            # Sumi (dark)
./install.sh washi      # Washi (light); run either one again to switch
./uninstall.sh          # restores what you had before the first install
```

Options: `--style 1|2`, `--no-konsole`, `--no-background`. Everything goes in
`~/.local/share`, no root. If a panel looks unchanged: `plasmashell --replace & disown`

## What's in it

| Piece | Notes |
|---|---|
| Colour schemes **Ma Sumi / Ma Washi** | Vermilion selection, muted traditional accents (ai blue, matcha, kogane gold) for links and status |
| Plasma style **Ma** | Rounded 10 px panels and popups, 1 px hairlines, soft shadows. Selected list items get a short vermilion bar; open apps in the taskbar get a small centred dash (vermilion for the focused one). It follows the active colour scheme, so it works with both variants and with your own accent colour. |
| Window decorations **Ma Sumi / Ma Washi** (Aurorae) | Seamless title bar, rounded top corners, hairline frame, soft drop shadow, thin line buttons; close turns vermilion on hover |
| Background | No wallpaper images (smaller download). The desktop and lock screen get one plain colour from the old wallpaper: Sumi `#16171b`, Washi `#ebe6dd` |
| Splash | A small sun and a hairline progress bar |
| Konsole schemes | Matching muted ANSI palettes |
| Launcher icon | The Application Launcher button gets the theme's own icon; yours comes back when you uninstall |
| Global themes **Ma Sumi / Ma Washi** | Leave "Desktop and window layout" unchecked when applying from System Settings |

The installer swaps Breeze icons between `breeze` and `breeze-dark` to match.
Any other icon theme is left alone.

Fonts: Inter or Noto Sans for the UI and a calm mono (JetBrains Mono, IBM Plex
Mono) suit it. Neither is required.

`source/` has the generators. Edit `mapal.py` and run `python3 source/mabuild.py`
to rebuild `share/`. Needs numpy, pillow, cairocffi and opencv.

## The bars

Two layouts. **Style 1** (default), one all-in-one bar: a quiet floating bar at the bottom centre with the launcher, your apps, the tray and the time. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.

**Clock font:** Zen Kaku Gothic New (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
