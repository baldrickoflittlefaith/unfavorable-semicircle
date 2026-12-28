#!/bin/sh
# Runs Blender 2.79b (unpacked by the test in analysis/dual-faces, not installed) without a window, without network, able to write only in WORK.   old.sh OLD WORK script.py
O=$1; W=$2; F=$3; H=$(cd "$(dirname "$0")" && pwd); ulimit -v 8000000
exec nice bwrap --unshare-all --die-with-parent --new-session --clearenv --setenv HOME /w --setenv PATH /usr/bin --setenv LD_LIBRARY_PATH /b/lib --setenv OMP_NUM_THREADS 1 \
  --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$O/snap" /b --ro-bind "$H" /s --bind "$W" /w --chdir /w /b/blender -b --factory-startup -noaudio -t 1 --python "/s/$F"
