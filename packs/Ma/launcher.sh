# launcher.sh — the theme's Application Launcher icon, for the themes whose installer predates the kit.
#   source launcher.sh remember   (before the bars change: note your own icon once)
#   source launcher.sh set        (after the bars: put the theme's icon on every launcher)
#   source launcher.sh restore    (uninstall: your own icon back, the file removed)
# needs: HERE DATA STATE KICKOFF_ICON; restore also reads PREV_KICKOFF and LAYOUT_DONE from previous.env
_ln_js() {
  if command -v qdbus6 >/dev/null 2>&1; then timeout 20 qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$1"
  else timeout 20 dbus-send --session --print-reply=literal --reply-timeout=19500 --dest=org.kde.plasmashell --type=method_call /PlasmaShell \
         org.kde.PlasmaShell.evaluateScript "string:$1"; fi
}
_ln_each() { echo "panels().forEach(function (p) { p.widgets(\"org.kde.plasma.kickoff\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; $1 }); });"; }
_ln_dir="$DATA/icons/hicolor/scalable/apps"
case "${1:-}" in
  remember)
    if [[ -n "${KICKOFF_ICON:-}" ]] && ! grep -q '^PREV_KICKOFF=' "$STATE/previous.env" 2>/dev/null; then
      _ln_prev="$(_ln_js "var r = \"\"; $(_ln_each 'if (!r) r = w.readConfig("icon", "start-here-kde-symbolic");') print(r);" 2>/dev/null | tail -n1 | sed 's/^[[:space:]]*//; s/[[:space:]]*$//' || true)"
      printf 'PREV_KICKOFF=%q\n' "${_ln_prev:-start-here-kde-symbolic}" >> "$STATE/previous.env"
    fi ;;
  set)
    if [[ -n "${KICKOFF_ICON:-}" && -f "$HERE/$KICKOFF_ICON" ]]; then
      mkdir -p "$_ln_dir"; cp "$HERE/$KICKOFF_ICON" "$_ln_dir/"
      _ln_path="$_ln_dir/$(basename "$KICKOFF_ICON")"
      _ln_js "$(_ln_each "w.writeConfig(\"icon\", \"$_ln_path\");")" >/dev/null 2>&1 && printf '  launcher icon set\n' || true
    fi ;;
  restore)
    if [[ -n "${KICKOFF_ICON:-}" ]]; then
      # a restored panel layout already carries your own icon
      [[ "${LAYOUT_DONE:-0}" == 1 ]] || _ln_js "$(_ln_each "w.writeConfig(\"icon\", \"${PREV_KICKOFF:-start-here-kde-symbolic}\");")" >/dev/null 2>&1 || true
      rm -f "$_ln_dir/$(basename "$KICKOFF_ICON")"
    fi ;;
esac
