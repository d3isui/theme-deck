# Sixfold, a Plasma 6 theme

The thirty-two-bit disc console with the six-button pad, as a desktop: glossy black plastic with a chrome bevel and domed buttons in six colours. **Black** is dark (the default) and **Grey** light, after the earlier pale-grey shell, on a deep blue desktop.

```sh
./install.sh             # Black
./install.sh grey        # Grey; run either again to switch
./install.sh --style 2   # the Mac-style menu bar + dock instead
./uninstall.sh
```

- **Bars:** two layouts. **Style 1** (default), one all-in-one bar along the top: the launcher, your apps, the tray and the date and clock. **Style 2**: a menu bar along the top (the launcher, the app's menus, the tray and the clock) and an app dock at the bottom. Switch with `./install.sh --style 1` or `--style 2` (Theme Deck: press `p`). Your own panels are saved first and come back with `./uninstall.sh`. `./install.sh --no-layout` keeps your panels and just restyles them. Changes you make to the theme's bars aren't kept after uninstalling.
- **Windows:** a glossy black (pale grey) title band with a soft sheen and a chrome hairline, the title in Zen Dots. Buttons are domes: red to close, green to maximise, yellow to minimise. The top-left corner stays clear for each app's own icon.
- **Panel and popups:** Popups have six little domes, three over three, in the top-right corner; the bar has a chrome hairline along its top. The active app gets a blue wash with a blue mark under it.
- **Pad widget:** the clock in Zen Dots over a black pad whose six domed buttons are each ringed by a reading: the lower row processor, memory and graphics load, the upper row video memory, disk and swap (without a graphics card, processor temperature and load take two of those places). Every so often one of the buttons is pressed. Its idle motion follows Plasma's animation speed, so setting that to *Instant* holds it still.
- **Graphics card:** load and video memory come from AMD cards (read from sysfs) and NVIDIA cards (through `nvidia-smi`); if neither is found, those readouts switch to disk and swap.
- **Launcher icon:** the Application Launcher button gets the theme's own icon; yours comes back when you uninstall. Keep yours with `./install.sh --no-orb`.
- **Konsole schemes** and an "insert disc" splash.
- **Background:** no wallpaper images, to keep the download small. The desktop and lock screen get one plain colour that suits it (Black `#151518`, Grey `#24489c`). Pick any wallpaper you like afterwards; nothing depends on it.

**Fonts:** Zen Dots (SIL Open Font License, included in `fonts/`) for the clock, the widget and window titles. No other theme in the deck uses it. It's copied to `~/.local/share/fonts` only if you don't already have it, and removed again by `./uninstall.sh`. Skip it with `./install.sh --no-fonts`. Window titles switch to it after your next login.

**Just the vibe:** inspired by a games console's colours and hardware, with no names, logos or artwork from it.
