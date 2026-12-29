# Feather, a Plasma 6 theme

A kind, simple man telling his whole life story on a bus-stop bench, as a desktop: a white feather drifting on a blue sky, a park bench, a box of chocolates, a ping-pong paddle and a long straight road. **Bench** is light (the default) and **Bayou** dark.

```sh
./install.sh             # Bench
./install.sh bayou       # Bayou; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a sky-pale title band with a row of chocolates in paper cups along its foot, the title in Domine. Buttons are chocolates seen from above; the close one is wrapped in red foil. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** A small white feather drifts at the top-right of popups; the bar has park green and sky blue along its top. The active app gets a sky wash and a red mark.
- **Bench widget:** a park bench under a soft blue sky with a white feather drifting on the breeze, an open box of twelve chocolates eaten as fast as the processor works, worn running shoes under the bench, a bus-stop sign with the time, and memory, graphics load, video memory (disk and swap if there's no graphics card), load and uptime below. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "a long way to run" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Bench `#96c8ec`, Bayou `#1a2220`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Domine (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved film's poster, look and mood, with no titles, names, logos, characters, quotes or stills from it.
