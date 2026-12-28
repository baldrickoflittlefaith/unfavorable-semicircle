#!/bin/sh
# The short clips of the first channel, for the player. tools/get_videos.py does this now, from youtube1.7z; this file keeps the old command working.
set -e
cd "$(dirname "$0")/.."
python3 tools/get_videos.py --channel first
python3 tools/get_videos.py --derive clips
