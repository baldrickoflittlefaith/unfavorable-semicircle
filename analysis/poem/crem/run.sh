#!/bin/bash
# run.sh TORCH_PYTHON NEMO_PYTHON OUT : repeats everything in this folder, from the project folder. About 2.5 hours on a busy 6-core processor, no graphics card.
# TORCH_PYTHON: analysis/voice-hunt/requirements.txt. NEMO_PYTHON: nemo_toolkit 3.0.0 with numba, transformers 4.57.6. Models as listed in that requirements file. voice.py also needs onnxruntime 1.32.0 in OUT/lib.
set -e; ulimit -v 12000000; export CUDA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 MALLOC_ARENA_MAX=2 NUMBA_CACHE_DIR=$3/nbc; H=analysis/poem/crem; O=$3; mkdir -p $O/verse; T="nice $1 -I"; N="nice $2 -I"
C=one-offs/second-channel/CREM-XCDr5WjuMbw.webm; B="archive-org/unfavorablesemicircle_201912/youtube2/♐BROAD 0-pyxlwyGrvPI.webm"
for n in 19221 1322; do [ -s $O/verse/$n.txt ] || curl -sSL -o $O/verse/$n.txt https://www.gutenberg.org/cache/epub/$n/pg$n.txt; done
$T -c "
from wordfreq import top_n_list; import re,sys
open(sys.argv[1],'w').write(chr(10).join([x.upper() for x in top_n_list('en',40000) if re.fullmatch('[a-z]+',x)][:20000]))" $O/verse/words.txt
$T $H/emit.py $C 0 42 $O/crem.npz; $T $H/emit.py "$B" 440 42 $O/broad.npz          # copies kept here as letters-heard-*.npz
$N $H/score.py $O/crem.npz $O/broad.npz $O/verse > $O/score-crem.txt                  # tests 1 to 4, words, readings
$N $H/whisper_score.py $C "$B" $O/verse 19.5 40.7 > $O/whisper-test5.txt
for h in 1 2 12t; do $N $H/whisper_more.py $C "$B" $O/verse 19.5 40.7 $h > $O/whisper-more-$h.txt; done      # 12t = whisper-times.txt
$N $H/voice.py $O/lib ~/.cache/huggingface/hub/models--Wespeaker--wespeaker-voxceleb-resnet293-LM/snapshots/*/voxceleb_resnet293_LM.onnx $PWD > $O/voice.txt
$T $H/clip.py $C $O/clip.wav; ffmpeg -nostdin -v error -y -i $O/clip.wav -b:a 80k $O/CREM-whole-cleaned.mp3
