#!/bin/sh
# All steps, from the project's top folder: sh analysis/file-chains/run.sh PYTHON-WITH-SCIPY PYTHON-WITH-TORCH TEMPDIR ("list" of soundtracks: analysis/depth-elsewhere/list.tsv)
# The first 78 clock jobs were read with every 2nd, 3rd and 4th value and in up to 16 pieces; see CHECKS.txt for the cuts.
F=analysis/file-chains; L=analysis/depth-elsewhere/list.tsv
$1 -B $F/clock.py $L $F/clock.tsv; $1 -B $F/jobs.py $F/clock.tsv $L $F/jobs.tsv; $1 -B $F/jobs2.py $F/clock.tsv $L $F/jobs.tsv $F/jobs2.tsv
$2 -B $F/ours.py "$3" $F/ours.tsv
$2 -B $F/texts.py noise analysis/season15/inputs/noise.pkl $F/texts_noise.tsv
$2 -B $F/texts.py clock $F/jobs_first.tsv $F/texts_clock.tsv 2; $2 -B $F/texts.py clock $F/jobs_locus.tsv $F/texts_clock.tsv 4
$2 -B $F/texts.py own $L $F/texts_own.tsv first; $2 -B $F/texts.py clock $F/jobs_locus360.tsv $F/texts_locus.tsv
$1 -B $F/hits.py $F/texts_clock.tsv $F/texts_locus.tsv $F/texts_own.tsv $F/texts_noise.tsv > $F/hits.txt
sh $F/second_all.sh $1 > $F/second.txt; $1 -B $F/kind.py $F/jobs_kind.tsv $F/kind.txt "$3"; $1 -B $F/figure.py; $1 -B $F/figure_finds.py
