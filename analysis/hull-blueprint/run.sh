# run.sh TORCH_PYTHON PYTHON HULL.npy HEADS WORK : the steps in order. HULL.npy: from hull-broad-bytes/phase.py. HEADS: the first 90 kB of the public packages of season 15, named by hash, with ../urls.txt beside the folder. WORK: empty folder. About 25 minutes with a graphics card. Written afterwards; not run from start to finish.
set -e; cd "$(dirname "$0")"; T="nice $1 -B"; P="nice $2 -B"; X="$3"; H="$4"; W="$5"; U="$H/../urls.txt"
python3 -I versions.py $H > versions.txt; $T held.py $X $W/held.npz $H; $P held_read.py $W/held.npz > held.txt; $P held_versions.py $W/held.npz > held_versions.txt; python3 -I feature_dates.py $H > feature_dates.txt
python3 -I fib.py $H > fib.txt; python3 -I index_forms.py $H > index_forms.txt; $T opening.py $X $W/opening.npy > opening.txt; $T index.py $W/opening.npy $X > index.txt
$T layout.py $X $H > layout.txt; $P clock.py $X > clock.txt; $P overlap.py $X > overlap.txt
for p in A B A2 B2; do $T compose.py $X $H $W/c_$p.npz 128 32 $p; done; $P namelist.py $W/c_A.npz $W/c_B.npz $H $U .985 > namelist.txt; $P texts.py $W/c_A.npz $H $U .97 > texts_first.txt; $P texts.py $W/c_B.npz $H $U .97 > texts_second.txt
$T event.py $X $H > event.txt; for p in A B; do for v in 352-385 401-413 434-434 451-451 482-482; do $T compose.py $X $H $W/v_${p}_$v.npz 256 32 $p $v; done; done; $P versions_pieces.py $W > versions_pieces.txt
python3 -I chance.py $H $U > chance.txt; python3 -I joint_fields.py $H > joint_fields.txt; $T played.py $H $U $W > played.txt; $T played.py $H $U $W 434-434 > played_47.txt
python3 -I fingerprint.py index.txt $H > fingerprint.txt; $P figure.py hull-blueprint.png
# middle.py was run with $W/compose.npz of an earlier form of compose.py (one piece throughout, clock 0.25, loudness 1, 1.8, 2.85); that form is not kept, so its last line cannot be repeated from here.
# outside: python3 -I search.py $W/repos.json; python3 -I fetch.py $W/repos.json KNOWN $W/dl downloads-files.tsv; python3 -I fingerprint.py index.txt $W/dl
