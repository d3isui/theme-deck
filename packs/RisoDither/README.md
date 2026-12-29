# Riso Dither — a Plasma 6 theme

Risograph inks (fluorescent pink, teal, yellow) on deep navy, with ordered
(Bayer) dithering in the places other themes use blur and gradients.

## Install

```sh
tar xf RisoDither.tar.gz
cd RisoDither
./install.sh            # options: --style 1|2  --no-konsole  --no-background  --no-layout
```

Per-user only (everything goes in `~/.local/share`), no root. The installer
saves your current settings first; `./uninstall.sh` puts them back.

If a panel or popup still shows the old look, restart the shell:
`plasmashell --replace & disown`

## What's in it

| Piece | Where to find it in System Settings |
|---|---|
| Color scheme **Riso Dither** — dark text on pink selections in apps | Colors & Themes → Colors |
| Plasma style **Riso Dither** — panel with a misregistered pink/teal edge, dithered inner glow, dithered task indicators, teal-outlined popups, tooltips with a pink dither shadow | Colors & Themes → Plasma Style |
| Window decoration **Riso Dither** (Aurorae) — teal outline, dithered pink title band, chunky checker drop-shadow, pixel-art buttons with a misprinted pink ghost | Colors & Themes → Window Decorations |
| Background — no wallpaper image (smaller download); the desktop and lock screen get the old wallpaper's navy, `#131428` | Desktop and Wallpaper |
| Splash screen — dithered sun with block progress | Colors & Themes → Splash Screen |
| Konsole scheme **Riso Dither** | Konsole → Edit Current Profile → Appearance |
| Launcher icon | The Application Launcher button gets the theme's own icon; yours comes back when you uninstall |
| Global theme **Riso Dither** that ties it together | Colors & Themes → Global Theme |

App widgets (buttons, checkboxes) keep the Breeze style, recoloured by the
scheme. Icons stay `breeze-dark`; pixel-ish fonts such as *Departure Mono* or
*Monocraft* (both in the AUR) suit it well for the terminal.

## Notes

- Dither pixels are crisp at 100 % scaling. At fractional scaling (125 %,
  150 %) the SVG dithers get resampled and look softer.
- Blur/contrast are switched off for this Plasma style on purpose: the
  panels are solid ink, like paper.
- Applying the Global Theme from System Settings: leave
  "Desktop and window layout" unchecked so your panels aren't reset.
- `source/` holds the Python that generates every SVG —
  tweak the palette in `palette.py` and run `python3 source/build.py` to rebuild `share/`.

## The bars

Two layouts. **Style 1** (default), one all-in-one bar: a masthead across the top with the launcher, named window buttons, the tray and the date. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock floating at the bottom centre. Switch with `./install.sh --style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh` (Plasma restarts for a moment while it swaps them). `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.

**Clock font:** Space Mono (SIL Open Font License, included in `fonts/`). It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`.
