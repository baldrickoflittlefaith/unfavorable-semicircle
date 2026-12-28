# usage: run_all.sh PYTHON WORKDIR    (WORKDIR holds vid/<group>/, st/<search>/, out/brill_clean.png). One process at a time.
D="$(cd "$(dirname "$0")" && pwd)"; PY=$1; cd "$2"; export NICE="nice -n 19"
$NICE python3 -I "$D/frames.py" vid frm 24
for g in blackdot hdev balloon sunphone control; do mkdir -p sub/$g; for k in 01 05 09 13 17 21; do for f in frm/$g/*_$k.png; do ln -sf "$PWD/$f" sub/$g/; done; done; done
G="frm/blackdot frm/hdev frm/balloon frm/sunphone frm/control"
$NICE $PY -I "$D/landmarks.py" out/brill_clean.png out/lm-frames.tsv $G $(ls -d st/*/ | sed "s#/\$##")
$NICE $PY -I "$D/../match.py" out/brill_clean.png out/match-frames.tsv sub/blackdot sub/hdev sub/balloon sub/sunphone sub/control $(ls -d st/*/ | sed 's#/$##')
$NICE $PY -I "$D/holes.py" out/holes-all.tsv $G; echo finished > out/run_all.done
