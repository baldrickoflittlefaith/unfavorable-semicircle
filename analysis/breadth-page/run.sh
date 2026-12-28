#!/bin/sh
# From the project folder: sh analysis/breadth-page/run.sh OLD WORK PYTHON     OLD: folder with Blender 2.79b in snap/. WORK: empty folder. PYTHON: numpy, Pillow, matplotlib
# Runs tools/repeat/breadth_blender.py in Blender 2.79b without a window or network, reads the nine objects it leaves, and draws them.
set -e; H=$(pwd); ulimit -v 8000000
old() { nice bwrap --unshare-all --die-with-parent --new-session --clearenv --setenv HOME /w --setenv PATH /usr/bin --setenv LD_LIBRARY_PATH /b/lib --setenv OMP_NUM_THREADS 1 --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --proc /proc --dev /dev --tmpfs /tmp --ro-bind "$O/snap" /b --ro-bind "$1" /s --bind "$W" /w --chdir /w /b/blender -b --factory-startup -noaudio -t 1 -P "/s/$2"; }
O=$1; W=$2; old "$H/tools/repeat" breadth_blender.py | grep -E '^step|^Blender 2' > analysis/breadth-page/blender-2.79b.txt; old "$H/analysis/breadth-page" dump.py > /dev/null
cp "$W/breadth_mesh.txt" tools/repeat/breadth_mesh.txt
nice "$3" -B analysis/breadth-page/draw.py "$W/steps.npz"
# blender-4.2.23.txt: the same script run with bpy==4.2.23. check.txt: python3 breadth_check.py on the file of 2019. check-seed-3.txt: the same with a mesh made with SEEDS = (3, 2, 4). check-breadth-0.txt: the same on BREADTH 0
