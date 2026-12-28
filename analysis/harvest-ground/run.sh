# Everything again, in order. Needs curl, gdal, numpy, scipy, matplotlib, pillow; under 1 GB of memory; about 15 minutes with the network.
# GROUND_WORK holds the windows of the height model. level.py also needs what analysis/harvest-place/run.sh leaves in PLACE_WORK (ever.bin).
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; P="nice ${PY:-python3} -B"
$P surface.py > surface.txt; $P second_check.py > second_check.txt; $P detail.py > detail.txt; $P figure.py
$P level.py "$PLACE_WORK/ever.bin" > level.txt
