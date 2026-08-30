#!/usr/bin/env bash
# Read the facts docs/machine.md is supposed to contain, off the machine the
# reader actually uses. Run it there — over SSH is fine:
#
#     ssh elliot@bumblebee 'bash -s' < tools/machine-facts.sh
#
# Everything here is read-only. It installs nothing and changes nothing.

echo "# machine facts — $(date -Iseconds)"
echo

echo "## identity"
echo "user:      $(whoami)"
echo "host:      $(hostname)"
echo "home:      $HOME"
echo "chassis:   $(hostnamectl 2>/dev/null | sed -n 's/.*Chassis: *//p' | head -1)"
echo "model:     $(hostnamectl 2>/dev/null | sed -n 's/.*Hardware Model: *//p' | head -1)"
echo "shell:     $(getent passwd "$(whoami)" | cut -d: -f7)"
echo "battery:   $(ls /sys/class/power_supply/ 2>/dev/null | grep -c BAT) (0 means desktop)"
echo

echo "## omarchy"
echo "version:   $(cat /usr/share/omarchy/version 2>/dev/null || echo unknown)"
echo "shell.json entry for elementary:"
python3 - <<'PY' 2>/dev/null || echo "  (could not read shell.json)"
import json, os
p = os.path.expanduser("~/.config/omarchy/shell.json")
try:
    d = json.load(open(p))
except Exception as e:
    print("  no shell.json (%s)" % e); raise SystemExit
found = False
for sec, arr in (d.get("bar", {}).get("layout", {}) or {}).items():
    for e in arr if isinstance(arr, list) else []:
        if isinstance(e, dict) and e.get("id") == "elementary":
            print("  %s: %s" % (sec, json.dumps(e))); found = True
if not found:
    print("  elementary is not on the bar")
PY
echo

echo "## programs the lessons name"
for p in nautilus foot ghostty alacritty kitty chromium google-chrome-stable \
         omawrite libreoffice arduino arduino-ide arduino-cli dosbox dosbox-staging \
         ecwolf gedit firefox; do
  if command -v "$p" >/dev/null 2>&1; then
    echo "  yes  $p"
  else
    echo "  NO   $p"
  fi
done
echo

echo "## folders"
echo "home contents:"
ls -1 "$HOME" 2>/dev/null | sed 's/^/  /'
echo "XDG dirs:"
grep -v '^#' "$HOME/.config/user-dirs.dirs" 2>/dev/null | sed 's/^/  /' || echo "  none"
echo "Desktop folder exists: $([ -d "$HOME/Desktop" ] && echo yes || echo NO)"
echo "Arduino sketchbook:    $([ -d "$HOME/Arduino" ] && echo yes || echo NO)"
echo

echo "## bluetooth (Pybricks needs it)"
echo "controller: $(bluetoothctl list 2>/dev/null | head -1 || echo none)"
echo "service:    $(systemctl is-active bluetooth 2>/dev/null)"
echo

echo "## keybindings"
# Over SSH there is no Hyprland env, so find the running instance ourselves.
if [ -z "${HYPRLAND_INSTANCE_SIGNATURE:-}" ]; then
  sig="$(ls -1t "/run/user/$(id -u)/hypr" 2>/dev/null | head -1)"
  [ -n "$sig" ] && export HYPRLAND_INSTANCE_SIGNATURE="$sig"
fi
if hyprctl binds -j >/dev/null 2>&1; then
  hyprctl binds -j | python3 -c '
import json, sys
def mods(m):
    o=[]
    if m&64: o.append("SUPER")
    if m&1:  o.append("SHIFT")
    if m&4:  o.append("CTRL")
    if m&8:  o.append("ALT")
    return "+".join(o) or "(none)"
want = ("terminal","menu","file manager","browser","close","full screen",
        "focus","workspace","move window","resize","system")
rows=set()
for b in json.load(sys.stdin):
    d = str(b.get("description") or "")
    if any(w in d.lower() for w in want):
        rows.add("  %-22s %-10s %s" % (mods(b.get("modmask",0)),
                                       str(b.get("key") or b.get("keycode")), d))
for r in sorted(rows): print(r)
'
else
  echo "  hyprctl unavailable over this connection."
  echo "  Run this line while sitting at the machine instead:"
  echo "    hyprctl binds -j > ~/binds.json"
fi
