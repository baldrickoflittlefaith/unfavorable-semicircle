# Check 3. GPY is a Python with torch and a graphics card; resized.py gives the same on the processor, about 30 minutes a picture.
cd "$(dirname "$0")/../.." || exit 1
for t in CULLET COMPOSITE THUMB STEM DUAL LOCUS HARVEST BERING; do nice $GPY -B analysis/cullet-moth/resized_gpu.py $t; done > analysis/cullet-moth/resized.txt
