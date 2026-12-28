# Text hidden under or inside the soundtracks: the commands, one at a time. S is a scratch folder. DICT is an English word list (hunspell en_US.dic).
# Every program with core.py stops itself at 2.9 GB. survey.jsonl and clips.jsonl grow to about 16 MB each and are not kept here.
cd "$(dirname "$0")/../.."; S=${S:?set S}; DICT=${DICT:?set DICT}; Q=analysis/quiet-text; export QT_TABLES=$S/letters.npz QT_TMP=$S OMP_NUM_THREADS=1
PY="nice python3 -B"; SC="nice python3 -B"
python3 -c 'import random,sys; L=sorted(open("analysis/side-difference/list.tsv")); random.seed(11); random.shuffle(L); sys.stdout.writelines(L)' > $S/list.tsv   # the order does not affect the result
$SC $Q/letters.py $S/letters.npz                                  # letter tables
$PY $Q/survey.py $S/list.tsv $S/survey.jsonl       # every held soundtrack
$PY $Q/reach.py $S/reach.tsv                       # planted text
$SC $Q/edge.py $S/list.tsv $S/edge.tsv             # flat low bands that end suddenly
grep -Ff $Q/results/swap_ids.txt $S/list.tsv > $S/half2.tsv
$PY $Q/survey.py $S/half2.tsv $S/swap.jsonl --swap # half2.tsv: 87 two-sided sounds under 40 minutes, lines of list.tsv
$PY $Q/clips.py $S/clips.jsonl                     # first-channel clips (stopped after 75,980), then Twitter
$PY $Q/clips.py $S/clips_tw.jsonl --twitter 2000   # 2,000 Twitter clips at random
$PY $Q/survey.py $S/list.tsv $S/back.jsonl --back --only GEN.mp4 "BRILL 50079" HULL CRIMP "BROTHER 13-RT" "CLEAN 2-" "DELOCK-Nt" "LOVE-"
$PY $Q/clock_test.py $S/survey.jsonl $S/list.tsv $DICT 49.4
$SC $Q/gen_wave.py
python3 $Q/judge.py $S/survey.jsonl $S/list.tsv 25
python3 $Q/plain_words.py $DICT $S/survey.jsonl $S/swap.jsonl $S/back.jsonl $S/clips.jsonl $S/clips_tw.jsonl
