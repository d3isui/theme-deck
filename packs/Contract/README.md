# Contract, a Plasma 6 theme

A monster hunter's life on the road, as a desktop: contracts nailed to a village notice board, aged parchment and iron ink, a silver blade and a steel one, a blood-red vitality bar in a silver frame and the cold moonlight of a haunted crossroads. **Notice** is light (the default), parchment, and **Moonlit** dark.

```sh
./install.sh             # Notice
./install.sh moonlit     # Moonlit; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a parchment (charcoal) title band over a blood-red vitality bar in a fine silver frame, the title in calligraphic Almendra. Buttons are struck silver medallions; the close one is enamelled blood red. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups are notices nailed up at their top corners; the bar has a silver hairline over a blood-red line along its top. The active app gets a red wash and mark.
- **Board widget:** a village notice board with the time carved into its sign and four parchment notices nailed to the planks for processor, memory, graphics load and video memory used / total (disk and swap if there's no graphics card), each saying how pressing it is, with a red wax seal on the worst. Now and then a notice lifts in the wind. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "coin on delivery" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Notice `#4a3626`, Moonlit `#16181c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Almendra (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a much-loved game's box art, HUD and mood, with no names, logos, characters or artwork from it.
