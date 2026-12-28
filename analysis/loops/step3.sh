# LOOPS=workfolder bash analysis/loops/step3.sh TORCHPYTHON      after returns.py, controls3.py; loop.f32 (fold.py of analysis/fond-left) in LOOPS
export OMP_NUM_THREADS=1; ulimit -v 24000000; T="nice $1 -B analysis/loops/passage.py"; L=$LOOPS
grep 70.56 $L/ctl3.tsv > $L/ctl3b.tsv; grep -E "^(f37feab9|cd92ddab)" $L/list.tsv > $L/hr.tsv; grep ^638dfa2d $L/list.tsv > $L/dl.tsv
$T $L/loop.f32 ctl3a.tsv $L/ps_ctl2.tsv; $T $L/loop.f32 ctl3b.tsv $L/ps_ctl2.tsv Sq
$T $L/p_harvest.f32 hr.tsv $L/ps_harvest.tsv A1,B1,SA1,SB1; $T $L/p_delock.f32 dl.tsv $L/ps_delock.tsv A1,B1,SA1,SB1; $T $L/p_redloc.f32 hr.tsv $L/ps_redloc.tsv A1,fine
$T $L/loop.f32 list.tsv $L/ps_all.tsv
