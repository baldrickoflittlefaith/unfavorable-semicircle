# From the project folder: export S2_TMP=$PWD/work/season-17-width (holds pics/); . analysis/season-17-width/env.sh ; then start.sh or pt analysis/season-17-width/run.py 1
export OMP_NUM_THREADS=2 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
# NVIDIA's sharing service, for these processes only: kernels of several processes run side by side. Time only.
export CUDA_MPS_PIPE_DIRECTORY=$S2_TMP/mps CUDA_MPS_LOG_DIRECTORY=$S2_TMP/mps-log; mkdir -p $CUDA_MPS_PIPE_DIRECTORY $CUDA_MPS_LOG_DIRECTORY
echo get_server_list | nvidia-cuda-mps-control >/dev/null 2>&1 || nvidia-cuda-mps-control -d
pt(){ nice python3 -B -u "$@"; }
