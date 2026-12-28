#!/bin/sh
# usage: run.sh DIR  (binaries and titles.txt in DIR; logs written there)
# build first: for p in timeseed full; do gcc -O3 -march=native -fwrapv -fopenmp $p.c -o $p -lm; done  (needs AVX-512; titles.txt from prep.py)
cd "$1" || exit 1
export OMP_NUM_THREADS=2
for f in glibc dotnet mt mtarray phplegacy; do nice ./full titles.txt $f 600 > full_$f.log; done
timeout 3000 nice ./timeseed titles.txt ms glibc msvc mt phplegacy python dotnet java drand48 > ms.log
echo done > run.done
