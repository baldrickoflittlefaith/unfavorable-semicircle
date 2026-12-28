#!/bin/zsh
# Repeats every test in this folder, from the project folder: zsh analysis/signals/part2/run.sh WORKDIR   (WORKDIR for songs and decoded sound; about 1 GB)
# Files: analysis/inputs/{handshake-picture,handshake-more,sqen-pair,harvest-passage}.tsv; songs: songs.tsv (address, size, hash)
W=$1; P=analysis/signals/part2; Z=one-offs/second-channel; A=archive-org/unfavorablesemicircle_201912/youtube2; B="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"; D="$B/Twitter/♐DDR_DONE.mp4"
export OPENBLAS_NUM_THREADS=1; py() { nice -n 19 python3 -B $P/$@ }
ZU="$(ls $Z/ZUFCHO*.webm)|1|2.78|1.02"; LO=$(ls $Z/LONE*.webm); HA=$(ls $Z/*HARVEST*.webm); RE=$(ls $Z/RESQEN*.webm); : > $W/none.tsv
# 1 handshake picture
py declip.py "$ZU" x > $P/declip.txt; py hs_smooth.py "$ZU" > $P/hs_smooth.txt; py hs_free.py "$ZU" > $P/hs_free.txt; py envelopes.py "$ZU" $W/env0.npz > $P/envelopes.txt; py hs_rows.py "$ZU" > $P/hs_rows.txt
for r in "-3 5" "-6 5" "-5 6" "-5 7" "-5 5"; do py hs_picture.py "$ZU" $P/hs_picture 16 ${=r}; done > $P/hs_picture_log.txt
py hs_columns.py "$ZU" $P/hs_picture.npz > $P/hs_columns.txt
py hs_check.py $P/hs_picture.npz "$ZU" $P/hs_check.png "$D|0|0.20|1.02" "$LO|0|0.05|1.02" "$LO|0|74.04|1.02" > $P/hs_check.txt
py hs_glyphs.py $P/hs_picture.npz $P/hs_plain.png /usr/share/fonts/TTF/DejaVuSans.ttf /usr/share/fonts/noto/NotoSans{Symbols,Symbols2,Math}-Regular.ttf > $P/hs_glyphs.txt
py program_rows.py > $P/program_rows.txt
# 2 SQEN
py sqen_edges.py $Z/SQEN.mp4 $RE $P/sqen_edges.png > $P/sqen_edges.txt; py sqen_model.py $Z/SQEN.mp4 $RE $P/sqen_model > $P/sqen_model.txt
py get_songs.py $W/songs $P/songs.tsv
py song_match.py $Z/SQEN.mp4 /none $P/songs.tsv $P/song_control_resqen.tsv 1.05 $RE $Z/CREM*.webm
py song_match.py $W/songs/jamendo-049760_12/a.mp3 /none $P/songs.tsv $P/song_control_versions.tsv 1.2 $W/songs/jamendo-127400_01/a.mp3 $W/songs/jamendo-049760_03/a.mp3
py song_match.py $Z/SQEN.mp4 $W/songs $P/songs.tsv $P/song_scores.tsv 8
py song_followup.py $Z/SQEN.mp4 $W/songs/jamendo-049760_12/a.mp3 > $P/song_followup.txt
# 3 HARVEST
ffmpeg -nostdin -v error -y -i $HA -map 0:a:0 -ar 8000 -ac 1 -f s16le $W/harvest8k.s16
py harvest_three.py $W/harvest8k.s16 > $P/harvest_three.txt; py harvest_avg.py $HA $P/harvest_avg > $P/harvest_avg.txt; py harvest_reuse.py $W/harvest8k.s16 $P/harvest_reuse.tsv 30 > $P/harvest_reuse.txt
py harvest_reuse_map.py $P/harvest_reuse.tsv $P/harvest_reuse_map.png > $P/harvest_reuse_map.txt
py passage_notes.py $P/harvest_avg_average.wav $P/passage_notes.png > $P/passage_notes.txt; py passage_find.py $P/harvest_avg_average.wav ${(f)"$(grep -v HARVEST $P/lists/harvest-passage.txt)"} > $P/passage_find.txt
# 4 handshake elsewhere (list order: handshake-more)
nice -n 19 python3 -I analysis/signals/hs_all.py "$D" 0.45 $W/none.tsv $A/*LOCUS* $A/*BREADTH* $A/*MOTH* > $P/hs_more.txt
nice -n 19 python3 -I analysis/signals/hs_all.py "$D" 0.45 $W/none.tsv "$B/Third YouTube/"*.{mp4,webm} $A/*DUAL* "$B/Twitter/♐574016.mp4" > $P/hs_more2.txt
py hs_speed.py "$D" 3 $Z/ZUFCHO*.webm $A/*"MOTH 0-"* $A/*"MOTH 17-"* $A/*"MOTH 55-"* "$B/Third YouTube/♐"{RUN.mp4,NEO.mp4,ROOT.webm} $RE $Z/SQEN.mp4 $Z/CREM*.webm > $P/hs_speed.txt
zsh $P/same_audio.sh $P/lists/handshake-more.txt > $P/same_audio.txt
for n in handshake-picture hours-one-per-soundtrack sqen-pair harvest-passage; do py sound_hours.py $P/lists/$n.txt > $P/hours-$n.txt; done
