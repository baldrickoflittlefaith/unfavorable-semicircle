# vote.sh ITEMS.tsv OUTDIR PY_TORCH PY_NEMO : cut every window of vote-windows.tsv in 30 treatments and transcribe with parakeet v3 and v2
H=$(cd "$(dirname "$0")" && pwd); export OMP_NUM_THREADS=2; mkdir -p $2
while IFS=$'\t' read -r k i c s l sp; do nice $3 -I $H/variants.py $H $1 $2/wav $i $c $s $l $sp </dev/null; done < $H/vote-windows.tsv
nice $4 -I $H/parakeet.py $2/parakeet.tsv $2/wav/*.wav
