#!/usr/bin/env bash
# Riso Dither — Plasma 6 theme installer (per-user, no root needed)
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}"
ID=RisoDither
LNF=org.kde.risodither.desktop
STATE="$DATA/riso-dither"
SOLID='#131428'

SKIP_KONSOLE=0
SKIP_WALL=0
export SKIP_LAYOUT=0
export LAYOUT_STYLE=1   # 1: one all-in-one bar, 2: menu bar + dock
want_style=0
export SKIP_FONTS=0
export CLOCK_FONT='Space Mono'
for a in "$@"; do
  if [[ $want_style -eq 1 ]]; then
    [[ "$a" == 1 || "$a" == 2 ]] || { echo "--style takes 1 (all-in-one bar) or 2 (menu bar + dock)"; exit 1; }
    LAYOUT_STYLE="$a"; want_style=0; continue
  fi
  case "$a" in
    --style) want_style=1 ;;
    --style=1|--style=2) LAYOUT_STYLE="${a#--style=}" ;;
    --no-konsole) SKIP_KONSOLE=1 ;;
    --no-wallpaper|--no-background) SKIP_WALL=1 ;;
    --no-layout) export SKIP_LAYOUT=1 ;;
    --no-fonts) export SKIP_FONTS=1 ;;
    -h|--help)
      echo "usage: ./install.sh [--no-konsole] [--no-wallpaper] [--no-layout] [--no-fonts]"; exit 0 ;;
    *) echo "unknown option: $a"; exit 1 ;;
  esac
done

ok()   { printf '  \e[38;2;25;181;173m✓\e[0m %-12s %s\n' "$1" "$2"; }
warn() { printf '  \e[38;2;255;225;77m!\e[0m %-12s %s\n' "$1" "$2"; }

for c in kwriteconfig6 kreadconfig6 plasma-apply-colorscheme plasma-apply-desktoptheme; do
  command -v "$c" >/dev/null 2>&1 || { echo "Missing '$c' — this needs Plasma 6."; exit 1; }
done

printf '\n  \e[38;2;255;72;176mRiso Dither\e[0m for Plasma 6\n\n'

# --- remember what you had, once (re-running install won't overwrite it)
mkdir -p "$STATE"
if [[ ! -f "$STATE/previous.env" ]]; then
  {
    printf 'PREV_COLORS=%q\n'     "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme --default BreezeDark)"
    printf 'PREV_PLASMA=%q\n'     "$(kreadconfig6 --file plasmarc --group Theme --key name --default default)"
    printf 'PREV_DECO_LIB=%q\n'   "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key library --default org.kde.breeze)"
    printf 'PREV_DECO_THEME=%q\n' "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme --default Breeze)"
    printf 'PREV_SPLASH=%q\n'     "$(kreadconfig6 --file ksplashrc --group KSplash --key Theme --default org.kde.breeze.desktop)"
    printf 'PREV_SPLASH_ENGINE=%q\n' "$(kreadconfig6 --file ksplashrc --group KSplash --key Engine --default KSplashQML)"
    printf 'PREV_LNF=%q\n'        "$(kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage --default org.kde.breezedark.desktop)"
  } > "$STATE/previous.env"
  for f in plasma-org.kde.plasma.desktop-appletsrc kscreenlockerrc konsolerc; do
    [[ -f "$CONF/$f" ]] && cp -a "$CONF/$f" "$STATE/$f.bak"
  done
  ok backup "$STATE"
fi

# --- copy theme files
rm -rf "$DATA/plasma/desktoptheme/$ID" "$DATA/aurorae/themes/$ID" \
       "$DATA/plasma/look-and-feel/$LNF" "$DATA/wallpapers/$ID"
mkdir -p "$DATA"
cp -r "$HERE/share/." "$DATA/"
ok files "$DATA"

# --- colors (re-apply trick: switching away and back forces a reload on reinstall)
if [[ "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme)" == "$ID" ]]; then
  plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true
fi
plasma-apply-colorscheme "$ID" >/dev/null && ok colors "$ID"

# --- plasma style (panels, popups, tooltips, task indicators)
plasma-apply-desktoptheme "$ID" >/dev/null && ok "plasma style" "$ID"

# --- window decoration (Aurorae)
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme "__aurorae__svg__$ID"
if command -v qdbus6 >/dev/null 2>&1; then
  timeout 20 qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
else
  timeout 20 dbus-send --session --dest=org.kde.KWin --type=method_call /KWin org.kde.KWin.reconfigure >/dev/null 2>&1 || true
fi
ok decoration "aurorae/$ID"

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
KICKOFF_ICON=assets/risodither-launcher.svg
[[ -f "$HERE/launcher.sh" ]] && source "$HERE/launcher.sh" remember
if [[ -f "$HERE/layout.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/layout.sh" install
fi
[[ -f "$HERE/launcher.sh" ]] && source "$HERE/launcher.sh" set

# --- splash + mark the global theme as current
kwriteconfig6 --file ksplashrc --group KSplash --key Engine KSplashQML
kwriteconfig6 --file ksplashrc --group KSplash --key Theme "$LNF"
kwriteconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage "$LNF"
ok splash "$LNF"

# --- konsole: set ColorScheme on your default profile (copying a system profile to your home first)
if [[ $SKIP_KONSOLE -eq 0 ]]; then
  prof="$(kreadconfig6 --file konsolerc --group 'Desktop Entry' --key DefaultProfile)"
  if [[ -z "$prof" ]]; then
    prof="Riso Dither.profile"
    if [[ ! -f "$DATA/konsole/$prof" ]]; then
      printf '[General]\nName=Riso Dither\nParent=FALLBACK/\n\n[Appearance]\nColorScheme=%s\n' "$ID" > "$DATA/konsole/$prof"
    fi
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
    warn konsole "pick 'Riso Dither' in Konsole → Edit Current Profile → Appearance"
  fi
fi

printf '\n  Done. If a panel still looks old, run:  \e[38;2;255;72;176mplasmashell --replace & disown\e[0m\n'
printf '  Undo everything with ./uninstall.sh\n\n'
