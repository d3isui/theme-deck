# shellcheck shell=bash
# The theme's bundled fonts (clock, and the title font where a theme has one).
# Sourced by install.sh / uninstall.sh with "install" or "uninstall".
#   install:   copies ./fonts to ~/.local/share/fonts/<theme> unless that family is already installed
#   uninstall: removes that folder again (fonts you already had are never touched)
# Uses: HERE, STATE, DATA, CLOCK_FONT, SKIP_FONTS. Sets FONTS_NEW=1 when it added fonts.

_fnt_say() { printf '  \e[1m·\e[0m %-13s %s\n' "$1" "$2"; }
_fnt_have() { fc-list : family 2>/dev/null | tr ',' '\n' | grep -ixF "$1" >/dev/null; }   # no -q: an early exit breaks the pipe under pipefail

case "${1:-}" in
  install)
    if [[ "${SKIP_FONTS:-0}" != 1 && -d "$HERE/fonts" ]] && command -v fc-cache >/dev/null 2>&1; then
      if [[ -n "${CLOCK_FONT:-}" ]] && _fnt_have "$CLOCK_FONT"; then
        _fnt_say fonts "$CLOCK_FONT (already installed)"
      else
        _fdir="$DATA/fonts/$(basename "$STATE")"
        mkdir -p "$_fdir"
        cp "$HERE"/fonts/* "$_fdir"/
        fc-cache -f "$_fdir" >/dev/null 2>&1 || true
        grep -q '^THEME_FONTS_DIR=' "$STATE/previous.env" 2>/dev/null || printf 'THEME_FONTS_DIR=%q\n' "$_fdir" >> "$STATE/previous.env"
        export FONTS_NEW=1
        _fnt_say fonts "${CLOCK_FONT:-bundled fonts} → $_fdir"
      fi
    fi
    ;;
  uninstall)
    if [[ -n "${THEME_FONTS_DIR:-}" && -d "$THEME_FONTS_DIR" ]]; then
      rm -rf "$THEME_FONTS_DIR"
      fc-cache "$(dirname "$THEME_FONTS_DIR")" >/dev/null 2>&1 || true   # just your fonts folder, not a full rebuild
      echo "  fonts removed"
    fi
    ;;
esac
