#!/bin/sh
# sh blender.sh BLENDER WORK NAME...    BLENDER: folder of the unpacked Blender 2.79b. No window, no network, able to write only in WORK. After analysis/fend-pieces/remesh.sh.
B=$1; W=$2; shift 2; H=$(cd "$(dirname "$0")" && pwd); ulimit -v 3000000
exec nice -n 19 bwrap --unshare-all --die-with-parent --new-session --clearenv --setenv HOME /w --setenv PATH /usr/bin --setenv LD_LIBRARY_PATH /b/lib --setenv OMP_NUM_THREADS 1 --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$B" /b --ro-bind "$H" /s --bind "$W" /w --chdir /w /b/blender -b --factory-startup -noaudio -t 1 --python /s/join.py -- "$@"
