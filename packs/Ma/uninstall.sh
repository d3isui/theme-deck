#!/usr/bin/env bash
# Ma — restore what you had before ./install.sh and remove the theme files
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}"
STATE="$DATA/ma-theme"

PREV_COLORS=BreezeDark
PREV_PLASMA=default
PREV_DECO_LIB=org.kde.breeze
PREV_DECO_THEME=Breeze
PREV_SPLASH=org.kde.breeze.desktop
PREV_SPLASH_ENGINE=KSplashQML
PREV_LNF=org.kde.breezedark.desktop
PREV_ICONS=""
PREV_KONSOLE_PROFILE=""
PREV_KONSOLE_SCHEME=""
CREATED_PROFILE=0
COPIED_PROFILE=""
# shellcheck disable=SC1091
export THEME_FONTS_DIR=""
[[ -f "$STATE/previous.env" ]] && source "$STATE/previous.env"

[[ "$PREV_COLORS" == MaSumi || "$PREV_COLORS" == MaWashi ]] && PREV_COLORS=BreezeDark
[[ "$PREV_PLASMA" == Ma ]] && PREV_PLASMA=default

plasma-apply-colorscheme "$PREV_COLORS" >/dev/null 2>&1 || plasma-apply-colorscheme BreezeDark >/dev/null 2>&1 || true
plasma-apply-desktoptheme "$PREV_PLASMA" >/dev/null 2>&1 || plasma-apply-desktoptheme default >/dev/null 2>&1 || true
echo "  colors + plasma style restored ($PREV_COLORS, $PREV_PLASMA)"

kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library "$PREV_DECO_LIB"
kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme "$PREV_DECO_THEME"
if command -v qdbus6 >/dev/null 2>&1; then
  timeout 20 qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
else
  timeout 20 dbus-send --session --dest=org.kde.KWin --type=method_call /KWin org.kde.KWin.reconfigure >/dev/null 2>&1 || true
fi
echo "  window decoration restored ($PREV_DECO_THEME)"

kwriteconfig6 --file ksplashrc --group KSplash --key Theme "$PREV_SPLASH"
kwriteconfig6 --file ksplashrc --group KSplash --key Engine "$PREV_SPLASH_ENGINE"
kwriteconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage "$PREV_LNF"
if [[ -n "$PREV_ICONS" && "$(kreadconfig6 --file kdeglobals --group Icons --key Theme)" != "$PREV_ICONS" ]]; then
  changer=""
  for p in /usr/lib/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons; do
    [[ -x "$p" ]] && { changer="$p"; break; }
  done
  if [[ -n "$changer" ]]; then "$changer" "$PREV_ICONS" >/dev/null 2>&1 || true
  else kwriteconfig6 --file kdeglobals --group Icons --key Theme "$PREV_ICONS"; fi
  echo "  icons restored ($PREV_ICONS)"
fi

# lock screen config comes back from the backup as-is
if [[ -f "$STATE/kscreenlockerrc.bak" ]]; then
  cp -a "$STATE/kscreenlockerrc.bak" "$CONF/kscreenlockerrc"
else
  kwriteconfig6 --file kscreenlockerrc --group Greeter --key WallpaperPlugin --delete
  kwriteconfig6 --file kscreenlockerrc --group Greeter --group Wallpaper --group org.kde.color --group General --key Color --delete
fi

