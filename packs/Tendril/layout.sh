# shellcheck shell=bash
# Panel layout for this theme. Sourced by install.sh / uninstall.sh with "install" or "uninstall".
#   install:   your panels were already saved by install.sh; this swaps in the theme's bars
#              (layout1.js: one all-in-one bar, layout2.js: menu bar + dock; LAYOUT_STYLE picks).
#              Re-running install or switching variants leaves them alone unless the style changes.
#   uninstall: puts your own panels (and window-button order, if the theme changed it) back.
# Keep your own panels with:  ./install.sh --no-layout
# Uses: HERE, STATE, CONF, SKIP_LAYOUT, LAYOUT_STYLE (1|2), LAYOUT_BUTTONS ('left|right', optional)
#
# Switching straight from one theme to another (Theme Deck sets THEME_DECK_HANDOFF to a file path):
#   uninstall leaves its bars up and hands the saved copy of YOUR panels over in that file, instead of restarting
#   plasmashell to put them back; install then takes that copy as its own backup and swaps its bars in over the old
#   ones. Your panels never flash up in between, and plasmashell isn't restarted at all. If the new bars can't go in
#   for any reason, your own panels are put back from that copy, so nothing is ever lost.

_lay_say()  { printf '  \e[1m·\e[0m %-13s %s\n' "$1" "$2"; }
_lay_warn() { printf '  \e[33m!\e[0m %-13s %s\n' "$1" "$2"; }
# Every call to Plasma has a time limit, so a stuck plasmashell can never hang an install or an undo.
_lay_js() {   # [seconds] script
  local t=20; [[ "$1" =~ ^[0-9]+$ ]] && { t=$1; shift; }
  if command -v qdbus6 >/dev/null 2>&1; then timeout "$t" qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$1"
  else timeout "$t" dbus-send --session --print-reply=literal --reply-timeout=$((t * 1000 - 500)) --dest=org.kde.plasmashell --type=method_call /PlasmaShell \
         org.kde.PlasmaShell.evaluateScript "string:$1"; fi
}
_lay_kwin() {
  if command -v qdbus6 >/dev/null 2>&1; then timeout 10 qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
  else timeout 10 dbus-send --session --dest=org.kde.KWin --type=method_call /KWin org.kde.KWin.reconfigure >/dev/null 2>&1 || true; fi
}
_lay_count() {   # "desktops:panels" as plasmashell sees them, or nothing if it doesn't answer
  local out; out="$(_lay_js 5 'print(desktops().length + ":" + panels().length)' 2>/dev/null || true)"
  out="${out//[[:space:]]/}"; [[ "$out" =~ ^[0-9]+:[0-9]+$ ]] && printf '%s' "$out"
}
_lay_wait() {   # until plasmashell answers AND has its desktops loaded (gives up after 45 s)
  local c end=$((SECONDS + 45)) waited=0
  while (( SECONDS < end )); do
    c="$(_lay_count)"
    if [[ -n "$c" && "${c%%:*}" -gt 0 ]]; then
      (( waited )) && sleep 1.5   # it has only just come up: give it a moment to finish loading
      return 0
    fi
    waited=1; sleep 0.4
  done
  return 1
}
_lay_until() {   # want -> wait (up to 8 s) until plasmashell shows that many panels; prints what it last saw
  local c="" end=$((SECONDS + 8))
  while (( SECONDS < end )); do
    c="$(_lay_count)"
    [[ -n "$c" && "${c#*:}" == "$1" ]] && break
    sleep 0.3
  done
  printf '%s' "$c"
}
_lay_stop() {   # quit plasmashell cleanly, and make sure it's really gone
  if command -v kquitapp6 >/dev/null 2>&1; then timeout 15 kquitapp6 plasmashell >/dev/null 2>&1 || true; fi
  if pgrep -u "$(id -u)" -x plasmashell >/dev/null 2>&1; then timeout 15 systemctl --user stop plasma-plasmashell.service >/dev/null 2>&1 || true; fi
  for _ in $(seq 1 20); do pgrep -u "$(id -u)" -x plasmashell >/dev/null 2>&1 || break; sleep 0.5; done
  if pgrep -u "$(id -u)" -x plasmashell >/dev/null 2>&1; then pkill -u "$(id -u)" -x plasmashell >/dev/null 2>&1 || true; sleep 1; fi
  sleep 0.3
}
_lay_start() {   # start it again (clearing systemd's restart limit first) and wait until it's ready
  timeout 10 systemctl --user reset-failed plasma-plasmashell.service >/dev/null 2>&1 || true
  if ! timeout 20 systemctl --user start plasma-plasmashell.service >/dev/null 2>&1; then
    (setsid plasmashell >/dev/null 2>&1 &)
  fi
  _lay_wait
}
_lay_bounce() {   # restart plasmashell so it sees fonts that were just added
  _lay_stop; _lay_start || true
}
_lay_restore() {   # stop plasmashell, put the saved layout file back, start it again
  _lay_stop
  cp -a "$1" "${CONF:?}/plasma-org.kde.plasma.desktop-appletsrc"
  _lay_start || true
}
_lay_expect() { grep -c '"loc"' "$1" 2>/dev/null || echo 0; }

