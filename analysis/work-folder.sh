#!/bin/bash
# Make a work folder in which the older scripts run again. Nothing in the project is changed.
#   bash analysis/work-folder.sh WORK            scripts, tables and small inputs (seconds)
#   bash analysis/work-folder.sh WORK videos     also unpack the 77,417 short videos to WORK/x_all (about 7 GB on disk)
#   bash analysis/work-folder.sh WORK sound      also decode the long soundtracks to 4 kHz in WORK/hunt/speech/pcm (about 2 GB, slow)
# The scripts were written with the path of a temporary folder inside them. Here they are COPIED to WORK, and only the
# copies get WORK's path instead. Some have WORK_FOLDER and PROJECT_FOLDER in its place; these are filled in here too. Where things land: hunt/ ph/ x_all/ fp.tsv, the names the scripts expect.
set -e
[ -n "$1" ] || { sed -n 2,8p "$0"; exit 1; }
P=$(cd "$(dirname "$0")/.." && pwd); A=$P/analysis; mkdir -p "$1"; W=$(cd "$1" && pwd); shift
case "$W/" in "$P"/*) echo "choose a folder outside the project"; exit 1;; esac
OLD='/tmp/work'
DICT=/var/lib/flatpak/.removed/org.freedesktop.Platform-fdad08cc10905f9175f0224652a7b1c1b4d37fc1a5fa8c97843ccef846c642a0/files/share
mkdir -p "$W"/{hunt,ph,transcription}
( cd "$A/hunt" && find . -path ./kept -prune -o -type f -print0 | xargs -0 cp --parents -t "$W/hunt" )
cp "$A"/speech/* "$W/hunt/speech/"; cp "$A/hunt/kept/speech/shortspeed-as-run.py" "$W/hunt/speech/shortspeed.py"
cp "$A"/transcription/*.py "$W/transcription/"
K=$A/hunt/kept
gunzip -c "$K/videos-first-version.csv.gz" > "$W/hunt/videos.csv"
gunzip -c "$A/transcription/kept/fp.tsv.gz" > "$W/fp.tsv"
# Some large results are not in the repository. The scripts that read them name them; all others run without them.
keep() { t=$1; shift; for f in "$@"; do if [ -e "$f" ]; then cp "$f" "$t"; else echo "not in the repository, left out: ${f#"$P"/}"; fi; done; }
keep "$W/" "$A/transcription/kept/rec.pkl"
xz -dc "$A/transcription/kept/x.npy.xz" > "$W/ph/x.npy"
xz -dc "$K/creator/lm4.npy.xz" > "$W/hunt/creator/lm4.npy"; cp "$K/creator/dots.npz" "$W/hunt/creator/"
for i in 0 1 2; do gunzip -c "$K/creator/pr$i.txt.gz" > "$W/hunt/creator/pr$i.txt"; done
cp -r "$K/dictionary" "$W/"; cp "$K"/audio/* "$W/hunt/audio/"
cp -r "$K"/speech/{out,files.tsv,n_brill.txt,season20_slices.csv} "$W/hunt/speech/"
keep "$W/hunt/speech/" "$K"/speech/*.pkl
for f in "$K"/speech/*.xz; do xz -dc "$f" > "$W/hunt/speech/$(basename "$f" .xz)"; done
mkdir -p "$W/wb"; cp "$A/tweets/nil.html" "$W/wb/"
ln -sf "$A/layout/tab.npz" "$W/hunt/pictures/tab.npz"; keep "$W/hunt/audio/" "$A/season15/inputs/noise.pkl"
grep -rlIZ -e "$OLD" -e "$DICT" -e WORK_FOLDER -e PROJECT_FOLDER "$W/hunt" "$W/transcription" "$W/fp.tsv" | xargs -0 sed -i "s#$OLD#$W#g; s#WORK_FOLDER#$W#g; s#PROJECT_FOLDER#$P#g; s#$DICT#$W/dictionary#g"
for what in "$@"; do
  case $what in
    videos) mkdir -p "$W/x_all"; nice 7z x -y -bso0 -bsp0 -mmt=2 -o"$W/x_all" "$P/archive-org/unfavorablesemicircle_201912/youtube1.7z";;
    sound) mkdir -p "$W/hunt/speech/pcm"; nice bash "$W/hunt/speech/decode.sh" "$W/hunt/speech";;
  esac
done
echo "ready: $W"
