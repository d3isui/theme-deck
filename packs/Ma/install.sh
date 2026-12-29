#!/usr/bin/env bash
# Ma — Plasma 6 theme installer (per-user, no root needed)
#   ./install.sh          dark  (sumi)
#   ./install.sh washi    light (washi)
# Run again with the other name to switch variants.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}"
STATE="$DATA/ma-theme"

VARIANT=sumi
SKIP_KONSOLE=0
SKIP_WALL=0
export SKIP_LAYOUT=0
export LAYOUT_STYLE=1   # 1: one all-in-one bar, 2: menu bar + dock
want_style=0
export SKIP_FONTS=0
export CLOCK_FONT='Zen Kaku Gothic New'
for a in "$@"; do
  if [[ $want_style -eq 1 ]]; then
    [[ "$a" == 1 || "$a" == 2 ]] || { echo "--style takes 1 (all-in-one bar) or 2 (menu bar + dock)"; exit 1; }
    LAYOUT_STYLE="$a"; want_style=0; continue
  fi
  case "$a" in
    --style) want_style=1 ;;
    --style=1|--style=2) LAYOUT_STYLE="${a#--style=}" ;;
    sumi|dark) VARIANT=sumi ;;
    washi|light) VARIANT=washi ;;
    --no-konsole) SKIP_KONSOLE=1 ;;
    --no-wallpaper|--no-background) SKIP_WALL=1 ;;
    --no-layout) export SKIP_LAYOUT=1 ;;
    --no-fonts) export SKIP_FONTS=1 ;;
    -h|--help) echo "usage: ./install.sh [sumi|washi] [--style 1|2] [--no-konsole] [--no-wallpaper] [--no-layout] [--no-fonts]"; exit 0 ;;
    *) echo "unknown option: $a"; exit 1 ;;
  esac
done

if [[ $VARIANT == sumi ]]; then ID=MaSumi; ICONS=breeze-dark; else ID=MaWashi; ICONS=breeze; fi
LNF="org.kde.ma.$VARIANT.desktop"
if [[ $ID == MaSumi ]]; then SOLID='#16171b'; else SOLID='#ebe6dd'; fi

ok()   { printf '  \e[38;2;224;85;58m·\e[0m %-13s %s\n' "$1" "$2"; }
warn() { printf '  \e[38;2;212;165;74m!\e[0m %-13s %s\n' "$1" "$2"; }

for c in kwriteconfig6 kreadconfig6 plasma-apply-colorscheme plasma-apply-desktoptheme; do
  command -v "$c" >/dev/null 2>&1 || { echo "Missing '$c' — this needs Plasma 6."; exit 1; }
done

printf '\n  Ma \e[2m(%s)\e[0m for Plasma 6\n\n' "$VARIANT"

# --- remember what you had, once (switching variants won't overwrite it)
mkdir -p "$STATE"
if [[ ! -f "$STATE/previous.env" ]]; then
  {
    printf 'PREV_COLORS=%q\n'        "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme --default BreezeDark)"
    printf 'PREV_PLASMA=%q\n'        "$(kreadconfig6 --file plasmarc --group Theme --key name --default default)"
    printf 'PREV_DECO_LIB=%q\n'      "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key library --default org.kde.breeze)"
    printf 'PREV_DECO_THEME=%q\n'    "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme --default Breeze)"
    printf 'PREV_SPLASH=%q\n'        "$(kreadconfig6 --file ksplashrc --group KSplash --key Theme --default org.kde.breeze.desktop)"
    printf 'PREV_SPLASH_ENGINE=%q\n' "$(kreadconfig6 --file ksplashrc --group KSplash --key Engine --default KSplashQML)"
    printf 'PREV_LNF=%q\n'           "$(kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage --default org.kde.breezedark.desktop)"
    printf 'PREV_ICONS=%q\n'         "$(kreadconfig6 --file kdeglobals --group Icons --key Theme --default breeze)"
  } > "$STATE/previous.env"
  for f in plasma-org.kde.plasma.desktop-appletsrc kscreenlockerrc konsolerc; do
    [[ -f "$CONF/$f" ]] && cp -a "$CONF/$f" "$STATE/$f.bak"
  done
  ok backup "$STATE"
fi

# --- copy theme files (both variants; cheap, and lets System Settings switch too)
rm -rf "$DATA/plasma/desktoptheme/Ma" "$DATA/aurorae/themes/MaSumi" "$DATA/aurorae/themes/MaWashi" \
       "$DATA/plasma/look-and-feel/org.kde.ma.sumi.desktop" "$DATA/plasma/look-and-feel/org.kde.ma.washi.desktop" \
       "$DATA/wallpapers/MaSumi" "$DATA/wallpapers/MaWashi"
mkdir -p "$DATA"
cp -r "$HERE/share/." "$DATA/"
ok files "$DATA"

# --- colours
if [[ "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme)" == "$ID" ]]; then
  plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true   # force a reload on reinstall
fi
plasma-apply-colorscheme "$ID" >/dev/null && ok colours "$ID"

# --- plasma style (follows the colour scheme, so one style serves both variants)
if [[ "$(kreadconfig6 --file plasmarc --group Theme --key name)" == "Ma" ]]; then
  plasma-apply-desktoptheme default >/dev/null 2>&1 || true
fi
plasma-apply-desktoptheme Ma >/dev/null && ok "plasma style" "Ma"

