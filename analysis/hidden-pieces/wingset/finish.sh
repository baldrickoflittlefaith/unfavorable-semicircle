# waits for the first 41 rows of D, stops that process (the made sounds run in D2), then starts C on the made sounds in the free place
export CUDA_VISIBLE_DEVICES=""; PY="nice python3 -B"
while [ $(wc -l < D.txt) -lt 41 ]; do sleep 2; done; kill $1
$PY run.py LIST | tail -n 15 | tr '\n' '\0' | xargs -0 $PY ../../../analysis/hidden-pieces/lead_check2.py > C2.txt 2>C2.err
while [ $(wc -l < C.txt) -lt 56 ]; do sleep 2; done; kill $2
while [ $(wc -l < D2.txt) -lt 30 ]; do sleep 2; done
echo finished
