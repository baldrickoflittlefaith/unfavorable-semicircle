JPEG pictures in season 15's sounds: brightness levels from the coarse (DC) scan, and two new one-bit pictures.
Input: ../inputs/noise.pkl, ../ue4/firbase.npy, ../files/jpeg/*_refine.npy. List: analysis/inputs/season-15-jpeg-recovery.tsv.  Everything: sh run.sh EMPTYFOLDER
CHECKS.txt  acceptance checks, with the date order they were written in
ref.c, refine.py  re-read the raw-bit scans with a two-way neighbour preference
joint.c/.py       fit one map of levels to both scans at once; every trial is scored on the sound
joint3.c/.py      the same with colour layers and a mode that counts forwards from the start
not-used/         earlier decoders that failed (a beam search that also needed too much memory), and a search over row bands with a flawed score
