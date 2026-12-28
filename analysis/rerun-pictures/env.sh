# sourced by the run scripts: one thread, 6 GB address space. Run from the project folder; PY = a Python with numpy, scipy, Pillow, numba; WORK = a temporary folder
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; ulimit -v 6000000; R=analysis/rerun-pictures; P="nice $PY -B"
