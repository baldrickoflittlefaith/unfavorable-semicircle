#!/bin/sh
# Re-index after adding videos (see ONE_OFFS and catalog() in build.py), then restart the site.
set -e
cd "$(dirname "$0")"
[ "$1" = --ready ] || nice -n 19 python3 build.py
nice -n 19 python3 composites.py "$@"   # --ready: skip the slow steps and publish what exists
nice -n 19 python3 frames.py
nice -n 19 python3 flashes.py   # which videos flash, for the warning before they play
nice -n 19 python3 clouds.py
nice -n 19 python3 spoken.py
nice -n 19 python3 timeline.py
nice -n 19 python3 wall.py
nice -n 19 python3 descriptions.py || true   # it lists what lacks a description or a link
nice -n 19 python3 ../wiki/build.py || [ -f ../wiki/_site/index.html ]   # it also ends with 1 for a small fault on a page
go build -trimpath -ldflags=-s -o ufsc-viewer .
if systemctl --user cat ufsc-viewer >/dev/null 2>&1; then systemctl --user restart ufsc-viewer
else echo "Built. Start the site with: cd $PWD && ./ufsc-viewer"; fi