case "${1:-}" in
  install)
    _lay_file="$HERE/layout${LAYOUT_STYLE:-1}.js"
    [[ -f "$_lay_file" ]] || _lay_file="$HERE/layout.js"
    if [[ -f "$_lay_file" ]]; then
      if [[ "${LAYOUT_STYLE:-1}" == 2 ]]; then _lay_name="menu bar + dock"; else _lay_name="all-in-one bar"; fi
      _lay_prev="$(grep '^LAYOUT_STYLE_APPLIED=' "$STATE/previous.env" 2>/dev/null | tail -n1 | cut -d= -f2 || true)"
      if [[ "${SKIP_LAYOUT:-0}" == 1 ]]; then
        _lay_say panels "kept yours (--no-layout)"
      elif grep -q '^LAYOUT_DONE=1' "$STATE/previous.env" 2>/dev/null && [[ "${_lay_prev:-1}" == "${LAYOUT_STYLE:-1}" ]]; then
        _lay_say panels "theme bars already in place ($_lay_name)"
      else
        if [[ -n "${LAYOUT_BUTTONS:-}" ]] && ! grep -q '^LAYOUT_BUTTONS_SET=1' "$STATE/previous.env" 2>/dev/null; then
          printf 'PREV_BTN_LEFT=%q\nPREV_BTN_RIGHT=%q\n' \
            "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnLeft --default __unset__)" \
            "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnRight --default __unset__)" >> "$STATE/previous.env"
          kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnLeft "${LAYOUT_BUTTONS%%|*}"
          kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnRight "${LAYOUT_BUTTONS#*|}"
          echo "LAYOUT_BUTTONS_SET=1" >> "$STATE/previous.env"
          _lay_kwin
        fi
        _lay_bak="$STATE/plasma-org.kde.plasma.desktop-appletsrc.bak"
        _lay_handed=0
        if [[ -n "${THEME_DECK_HANDOFF:-}" && -s "$THEME_DECK_HANDOFF" ]]; then
          # the theme before this one left its bars up and passed on your own panels: they're the backup now
          cp -a "$THEME_DECK_HANDOFF" "$_lay_bak" && rm -f "${THEME_DECK_HANDOFF:?}" && _lay_handed=1
          grep -q '^PANELS_HANDED=1' "$STATE/previous.env" 2>/dev/null || echo "PANELS_HANDED=1" >> "$STATE/previous.env"
        fi
        if [[ ! -f "$_lay_bak" ]]; then
          _lay_warn panels "no saved copy of your panels, so I left them alone"
        else
          [[ "${FONTS_NEW:-0}" == 1 ]] && _lay_bounce
          if ! _lay_wait; then
            if [[ $_lay_handed -eq 1 ]]; then _lay_restore "$_lay_bak"; _lay_warn panels "plasmashell wasn't ready, so your own panels are back; run ./install.sh again in a minute"
            else _lay_warn panels "plasmashell isn't ready, so I left your panels alone; run ./install.sh again in a minute"; fi
          else
            _lay_want="$(_lay_expect "$_lay_file")"
            _lay_log="${XDG_CACHE_HOME:-$HOME/.cache}/theme-deck-layout.log"; mkdir -p "$(dirname "$_lay_log")"
            { echo "== $(date '+%F %T')  $(basename "$HERE")  style ${LAYOUT_STYLE:-1}"
              echo "before: $(_lay_count)  (desktops:panels)"
              _lay_js "$(cat "$_lay_file")" 2>&1; echo "exit: $?"; } >> "$_lay_log" 2>&1 || true
            _lay_got="$(_lay_until "$_lay_want")"   # usually there at once; no fixed wait
            echo "after:  ${_lay_got:-no answer}  (want $_lay_want panels)" >> "$_lay_log"
            if [[ -n "$_lay_got" && "${_lay_got#*:}" == "$_lay_want" ]]; then
              grep -q '^LAYOUT_DONE=1' "$STATE/previous.env" 2>/dev/null || echo "LAYOUT_DONE=1" >> "$STATE/previous.env"
              echo "LAYOUT_STYLE_APPLIED=${LAYOUT_STYLE:-1}" >> "$STATE/previous.env"
              _lay_say panels "$_lay_name (yours are saved)"
            else
              # the theme's bars didn't come up (or plasmashell fell over): put the user's own panels straight back
              _lay_restore "$_lay_bak"
              _lay_warn panels "the theme's bars didn't come up (Plasma reported ${_lay_got:-nothing}), so your own panels are back"
              _lay_warn panels "everything else is themed; what Plasma said is in $_lay_log"
            fi
          fi
        fi
      fi
    fi
    ;;
  uninstall)
    if [[ "${LAYOUT_BUTTONS_SET:-0}" == 1 || -n "${PREV_BTN_LEFT:-}" ]]; then
      for _side in Left Right; do
        _v="PREV_BTN_${_side^^}"; _v="${!_v:-__unset__}"
        if [[ "$_v" == __unset__ ]]; then kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key "ButtonsOn$_side" --delete
        else kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key "ButtonsOn$_side" "$_v"; fi
      done
      _lay_kwin
    fi
    if [[ ( "${LAYOUT_DONE:-0}" == 1 || "${PANELS_HANDED:-0}" == 1 ) && -f "$STATE/plasma-org.kde.plasma.desktop-appletsrc.bak" ]]; then
      if [[ -n "${THEME_DECK_HANDOFF:-}" ]]; then
        # another theme goes on next and swaps its own bars in: pass your panels on rather than restart plasmashell
        cp -a "$STATE/plasma-org.kde.plasma.desktop-appletsrc.bak" "$THEME_DECK_HANDOFF"
        echo "  panels handed on to the next theme"
      else
        _lay_restore "$STATE/plasma-org.kde.plasma.desktop-appletsrc.bak"
        echo "  panels restored"
      fi
    fi
    ;;
esac
