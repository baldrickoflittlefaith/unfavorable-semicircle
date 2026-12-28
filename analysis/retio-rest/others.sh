# others.sh THIS_FOLDER SCRATCH FOLDER_OF_OTHER_RECORDS : tempo.py on other soundtracks and records
cd $1; S=$2; P=../../one-offs; run(){ echo "### $1"; nice python3 -B tempo.py $S/straight.npz "$2" 25 3 .5 2.2 1; }
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
run DELOCK $P/first-channel/*DELOCK*; run LOVE $P/second-channel/LOVE*; run WINGSET $P/second-channel/WINGSET*; run LANYARD $P/second-channel/*LANYARD*; run LONE $P/second-channel/LONE*; run SQEN $P/second-channel/SQEN*; run CREM $P/second-channel/CREM*; run other1 $3/other1.mp3; run other2 $3/other2.mp3; run FOLD $P/second-channel/*FOLD*; run CRIMP $P/second-channel/*CRIMP*; run UPRIGHT $P/second-channel/*UPRIGHT*; echo ALLDONE
