# Daydream, a Plasma 6 theme

The last white console of the century, as a desktop: soft off-white plastic, pale greys, a little memory unit with a pale LCD, and a warm orange spiralling through everything. **Shell** is light, on an orange desktop, and **Tide** dark, in the deep blue of the European box.

```sh
./install.sh             # Shell
./install.sh tide        # Tide; run either again to switch
./install.sh --style 1   # the all-in-one bar instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1**, one all-in-one bar floating at the bottom, sized to fit and centred: the launcher, your apps, the tray and the date and clock. **Style 2** (default): a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a soft white (deep blue in Tide) title band with an orange (blue) line along its foot, the title in Varela Round. Buttons are white domes ringed in colour: red to close, green to maximise, yellow to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have three nested orange arcs in the top-right corner. The active app gets an orange (blue) wash with a mark under it.
- **Unit widget:** a little white memory unit. Its pale LCD shows the time in chunky pixel figures, four pixel bars for processor, memory, graphics load and video memory (disk and swap if there's no graphics card), and a tiny resident who blinks and glances about; the readings are spelled out under the screen. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and a "drifting off" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Shell `#e95f24`, Tide `#163c7e`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Varela Round (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
