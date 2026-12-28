#!/bin/bash
# The six tests in the order they were run. Start in the project folder with PY (Python with scipy and numba), OLDWORK (work folders of the older studies) and WORK (a folder for large files) set.
#   PY=... OLDWORK=... WORK=... bash analysis/rerun-shapes/run.sh
. analysis/rerun-shapes/env.sh; mkdir -p "$WORK"
r() { o=$1; shift; echo "$o $(date +%T)"; $P $R/"$@" > $R/$o.txt 2> "$WORK/$o.err" || echo "FAILED $o"; }
A="dual locus stem cullet diagonal point breadth"
r t1 t1_dither.py; r t1c t1_inside.py                                     # 1. dithering
r t2_list t2_orders.py list                                               # 2. which videos have no known width
r t3_repeat t3_repeat.py                                                  # 3. the old numbers
r t4_old t4_layers.py old; r t4_new t4_layers.py new                      # 4. layers
r t2_made t2_orders.py made                                               # 2. controls
r t3_control t3_pairs.py control; r t3_laid t3_pairs.py laid; r t3_lists t3_pairs.py lists
r t2_real t2_orders.py real; r t2_strand t2_strand.py
r t5_solid t5_mirror.py solid; r t5_pieces t5_mirror.py pieces; r t5_list t5_mirror.py list   # 5. symmetry
export NUMBA_NUM_THREADS=4
r t6_repeat t6_models.py repeat; r t6_control t6_models.py control $A; r t6_search t6_models.py search dual cullet point   # 6. models
r t6_gapcontrol t6_models.py gapcontrol ${A#dual }; r t6_gap t6_models.py gap ${A#dual }   # long: over an hour
r t3_again t3_again.py; r t2_strand2 t2_strand2.py; r t6_self t6_self.py  # added after seeing results
r t6_dual t6_dual.py; r t2_strand3 t2_strand3.py; r t3_five t3_five.py
