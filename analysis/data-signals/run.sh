# Commands in order.  The survey was stopped before the last six files; see CHECKS.txt. PY = Python with numpy and scipy, REAL = folder of the downloads of controls.tsv (NAME/a.*), S = scratch folder. Run from the project folder.
D=analysis/data-signals
$PY $D/make.py $S/own
$PY $D/reach.py $REAL $S/own $S/work $D/reach.tsv          # controls, 13 speeds, 4 compressed versions
$PY $D/reach_table.py $D/reach.tsv > $D/reach.txt
$PY $D/figure.py $D/reach.tsv $D/reach.png
$PY $D/survey.py $S/short.tsv $S/sv                        # 552 files under 2 hours, speeds 1/16 to 16 (lists cut from analysis/side-difference/list.tsv)
$PY $D/survey.py $S/long.tsv $S/lg 0.0625 4                # 29 files of 2 hours or more, speeds 1/16 to 4
$PY $D/survey.py $S/rec.tsv $S/rc                          # 8 sounds freed of a slowdown
$PY $D/survey.py $S/notdata.tsv $S/nd                      # music and speech
python3 -I $D/summary.py $S/sv $S/lg $S/rc > $D/hits.txt
python3 -I $D/morse_waves.py $S/sv $S/lg $S/rc > $D/morse-waves.txt
$PY $D/open_tape.py $S/sv $S/lg > $D/tape-opened.txt
$PY $D/open_hits.py $REAL $S/own $S/sv $S/lg $S/rc > $D/hits-opened.txt
python3 -I $D/leads.py $S/sv $S/lg $S/rc > $D/leads.txt
python3 -I $D/export.py . $D/survey.tsv $S/sv $S/lg $S/rc $S/nd
$PY $D/handshake.py ZUFCHOVIDEO $REAL analysis/side-difference/list.tsv $S/work $D/handshake.tsv $S/notdata.tsv
$PY $D/handshake_detect.py ZUFCHOVIDEO RELOCKVIDEO > $D/handshake-detect.txt
$PY $D/varicode_check.py $D $S/sv > $D/relock-psk31.txt
$PY $D/mix.py $REAL $S/own $S/work $D/mix.tsv WINGSETVIDEO LOVEVIDEO; python3 -I $D/mix_table.py $D/mix.tsv > $D/mix.txt
