PROJECT=$(cd "$(dirname "$0")/../../.." && pwd)
export OMP_NUM_THREADS=2
nice /tmp/work/speech-venv/bin/python -I $PROJECT/analysis/voice-hunt/scan.py $PROJECT/analysis/voice-hunt it_pri.tsv out > scan3.log 2>&1
nice /tmp/work/speech-venv/bin/python -I $PROJECT/analysis/voice-hunt/scan.py $PROJECT/analysis/voice-hunt items.tsv out 2000 > scan4.log 2>&1
