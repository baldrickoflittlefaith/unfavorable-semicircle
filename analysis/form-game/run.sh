# bash run.sh FORM2.npy EMPTYFOLDER PYTHON     Part 1 in order (a few minutes). FORM2.npy is the restored sound of FORM 2, from ../unstretched/run.sh. PYTHON needs numpy, scipy, pillow; also ffmpeg. The search for the original is in search/ and depends on what is online.
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; ulimit -v 6000000; F=$(realpath "$1"); T=$(realpath "$2"); PY=$3; cd "$(dirname "$0")"; p(){ nice "$PY" -B "$1" "$F" "$T"; }
p look.py > look.txt; p motion.py > motion.txt; p drift.py > drift.txt; p edges.py > edges.txt; p shape_a.py > shape_a_before_slips.txt; p slips.py > slips.txt; p shape_a.py > shape_a.txt; p band.py > band.txt
p colour.py > colour.txt; p colour2.py | tail -n +2 > colour2.txt; p red.py | tail -n +2 > red.txt; p figures.py
ffmpeg -v error -y -i set-c.gif -an -c:v libx264 -crf 27 -preset slow -pix_fmt yuv420p -movflags +faststart -map_metadata -1 set-c.mp4; rm set-c.gif
