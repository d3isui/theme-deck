# Improbable, a Plasma 6 theme

A comic science-fiction novel, as a desktop: an ordinary man in a dressing gown swept off into space, an electronic guidebook with a big friendly cover, a ship that makes impossible things happen and a towel always within reach. **Guide** is dark (the default) and **Beachtowel** light.

```sh
./install.sh             # Guide
./install.sh beachtowel  # Beachtowel; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a deep-space title band with improbable dots of every size along its foot over a pink and orange towel stripe, the title in Changa. Buttons are friendly rounded gadget keys in teal and orange; the close key is pink. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A few improbable dots bob at the top-right of popups; the bar has three towel stripes along its top. The active app gets a lime wash and a pink mark.
- **Guidebook widget:** a battered handheld guidebook on a striped towel in deep space, its glowing screen showing the time, date and an entry for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card) with a cheerfully unhelpful rating, while a teacup, a flowerpot and a whale-shaped cloud drift past. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "bring a towel, just in case" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Guide `#160f22`, Beachtowel `#f6ecd6`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Changa (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved book's world, look and mood, with no titles, names, characters, quotes or cover art from it.
