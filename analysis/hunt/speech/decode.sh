# decode every long file to 4 kHz s16, original channel count; list in files.tsv
P=PROJECT_FOLDER; O=$1; : > $O/files.tsv
find $P/one-offs $P/brine $P/stabilitory-newing-BROTHER $P/stabilitory-newing-BELT -type f \( -name '*.webm' -o -name '*.mp4' -o -name '*.mkv' \) -print0 | sort -z | while IFS= read -r -d '' f; do
 b=$(basename "$f"); b=${b%.*}; e=${f##*.}; ch=$(ffprobe -v error -select_streams a:0 -show_entries stream=channels -of csv=p=0 "$f" </dev/null); [ -z "$ch" ] && continue
 o="$O/pcm/$b.$e.s16"; printf '%s\t%s\t%s\n' "$o" "$ch" "$f" >> $O/files.tsv
 [ -s "$o" ] || nice ffmpeg -nostdin -v error -threads 2 -i "$f" -map 0:a:0 -ar 4000 -f s16le "$o"
done; echo DONE
