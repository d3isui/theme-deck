#!/usr/bin/env bash
# Plasma 6 theme installer (per-user, no root). Everything theme-specific is in theme.env.
#   ./install.sh [variant] [--style 1|2] [--no-widgets] [--no-konsole] [--no-wallpaper] [--no-fonts] [--no-orb] [--no-layout]
#   --style 1: one all-in-one bar    --style 2: a menu bar on top and an app dock at the bottom
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}"
# shellcheck disable=SC1091
source "$HERE/theme.env"
: "${VARIANTS:?}" "${DEFAULT:?}" "${SLUG:?}" "${THEME:?}" "${OWNED:?}"
STATE="$DATA/$SLUG-theme"

VARIANT="$DEFAULT"
SKIP_WIDGETS=0 SKIP_KONSOLE=0 SKIP_WALL=0 SKIP_ORB=0
export SKIP_FONTS=0
export SKIP_LAYOUT=0   # read by theme hooks
export LAYOUT_STYLE="${LAYOUT_STYLE_DEFAULT:-1}"
want_style=0
for a in "$@"; do
  if [[ $want_style -eq 1 ]]; then
    [[ "$a" == 1 || "$a" == 2 ]] || { echo "--style takes 1 (all-in-one bar) or 2 (menu bar + dock)"; exit 1; }
    LAYOUT_STYLE="$a"; want_style=0; continue
  fi
  case "$a" in
    --style) want_style=1 ;;
    --style=1|--style=2) LAYOUT_STYLE="${a#--style=}" ;;
    --no-widgets) SKIP_WIDGETS=1 ;;
    --no-konsole) SKIP_KONSOLE=1 ;;
    --no-wallpaper|--no-background) SKIP_WALL=1 ;;
    --no-fonts) export SKIP_FONTS=1 ;;
    --no-orb) SKIP_ORB=1 ;;
    --no-layout) export SKIP_LAYOUT=1 ;;
    -h|--help) echo "usage: ./install.sh [${VARIANTS// /|}] [--style 1|2] [--no-widgets] [--no-konsole] [--no-wallpaper] [--no-fonts] [--no-orb] [--no-layout]"; exit 0 ;;
    -*) echo "unknown option: $a"; exit 1 ;;
    *)
      v="$a"
      for al in ${ALIASES:-}; do [[ "${al%%=*}" == "$a" ]] && v="${al#*=}"; done
      [[ " $VARIANTS " == *" $v "* ]] || { echo "unknown variant: $a (choose: $VARIANTS)"; exit 1; }
      VARIANT="$v" ;;
  esac
done
[[ $want_style -eq 0 ]] || { echo "--style takes 1 (all-in-one bar) or 2 (menu bar + dock)"; exit 1; }

get() { local n="V_${VARIANT}_$1"; printf '%s' "${!n:-}"; }
COLORS="$(get COLORS)"; PLASMA="$(get PLASMA)"; DECO="$(get DECO)"; LNF="$(get LNF)"
SOLID="$(get SOLID)"; KONS="$(get KONSOLE)"; ICONS="$(get ICONS)"; LABEL="$(get LABEL)"

ok()   { printf '  \e[1m·\e[0m %-13s %s\n' "$1" "$2"; }
warn() { printf '  \e[33m!\e[0m %-13s %s\n' "$1" "$2"; }
qd() { command -v qdbus6 >/dev/null 2>&1; }
shell_js() {
  if qd; then timeout 20 qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$1"
  else timeout 20 dbus-send --session --print-reply=literal --dest=org.kde.plasmashell --type=method_call /PlasmaShell \
         org.kde.PlasmaShell.evaluateScript "string:$1"; fi
}
kwin_reload() {
  if qd; then timeout 20 qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
  else timeout 20 dbus-send --session --dest=org.kde.KWin --type=method_call /KWin org.kde.KWin.reconfigure >/dev/null 2>&1 || true; fi
}

for c in kwriteconfig6 kreadconfig6 plasma-apply-colorscheme plasma-apply-desktoptheme; do
  command -v "$c" >/dev/null 2>&1 || { echo "Missing '$c' — this needs Plasma 6."; exit 1; }
done

