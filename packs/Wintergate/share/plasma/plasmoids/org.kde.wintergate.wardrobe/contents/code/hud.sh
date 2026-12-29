#!/bin/sh
# Theme Deck system probe. Prints key=value lines; no root, no daemons.
#   hud.sh fast   -> counters sampled every couple of seconds
#   hud.sh slow   -> things that rarely change
LC_ALL=C
export LC_ALL

fast() {
  # cpu + per-core: "cpu=<total> <idle>"  "core<N>=<total> <idle>"
  awk '/^cpu/ {
         t = 0; for (i = 2; i <= NF; i++) t += $i
         idle = $5 + $6
         if ($1 == "cpu") print "cpu=" t " " idle
         else { sub(/^cpu/, "", $1); print "core" $1 "=" t " " idle }
       }' /proc/stat

  awk '/^MemTotal:/ {print "mem_total=" $2}
       /^MemAvailable:/ {print "mem_avail=" $2}
       /^SwapTotal:/ {print "swap_total=" $2}
       /^SwapFree:/ {print "swap_free=" $2}' /proc/meminfo

  read -r l1 l5 l15 procs _ < /proc/loadavg
  echo "load=$l1 $l5 $l15"
  echo "procs=$procs"
  read -r up _ < /proc/uptime
  echo "uptime=${up%.*}"

  # network: sum of all non-loopback interfaces
  awk -F'[: ]+' 'NR > 2 { if ($2 != "lo") { rx += $3; tx += $11 } } END { print "net=" rx+0 " " tx+0 }' /proc/net/dev

  # root filesystem
  df -P -B1 / 2>/dev/null | awk 'NR == 2 { print "disk=" $3 " " $2 }'

  # cpu temperature: k10temp / zenpower / coretemp, else first thermal zone
  t=""
  for h in /sys/class/hwmon/hwmon*; do
    [ -r "$h/name" ] || continue
    case "$(cat "$h/name")" in
      k10temp|zenpower|coretemp|cpu_thermal)
        [ -r "$h/temp1_input" ] && t=$(cat "$h/temp1_input") && break ;;
    esac
  done
  [ -z "$t" ] && [ -r /sys/class/thermal/thermal_zone0/temp ] && t=$(cat /sys/class/thermal/thermal_zone0/temp)
  [ -n "$t" ] && echo "cpu_temp=$t"

  # gpu: amdgpu via sysfs, nvidia via nvidia-smi
  for d in /sys/class/drm/card*/device; do
    if [ -r "$d/gpu_busy_percent" ]; then
      echo "gpu_busy=$(cat "$d/gpu_busy_percent")"
      [ -r "$d/mem_info_vram_used" ] && echo "gpu_vram=$(cat "$d/mem_info_vram_used") $(cat "$d/mem_info_vram_total")"
      for h in "$d"/hwmon/hwmon*; do
        [ -r "$h/temp1_input" ] && echo "gpu_temp=$(cat "$h/temp1_input")" && break
      done
      break
    fi
  done
  if command -v nvidia-smi >/dev/null 2>&1; then
    nvidia-smi --query-gpu=utilization.gpu,temperature.gpu,memory.used,memory.total \
               --format=csv,noheader,nounits 2>/dev/null | head -n1 | \
      awk -F', *' 'NF >= 4 { print "gpu_busy=" $1; print "gpu_temp=" $2 * 1000; print "gpu_vram=" $3 * 1048576 " " $4 * 1048576 }'
  fi
}

slow() {
  echo "host=$(cat /proc/sys/kernel/hostname 2>/dev/null)"
  echo "user=$(id -un 2>/dev/null)"
  # a few common services and whether they run (only the ones this system has)
  if command -v systemctl >/dev/null 2>&1; then
    u=""
    for s in NetworkManager bluetooth sshd cups avahi-daemon power-profiles-daemon tlp docker libvirtd ufw firewalld systemd-timesyncd systemd-resolved udisks2 upower fstrim.timer paccache.timer cronie; do
      st="$(systemctl is-active "$s" 2>/dev/null)"; en="$(systemctl is-enabled "$s" 2>/dev/null)"
      [ -n "$en" ] && [ "$en" != "not-found" ] && u="$u$s:${st:-unknown},"
    done
    echo "units=$u"
  fi
  echo "kernel=$(uname -r)"
  . /etc/os-release 2>/dev/null && echo "os=${PRETTY_NAME:-$NAME}"
  awk -F': *' '/^model name/ { print "cpu_model=" $2; exit }' /proc/cpuinfo
  echo "cores=$(grep -c '^processor' /proc/cpuinfo)"
  if command -v lspci >/dev/null 2>&1; then
    lspci -mm 2>/dev/null | awk -F'" "' 'tolower($2) ~ /vga|3d|display/ { gsub(/"/, "", $4); print "gpu_name=" $4; exit }'
  fi
  command -v nvidia-smi >/dev/null 2>&1 && echo "gpu_name=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -n1)"
  command -v pacman >/dev/null 2>&1 && echo "pkgs=$(pacman -Qq 2>/dev/null | wc -l)"
  echo "shell=$(basename "${SHELL:-sh}")"
  command -v plasmashell >/dev/null 2>&1 && echo "plasma=$(plasmashell --version 2>/dev/null | awk '{print $2}')"
  [ -n "$XDG_SESSION_TYPE" ] && echo "session=$XDG_SESSION_TYPE"
}

case "$1" in
  slow) slow ;;
  *) fast ;;
esac
exit 0
