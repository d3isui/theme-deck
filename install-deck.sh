#!/usr/bin/env bash
# Installs the `themes` command and imports theme packages.
#   ./install-deck.sh                 imports every theme in packs/ (or theme tarballs found here or in ~/Downloads)
#   ./install-deck.sh DIR_OR_FILE...  imports from wherever you keep them
#   --no-font-library                 don't install the deck's ~300 fonts for every app (the picker still has them)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN="$HOME/.local/bin"
mkdir -p "$BIN"
install -m 755 "$HERE/themes" "$BIN/themes"
echo "  installed $BIN/themes"
# the picker window, its preview pictures and a launcher entry
DECK="${XDG_DATA_HOME:-$HOME/.local/share}/theme-deck"
mkdir -p "$DECK/gui" "$DECK/previews"
for q in "$HERE"/gui/*.qml; do [[ -f "$q" ]] && install -m 644 "$q" "$DECK/gui/$(basename "$q")"; done
[[ -f "$HERE/tags.tsv" ]] && install -m 644 "$HERE/tags.tsv" "$DECK/tags.tsv"   # colour, mood and inspired-by tags for the picker's filters
if [[ -d "$HERE/previews" ]]; then cp "$HERE"/previews/*.jpg "$HERE"/previews/*.png "$HERE"/previews/*.json "$DECK/previews/" 2>/dev/null || true; fi
APPS="${XDG_DATA_HOME:-$HOME/.local/share}/applications"; mkdir -p "$APPS"
cat > "$APPS/theme-deck.desktop" <<DESK
[Desktop Entry]
Type=Application
Name=Theme Deck
GenericName=Theme Picker
Comment=Switch between the Plasma themes in your Theme Deck library
Exec=$BIN/themes gui
Icon=preferences-desktop-theme-global
Categories=Settings;DesktopSettings;Qt;KDE;
Keywords=theme;plasma;look;style;
DESK
echo "  installed the picker (Theme Deck in your app menu, or: themes gui)"

srcs=(); FONTLIB_INSTALL=1
for a in "$@"; do case "$a" in --no-font-library) FONTLIB_INSTALL=0 ;; *) srcs+=("$a") ;; esac; done
if [[ ${#srcs[@]} -eq 0 ]]; then
  if [[ -d "$HERE/packs" ]]; then srcs=("$HERE/packs"); else srcs=("$HERE" "$HOME/Downloads"); fi   # a git checkout has them all in packs/
fi
names="RisoDither Ma FrutigerAero Orrery Liquid Polygon94 Mode7 MidnightRun Highmoor Magia Bayside Clay Blueprint Bauhaus Mainframe Herbarium Sorbet Graphite Lime Tidepool Bokeh Timeline WildEncounter Candyroll Ready Americana Mobile StillLife Colorfield Cutout Formwork Guardrail Subway OceanDrive Newborn Skyport Joyride Pyramid DoubleTake Stencil Stitched Casket Splatter Vigil SugarRush Scenecore Undertow Fogbound Ransom Exfil Wyvern Canopy Squadron Puffstar Gangplank Stairwell Bullpen Ensemble Lamplight Paperback Screentone Breakcore Payphone Cheshire Ironcrown Takeover Culdesac Monologue Tendril Labcoat Scythe Cryptid Heartburst Trenchcoat Vortex Jewelbox Nemes Umbral Uplink Nullhex Starshard Plusmark Pawprint Doomscroll Vectorline Redline Sortie Critical Mirrorplate Buttertoast Labelmaker Hustle Doublewide Parry Revenge Drive Tagteam Thornwork Verdigris Mulberry Rosewater Loam Terrarium Kotatsu Frontload Quartet Concave Sixfold Daydream Monolith Ribbon Reactor Quadrant Trident Lunchbox Plaza Tandem Linefall Attache Regrowth Crowbar Plateau Contract Styx Glade Courtyard Relay Bathysphere Freeway Lonestone Runestone Coinop Ghillie Sector Bounty Brimstone Barrow Ringfall Covert Ledger Timegate Hilltop Belfry Gaslamp Alert Testbed Fortune Pilgrim Gelworks Bonfire Curtaincall Swarm Pitlane Augment Starfarer Aria Precinct Moth Encore Kickflip Sanctum Cascade Crateyard Static Downpour Marionette Snowglobe Vigilante Successor Spiral Verdict Beacon Remembrance Greenhill Dimenovel Tatami Standoff Riders Chateau Feather Soapbar Scaffold Dreamfold Intertitle Redsauce Wormhole Doorframe Ward Scrawl Lamppost Wingbell Mothwing Rainbanner Routine Furlough Mercy Upriver Darkroom Gladheart Nightshift Quicksilver Twinsun Clocktower Pasteup Bathhouse Nocturne Layover Wheatfield Vacancy Telephoto Firefly Courtship Northlight Improbable Bluefire Knothole Honeypot Overseen Wintergate Governess Redtape Moorland Poppyfield Covehouse Carousel Riverbank Marshlight Hearthside Mandolin Samovar Redclay Pulsar Crosswalk Refract Bassinet Whiteshirt Soilfunk Bassbreak Boardwalk Swimhook Popfruit Celebration Promqueen Brassband Sourzest Blockfaded Windowsill Slagheap Inkflag Millpond Outrider Lakeshrine Redstring Blackledger Gambitcrown Scrollrun Duskgate Wispgate Redtrail Aurablast Wirehum"
found=()
for s in "${srcs[@]}"; do
  if [[ -f "$s" ]]; then found+=("$s"); continue; fi
  [[ -d "$s" ]] || continue
  for n in $names; do
    [[ -f "$s/$n.tar.gz" ]] && found+=("$s/$n.tar.gz")
    [[ -f "$s/$n/install.sh" ]] && found+=("$s/$n")
  done
done
if [[ ${#found[@]} -gt 0 ]]; then "$BIN/themes" add "${found[@]}"
else echo "  no theme packages found; later:  themes add ~/path/to/*.tar.gz"; fi

# the font library: ~200 open-licence families plus every theme's own fonts, ready to pick for any theme.
# Installed for every app unless you said no (here, or earlier with  themes font library off).
if [[ -d "$HERE/fontlib/files" ]]; then
  mkdir -p "$DECK/fontlib"
  rm -rf "${DECK:?}/fontlib/files"; cp -r "$HERE/fontlib/files" "$DECK/fontlib/"; cp "$HERE/fontlib/index.tsv" "$HERE/fontlib/README.txt" "$DECK/fontlib/" 2>/dev/null || true
  [[ $FONTLIB_INSTALL -eq 0 ]] && touch "$DECK/.fontlib-off"
  if [[ -f "$DECK/.fontlib-off" ]]; then
    echo "  font library ready in the picker (not installed for other apps:  themes font library on)"
  else
    "$BIN/themes" font library on | sed 's/^ *//; s/^/  /'
  fi
fi

case ":$PATH:" in
  *":$BIN:"*) ;;
  *) echo
     echo "  $BIN isn't on your PATH yet. For fish:  fish_add_path ~/.local/bin"
     echo "  For bash/zsh: add  export PATH=\"\$HOME/.local/bin:\$PATH\"  to your rc file." ;;
esac
echo
echo "  Run:  themes"