printf '\n  \e[1m%s\e[0m · %s\n\n' "$THEME" "$LABEL"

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
    printf 'PREV_WMFONT=%q\n'        "$(kreadconfig6 --file kdeglobals --group WM --key activeFont)"
  } > "$STATE/previous.env"
  for f in plasma-org.kde.plasma.desktop-appletsrc kscreenlockerrc konsolerc; do
    [[ -f "$CONF/$f" ]] && cp -a "$CONF/$f" "$STATE/$f.bak"
  done
  ok backup "$STATE"
fi

# --- files (plasmoids go through kpackagetool6 below)
for p in $OWNED; do rm -rf "${DATA:?}/$p"; done
( cd "$HERE/share" && find . -path ./plasma/plasmoids -prune -o -type f -print ) | while read -r f; do
  mkdir -p "$DATA/$(dirname "$f")"; cp "$HERE/share/$f" "$DATA/$f"
done
ok files "$DATA"

# --- bundled fonts (clock / title); skipped if you already have the family
if [[ -f "$HERE/fonts.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/fonts.sh" install
fi
if [[ -n "${WM_FONT:-}" && $SKIP_FONTS -eq 0 ]]; then
  if fc-list 2>/dev/null | grep -i "${WM_FONT%%,*}" >/dev/null; then   # no -q (pipefail)
    kwriteconfig6 --file kdeglobals --group WM --key activeFont "$WM_FONT"
    ok "title font" "${WM_FONT%%,*}"
  else
    warn "title font" "${WM_FONT%%,*} not available; keeping yours"
  fi
fi

# --- colours / plasma style / decoration
if [[ "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme)" == "$COLORS" ]]; then
  plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true
fi
plasma-apply-colorscheme "$COLORS" >/dev/null && ok colours "$COLORS"
if [[ "$(kreadconfig6 --file plasmarc --group Theme --key name)" == "$PLASMA" ]]; then
  plasma-apply-desktoptheme default >/dev/null 2>&1 || true
fi
plasma-apply-desktoptheme "$PLASMA" >/dev/null && ok "plasma style" "$PLASMA"
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme "__aurorae__svg__$DECO"
kwin_reload
ok decoration "$DECO"

# --- icons: only flip between breeze / breeze-dark; other icon themes are left alone
cur_icons="$(kreadconfig6 --file kdeglobals --group Icons --key Theme --default breeze)"
if [[ -n "$ICONS" && ( "$cur_icons" == breeze || "$cur_icons" == breeze-dark ) && "$cur_icons" != "$ICONS" ]]; then
  changer=""
  for p in /usr/lib/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons; do
    [[ -x "$p" ]] && { changer="$p"; break; }
  done
  if [[ -n "$changer" ]]; then "$changer" "$ICONS" >/dev/null 2>&1 || true
  else kwriteconfig6 --file kdeglobals --group Icons --key Theme "$ICONS"; fi
  ok icons "$ICONS"
fi

# --- background: one solid colour on every desktop and the lock screen (no image files)
if [[ $SKIP_WALL -eq 0 && -n "$SOLID" ]]; then
  h="${SOLID#\#}"; rgb="$((16#${h:0:2})),$((16#${h:2:2})),$((16#${h:4:2}))"
  if shell_js "desktops().forEach(function (d) { d.wallpaperPlugin = \"org.kde.color\"; d.currentConfigGroup = [\"Wallpaper\", \"org.kde.color\", \"General\"]; d.writeConfig(\"Color\", \"$rgb\"); });" >/dev/null 2>&1; then
    ok background "$SOLID"
  else warn background "right-click the desktop → Desktop and Wallpaper → Plain Color → $SOLID"; fi
  kwriteconfig6 --file kscreenlockerrc --group Greeter --key WallpaperPlugin org.kde.color
  kwriteconfig6 --file kscreenlockerrc --group Greeter --group Wallpaper --group org.kde.color --group General --key Color "$rgb"
fi

# --- splash + global theme marker
kwriteconfig6 --file ksplashrc --group KSplash --key Engine KSplashQML
kwriteconfig6 --file ksplashrc --group KSplash --key Theme "$LNF"
kwriteconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage "$LNF"
ok splash "$LNF"

# --- remember your launcher icon before anything touches the panels
if [[ $SKIP_ORB -eq 0 && -n "${KICKOFF_ICON:-}" ]] && ! grep -q '^PREV_KICKOFF=' "$STATE/previous.env"; then
  prevk="$(shell_js 'var r = ""; panels().forEach(function (p) { p.widgets("org.kde.plasma.kickoff").forEach(function (w) { w.currentConfigGroup = ["General"]; if (!r) r = w.readConfig("icon", "start-here-kde-symbolic"); }); }); print(r);' 2>/dev/null | tail -n1 | sed 's/^[[:space:]]*//; s/[[:space:]]*$//' || true)"
  printf 'PREV_KICKOFF=%q\n' "${prevk:-start-here-kde-symbolic}" >> "$STATE/previous.env"
fi

# --- the theme's own bars (layout.sh saves nothing itself: your panels were backed up above)
if [[ -f "$HERE/layout.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/layout.sh" install
fi

# --- theme hook; it records what it changes in previous.env
if [[ -n "${HOOK:-}" && -f "$HERE/$HOOK" ]]; then
  # shellcheck disable=SC1090
  source "$HERE/$HOOK" install
fi

# --- widgets: install packages, add each to the primary desktop once
if [[ $SKIP_WIDGETS -eq 0 && -n "${WIDGETS:-}" ]]; then
  js='var ds = desktops(); var d = ds[0];
for (var i = 0; i < ds.length; i++) { if (ds[i].screen === 0) { d = ds[i]; } }'
  for spec in $WIDGETS; do
    wid="${spec%%@*}"; geo="${spec#*@}"
    src="$HERE/share/plasma/plasmoids/$wid"
    if command -v kpackagetool6 >/dev/null 2>&1; then
      kpackagetool6 -t Plasma/Applet -u "$src" >/dev/null 2>&1 || kpackagetool6 -t Plasma/Applet -i "$src" >/dev/null 2>&1 || true
    else
      rm -rf "$DATA/plasma/plasmoids/$wid"; mkdir -p "$DATA/plasma/plasmoids"; cp -r "$src" "$DATA/plasma/plasmoids/"
    fi
    find "$DATA/plasma/plasmoids/$wid" -name '*.sh' -exec chmod +x {} + 2>/dev/null || true
    names="${names:-}${wid##*.} "
    js="$js
if (d.widgets(\"$wid\").length === 0) { d.addWidget(\"$wid\", ${geo}); }"
  done
  if shell_js "$js" >/dev/null 2>&1; then ok widgets "$names"
  else warn widgets "installed — add them from Add Widgets"; fi
fi

# --- launcher icon (optional orb)
if [[ $SKIP_ORB -eq 0 && -n "${KICKOFF_ICON:-}" ]]; then
  idir="$DATA/icons/hicolor/scalable/apps"; mkdir -p "$idir"
  cp "$HERE/$KICKOFF_ICON" "$idir/"
  iname="$(basename "${KICKOFF_ICON%.*}")"
  # the full path, so the launcher finds it straight away (an icon name would wait for the icon cache)
  ipath="$idir/$(basename "$KICKOFF_ICON")"
  if shell_js "panels().forEach(function (p) { p.widgets(\"org.kde.plasma.kickoff\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; w.writeConfig(\"icon\", \"$ipath\"); }); });" >/dev/null 2>&1; then
    ok launcher "$iname"
  fi
fi

# --- konsole
if [[ $SKIP_KONSOLE -eq 0 && -n "$KONS" ]]; then
  prof="$(kreadconfig6 --file konsolerc --group 'Desktop Entry' --key DefaultProfile)"
  if [[ -z "$prof" ]]; then
    prof="$SLUG.profile"
    [[ -f "$DATA/konsole/$prof" ]] || printf '[General]\nName=%s\nParent=FALLBACK/\n' "$THEME" > "$DATA/konsole/$prof"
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
    kwriteconfig6 --file "$DATA/konsole/$prof" --group Appearance --key ColorScheme "$KONS"
    ok konsole "$prof → $KONS"
  else
    warn konsole "pick '$KONS' in Konsole → Edit Current Profile → Appearance"
  fi
fi

others=""; for v in $VARIANTS; do [[ $v != "$VARIANT" ]] && others="$others $v"; done
printf '\n  Done. If a panel still looks old:  plasmashell --replace & disown\n'
printf '  Switch: ./install.sh%s    Layout: ./install.sh --style 1|2    Undo: ./uninstall.sh\n\n' "$others"
