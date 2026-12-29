#!/bin/sh
# Now-playing probe for any MPRIS player (Spotify, Firefox, Elisa, mpv, ...).
#   np.sh            -> key=value lines: status artist title album length position player
#   np.sh play-pause | next | previous
# Uses playerctl when installed, plain dbus-send otherwise.
LC_ALL=C; export LC_ALL

pick_player() {
  dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus \
    org.freedesktop.DBus.ListNames 2>/dev/null |
    awk -F'"' '/org\.mpris\.MediaPlayer2\./ { print $2 }' | head -n1
}

prop() {  # $1 player, $2 property
  dbus-send --session --print-reply --dest="$1" /org/mpris/MediaPlayer2 \
    org.freedesktop.DBus.Properties.Get string:org.mpris.MediaPlayer2.Player "string:$2" 2>/dev/null
}

# Parse a dbus-send Metadata reply on stdin into key=value lines.
parse_metadata() {
  awk '
    function grab(line) { sub(/^[^"]*"/, "", line); sub(/"[^"]*$/, "", line); return line }
    /string "xesam:title"/   { want = "title"; next }
    /string "xesam:artist"/  { want = "artist"; next }
    /string "xesam:album"/   { want = "album"; next }
    /string "mpris:length"/  { want = "length"; next }
    want == "length" && /(int64|uint64|int32|double)/ { n = $NF; print "length=" n; want = ""; next }
    want != "" && want != "length" && /string "/ { print want "=" grab($0); want = ""; next }
  '
}

if command -v playerctl >/dev/null 2>&1; then
  case "$1" in
    play-pause|next|previous) playerctl "$1" 2>/dev/null; exit 0 ;;
  esac
  st=$(playerctl status 2>/dev/null) || { echo "status=None"; exit 0; }
  echo "status=$st"
  playerctl metadata --format 'artist={{artist}}
title={{title}}
album={{album}}
length={{mpris:length}}
position={{position}}
player={{playerName}}' 2>/dev/null
  exit 0
fi

p=$(pick_player)
[ -z "$p" ] && { echo "status=None"; exit 0; }
case "$1" in
  play-pause) dbus-send --session --dest="$p" /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.PlayPause; exit 0 ;;
  next) dbus-send --session --dest="$p" /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.Next; exit 0 ;;
  previous) dbus-send --session --dest="$p" /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.Previous; exit 0 ;;
esac
echo "status=$(prop "$p" PlaybackStatus | awk -F'"' '/string/ { print $2; exit }')"
prop "$p" Metadata | parse_metadata
echo "position=$(prop "$p" Position | awk '/int64/ { print $NF; exit }')"
echo "player=${p#org.mpris.MediaPlayer2.}"
exit 0
