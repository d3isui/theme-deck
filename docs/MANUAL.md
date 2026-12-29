# Theme Deck manual

How the picker, the `themes` command, fonts, bars and restoring work. For installing, see the [README](../README.md).

**Picker:** open **Theme Deck** from your app menu (or run `themes gui`). Every
theme is a card with a preview of its desktop and its launcher icon; click one to
see it larger with its description, pick the light or dark version and the bars you
want, then press **Apply** (or double-click the card). **Restore my desktop** puts
your own setup back. The picker runs the same commands as the terminal deck, so
both always agree about what's installed. It needs Qt 6's `qml` runner, which comes
with Plasma.

**Font preview:** the picker's **Fonts** section shows the selected theme's window
title bar with your own text in the theme's title font, at its real size and weight,
plus its clock font with a character sample. Type any title to try it. The fonts are
loaded straight from the theme's files, so you can compare fonts across themes
without applying anything or logging out.

**Window title bars:** every theme keeps the top-left corner of its title bar clear
for the app's own icon, which KWin shows there. Theme ornaments stay out of that
space, and the small extra buttons beside it (on all desktops, keep above or below,
shade, help) are drawn as quiet glyphs in the title colour. They only light up when
you point at them, so the app icon stays the first thing you see.

**Favourites:** bookmark the themes you like best with the ♡ on any card (it shows
when you point at a card, and stays as a ♥ on your favourites), the **Add to
favourites** button by the theme's name, or `F`. They line up in the **Favourites**
row along the top of the picker, in the order you added them: click one to look at
it, double-click to switch. The terminal menu lists them first too, and they're kept
in `~/.local/share/theme-deck/favorites`, so the picker and the terminal always
agree, and reinstalling the deck or restoring your desktop keeps them.

**Filters:** the **Filters** panel above the cards narrows the deck three ways:
**Inspired by** (games, movies, books, albums, anime, consoles or the deck's own
originals), **Mood** (cozy, moody, neon, retro, nature, space, minimal, playful,
elegant, spooky, Japanese, action) and **Colour** (twelve swatches, from each theme's
accent and background). Pick several in one row to widen it, in different rows to
narrow it; each chip shows how many themes it would leave, and **Clear** resets the
lot. The search box also matches these tags (try "neon" or "teal"). The **Filters**
button hides the panel, and the **Card size** slider makes the cards bigger or smaller;
both are remembered.

**Big previews:** click the picture in the detail pane, or press `Space` on a card,
for a large preview of the whole desktop. `←`/`→` step through the themes you're
filtered to, `V` switches between the dark and light versions, `T` shows the title bar
and buttons close up, `Z` (or a double-click) shows the picture at its own size so you
can drag around it, `F` favourites, `Enter` applies and `Esc` closes.

**Fonts:** every theme sets up to three fonts: the window titles, the panel clock and
its desktop widget. Don't like one? Pick **Choose fonts → Change…** in the picker and
choose any of about **380 fonts**, each shown as a live sample: the deck's own library
of 128 open-licence families (sans, serif, display, handwriting and monospace), every
font another theme brings, fonts of your own (**Add your own fonts…** takes .ttf, .otf,
.ttc or a .zip) and anything already installed. Each row also has a **size** (points
for titles and the clock, a percentage for the widget, which scales the whole widget)
and **Bold**. Choices are kept per theme and put back every time you apply it; on the
theme that's on, they show up straight away (window titles may need a fresh login for
a font you've only just added). **↺** or **Reset all** goes back to the theme's own.
The library is installed for all your apps in `~/.local/share/fonts/theme-deck-library`;
`themes font library off` takes it out again (the picker can still use it, copying in
just the fonts you pick), and `./install-deck.sh --no-font-library` skips it to begin with.

**Widget motion:** readings glide to each new value instead of jumping, and every
widget has one small idle touch (a blink, a glint, a sway) that plays briefly every
few seconds. Both follow Plasma's animation speed: set it to *Instant* (System
Settings → Workspace Behavior → General Behavior) and the widgets hold still.

**Launcher icons:** every theme puts its own icon on the Application Launcher (the
button where the Start menu would be). Your own icon comes back when you switch
away or restore.

**Menu:** ↑/↓ (or j/k) pick a theme, ←/→ (or Tab) flip light/dark, Enter
applies, `f` adds or removes a favourite (your favourites are listed first, under ♥), `p` cycles the bars (the theme's default → style 1 → style 2 → keep mine), `r` restores your original desktop, `q` quits. The right side
previews the theme's colours and its terminal palette.

**Commands**

```sh
themes gui                    # the picker window
themes list                   # ★ marks the current theme, ♥ your favourites
themes fav orrery             # add a favourite (themes unfav orrery takes it out)
themes favs                   # just your favourites
themes font                   # the current theme's fonts, and what you changed
themes font list serif        # search the fonts (--sans --serif --display --hand --mono)
themes font clock "Gloock" 16 --bold    # swap the clock font, size in points
themes font title "Space Grotesk" 12    # window titles
themes font widget Lora 120%  # the widget's font and size
themes font clock Gloock --theme orrery # set it for a theme that isn't on
themes font reset             # back to the theme's own (or: reset clock)
themes font add ~/Downloads/MyFont.otf  # bring your own (.ttf .otf .ttc, folders, .zip)
themes apply orrery night     # light/dark/day/night/etc. all work
themes apply neuro            # names can be shortened
themes restore                # back to your pre-theme desktop
themes style 1                # every theme as one all-in-one bar
themes style 2                # every theme as a menu bar on top + an app dock
themes style theme            # each theme's own default again
themes panels keep            # never touch my panels
themes add ~/Downloads/*.tar.gz
```

**How switching works:** before installing the next theme, it uninstalls
every installed theme, newest first. So each theme's backup always points
at your original setup, and no widgets, fastfetch config or fonts get left
behind. Going straight from one theme to another doesn't put your own panels up
in between: the old theme hands its saved copy of them to the new one, which swaps
its bars in without restarting Plasma (if the new bars can't go in, your own panels
come back from that copy). So a switch only takes a couple of seconds.

**Bars:** every theme comes in two layouts. **Style 1** is one all-in-one bar
(launcher, apps, tray and clock) along the top or bottom. **Style 2** is a menu
bar along the top (launcher, the app's menus, tray and clock) with an app dock at
the bottom, like a Mac. Each theme has a default (Bayside, Highmoor, Tidepool,
Wild Encounter, Newborn, Pyramid, Casket, Exfil, Puffstar, Ensemble, Cheshire, Monologue, Heartburst, Jewelbox, Plusmark, Sortie, Hustle, Tagteam, Rosewater, Daydream, Ribbon, Tandem, Plateau, Relay, Bathysphere, Sector, Timegate, Testbed, Gelworks, Augment, Cascade, Soapbar, Wormhole, Nightshift, Layover, Improbable, Mandolin, Refract, Inkflag, Gambitcrown and Redtrail start as style 2, the rest as style 1); `themes style 1` or `2`
uses that style for every theme instead. No theme uses a side bar. Your own panels
are saved first and come back on restore, or whenever you switch with the bars set
to `keep`. Plasma restarts for a moment when your own panels come back. Changes you make
to a theme's bars aren't kept when you switch away.

**Backgrounds:** themes don't ship wallpaper images any more, so the packages are
small. Each one sets a plain colour taken from its old wallpaper on the desktop and
the lock screen. Set any wallpaper you like afterwards; restoring puts yours back.

Themes live in `~/.local/share/theme-deck/library`.
