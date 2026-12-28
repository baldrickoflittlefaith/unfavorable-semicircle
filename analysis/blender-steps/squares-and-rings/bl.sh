#!/bin/sh
# bl.sh SCRIPT ARGS   the project's Blender 2.78c (sources/reference-files/blender, md5 checked), no window, no network, no graphics card, writes only in w/
D=$(cd "$(dirname "$0")" && pwd); B=${BL:-blender-2.78c-linux-glibc219-x86_64}; F=$1; shift; ulimit -v 3000000
exec nice bwrap --unshare-all --die-with-parent --new-session --clearenv --setenv HOME /w --setenv PATH /usr/bin --setenv LD_LIBRARY_PATH /b/lib --setenv OMP_NUM_THREADS 1 \
  --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$B" /b --ro-bind "$D" /s --bind "$D/w" /w --chdir /w /b/blender -b --factory-startup -noaudio -t 1 --python "/s/$F" -- "$@"