# the theme's bars → your own panels (restarts plasmashell for a moment)
KICKOFF_ICON=assets/ma-launcher.svg
[[ -f "$HERE/launcher.sh" ]] && source "$HERE/launcher.sh" restore
if [[ -f "$HERE/layout.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/layout.sh" uninstall
fi

if [[ -f "$HERE/fonts.sh" ]]; then
  # shellcheck disable=SC1091
  source "$HERE/fonts.sh" uninstall
fi

# desktop background: a restored panel layout already brought your own wallpaper back with it;
# otherwise reuse what the saved layout had (an image, or a plain colour)
bak="$STATE/plasma-org.kde.plasma.desktop-appletsrc.bak"
_ujs() {
  if command -v qdbus6 >/dev/null 2>&1; then timeout 20 qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$1" >/dev/null 2>&1 || true
  else timeout 20 dbus-send --session --dest=org.kde.plasmashell --type=method_call /PlasmaShell org.kde.PlasmaShell.evaluateScript "string:$1" >/dev/null 2>&1 || true; fi
}
if [[ "${LAYOUT_DONE:-0}" == 1 && -f "$bak" ]]; then
  echo "  wallpaper restored with your panels"
else
  prev_plugin="" prev_wall="" prev_color=""
  if [[ -f "$bak" ]]; then
    prev_plugin="$(grep -m1 '^wallpaperplugin=' "$bak" | cut -d= -f2-)" || true
    prev_wall="$(grep -m1 '^Image=' "$bak" | cut -d= -f2- | sed 's|^file://||')" || true
    prev_color="$(awk '/^\[.*\]\[Wallpaper\]\[org.kde.color\]\[General\]$/ {f=1; next} /^\[/ {f=0} f && /^Color=/ {sub(/^Color=/, ""); print; exit}' "$bak")" || true
  fi
  if [[ -n "$prev_wall" && -d "$prev_wall" ]]; then
    prev_wall="$(find "$prev_wall" -path '*/contents/images/*' -type f \( -name '*.png' -o -name '*.jpg' -o -name '*.jxl' -o -name '*.webp' \) | sort -V | tail -1)"
  fi
  if [[ "$prev_plugin" == org.kde.color && -n "$prev_color" ]]; then
    _ujs "desktops().forEach(function (d) { d.wallpaperPlugin = \"org.kde.color\"; d.currentConfigGroup = [\"Wallpaper\", \"org.kde.color\", \"General\"]; d.writeConfig(\"Color\", \"$prev_color\"); });"
    echo "  background colour restored"
  elif [[ -n "$prev_wall" && -f "$prev_wall" && "$prev_wall" != */MaSumi/* && "$prev_wall" != */MaWashi/* ]] && command -v plasma-apply-wallpaperimage >/dev/null 2>&1; then
    plasma-apply-wallpaperimage "$prev_wall" >/dev/null 2>&1 && echo "  wallpaper restored"
  else
    fallback="$(find /usr/share/wallpapers/Next/contents/images -type f 2>/dev/null | sort -V | tail -1 || true)"
    [[ -n "$fallback" ]] && command -v plasma-apply-wallpaperimage >/dev/null 2>&1 && { plasma-apply-wallpaperimage "$fallback" >/dev/null 2>&1 || true; }
    echo "  wallpaper: set back to Plasma's default (right-click the desktop to pick yours)"
  fi
fi

# konsole
if [[ -n "$PREV_KONSOLE_PROFILE" && -f "$DATA/konsole/$PREV_KONSOLE_PROFILE" ]]; then
  if [[ -n "$COPIED_PROFILE" || "$CREATED_PROFILE" == 1 ]]; then
    rm -f "$DATA/konsole/$PREV_KONSOLE_PROFILE"
  elif [[ -n "$PREV_KONSOLE_SCHEME" ]]; then
    kwriteconfig6 --file "$DATA/konsole/$PREV_KONSOLE_PROFILE" --group Appearance --key ColorScheme "$PREV_KONSOLE_SCHEME"
  else
    kwriteconfig6 --file "$DATA/konsole/$PREV_KONSOLE_PROFILE" --group Appearance --key ColorScheme --delete
  fi
fi
if [[ -f "$STATE/konsolerc.bak" ]]; then
  cp -a "$STATE/konsolerc.bak" "$CONF/konsolerc"
elif [[ "$CREATED_PROFILE" == 1 ]]; then
  kwriteconfig6 --file konsolerc --group 'Desktop Entry' --key DefaultProfile --delete
fi
echo "  konsole restored"

for v in MaSumi MaWashi; do
  rm -rf "$DATA/aurorae/themes/$v" "$DATA/wallpapers/$v" "$DATA/color-schemes/$v.colors" "$DATA/konsole/$v.colorscheme"
done
rm -rf "$DATA/plasma/desktoptheme/Ma" "$DATA/plasma/look-and-feel/org.kde.ma.sumi.desktop" "$DATA/plasma/look-and-feel/org.kde.ma.washi.desktop"
rm -rf "$STATE"
echo "  theme files removed. Back to where you were."
