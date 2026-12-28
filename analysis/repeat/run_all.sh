#!/bin/sh
# OUT OF DATE since 24 December 2026: the programs were rewritten in analysis/repeat-page/, where run_page.py runs them.
# Runs every program of tools/repeat/ as a stranger would: each in its own empty folder, with a new Python environment that holds
# only numpy, and everything downloaded. Prints go to analysis/repeat/runs/.    sh analysis/repeat/run_all.sh EMPTY_FOLDER [NAMES, to run only these]
set -e; only=$2
here=$(cd "$(dirname "$0")/../.." && pwd); work=$(mkdir -p "$1" && cd "$1" && pwd); out="$here/analysis/repeat/runs"; mkdir -p "$out"
python3 -m venv "$work/venv"; "$work/venv/bin/pip" -q install numpy; py="$work/venv/bin/python"
run() {   # run NAME PROGRAM [ARGUMENTS], in the folder NAME
  name=$1; shift; case " ${only:-$name} " in *" $name "*) ;; *) return 0;; esac; mkdir -p "$work/$name"; cd "$work/$name"; begin=$(date +%s)
  nice "$py" "$@" > "$out/$name.txt" 2>&1 || echo "FAILED with code $?" >> "$out/$name.txt"
  echo "$name: $(( $(date +%s) - begin )) seconds" | tee -a "$out/times.txt"
}
[ -n "$only" ] || : > "$out/times.txt"; "$py" -c "import numpy, platform; print('Python', platform.python_version(), 'numpy', numpy.__version__)" | tee -a "$out/times.txt"; ffmpeg -version | head -1 | cut -d' ' -f1-3 | tee -a "$out/times.txt"
t="$here/tools/repeat"; lists="$here/analysis/repeat"
run composite "$t/composite.py"
run lock-icon "$t/lock_icon.py"
run fire "$t/fire.py"
run voice-season-25 "$t/voice.py"
run get-season-8 "$t/get_files.py" "$lists/clips.tsv" original-series --season 8
run voice-season-8 "$t/voice.py" ../get-season-8
run shape "$t/shape.py"
run stem-discs "$t/stem_discs.py" ../shape/STEM-one-round.obj