# --- window decoration
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme "__aurorae__svg__$ID"
if command -v qdbus6 >/dev/null 2>&1; then
  timeout 20 qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
else
  timeout 20 dbus-send --session --dest=org.kde.KWin --type=method_call /KWin org.kde.KWin.reconfigure >/dev/null 2>&1 || true
fi
ok decoration "aurorae/$ID"

# --- icons: only swap between breeze / breeze-dark; any other icon theme is left alone
cur_icons="$(kreadconfig6 --file kdeglobals --group Icons --key Theme --default breeze)"
if [[ "$cur_icons" == breeze || "$cur_icons" == breeze-dark ]] && [[ "$cur_icons" != "$ICONS" ]]; then
  changer=""
  for p in /usr/lib/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons; do
    [[ -x "$p" ]] && { changer="$p"; break; }
  done
  if [[ -n "$changer" ]]; then "$changer" "$ICONS" >/dev/null 2>&1 || true
  else kwriteconfig6 --file kdeglobals --group Icons --key Theme "$ICONS"; fi
  ok icons "$ICONS"
fi

# --- background: one solid colour on every desktop and the lock screen (no image files)
if [[ $SKIP_WALL -eq 0 ]]; then
  h="${SOLID#\#}"; rgb="$((16#${h:0:2})),$((16#${h:2:2})),$((16#${h:4:2}))"
  _bgjs="desktops().forEach(function (d) { d.wallpaperPlugin = \"org.kde.color\"; d.currentConfigGroup = [\"Wallpaper\", \"org.kde.color\", \"General\"]; d.writeConfig(\"Color\", \"$rgb\"); });"
  if { command -v qdbus6 >/dev/null 2>&1 && timeout 20 qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$_bgjs" >/dev/null 2>&1; } || \
     timeout 20 dbus-send --session --print-reply=literal --dest=org.kde.plasmashell --type=method_call /PlasmaShell org.kde.PlasmaShell.evaluateScript "string:$_bgjs" >/dev/null 2>&1; then
    ok background "$SOLID"
  else
    warn background "right-click the desktop → Desktop and Wallpaper → Plain Color → $SOLID"
  fi
  kwriteconfig6 --file kscreenlockerrc --group Greeter --key WallpaperPlugin org.kde.color
  kwriteconfig6 --file kscreenlockerrc --group Greeter --group Wallpaper --group org.kde.color --group General --key Color "$rgb"
fi

# --- bundled clock font (skipped if you already have it; ./install.sh --no-fonts skips it too)
if [[ -f "$HERE/fonts.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/fonts.sh" install
fi

# --- the theme's own bars (your panels were backed up above; ./install.sh --no-layout keeps them)
[[ $want_style -eq 0 ]] || { echo "--style takes 1 or 2"; exit 1; }
KICKOFF_ICON=assets/ma-launcher.svg
[[ -f "$HERE/launcher.sh" ]] && source "$HERE/launcher.sh" remember
if [[ -f "$HERE/layout.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/layout.sh" install
fi
[[ -f "$HERE/launcher.sh" ]] && source "$HERE/launcher.sh" set

# --- splash + global theme marker
kwriteconfig6 --file ksplashrc --group KSplash --key Engine KSplashQML
kwriteconfig6 --file ksplashrc --group KSplash --key Theme "$LNF"
kwriteconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage "$LNF"
ok splash "$LNF"

# --- konsole: set the scheme on your default profile (a system profile is copied to your home first)
if [[ $SKIP_KONSOLE -eq 0 ]]; then
  prof="$(kreadconfig6 --file konsolerc --group 'Desktop Entry' --key DefaultProfile)"
  if [[ -z "$prof" ]]; then
    prof="Ma.profile"
    [[ -f "$DATA/konsole/$prof" ]] || printf '[General]\nName=Ma\nParent=FALLBACK/\n' > "$DATA/konsole/$prof"
    kwriteconfig6 --file konsolerc --group 'Desktop Entry' --key DefaultProfile "$prof"
    echo "CREATED_PROFILE=1" >> "$STATE/previous.env"
  elif [[ ! -f "$DATA/konsole/$prof" ]]; then
    for d in /usr/share/konsole /usr/local/share/konsole; do
      if [[ -f "$d/$prof" ]]; then cp "$d/$prof" "$DATA/konsole/$prof"; echo "COPIED_PROFILE=$(printf %q "$prof")" >> "$STATE/previous.env"; break; fi
    done
  fi
  if [[ -f "$DATA/konsole/$prof" ]]; then
    grep -q '^PREV_KONSOLE_SCHEME=' "$STATE/previous.env" || \
      printf 'PREV_KONSOLE_PROFILE=%q\nPREV_KONSOLE_SCHEME=%q\n' "$prof" \
        "$(kreadconfig6 --file "$DATA/konsole/$prof" --group Appearance --key ColorScheme)" >> "$STATE/previous.env"
    kwriteconfig6 --file "$DATA/konsole/$prof" --group Appearance --key ColorScheme "$ID"
    ok konsole "$prof (new windows)"
  else
    warn konsole "pick 'Ma ${VARIANT^}' in Konsole → Edit Current Profile → Appearance"
  fi
fi

printf '\n  Done. If a panel still looks old:  plasmashell --replace & disown\n'
printf '  Switch variant: ./install.sh %s    Undo: ./uninstall.sh\n\n' "$([[ $VARIANT == sumi ]] && echo washi || echo sumi)"
