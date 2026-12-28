Order repair, 25 December 2026 (added beside README.txt, which is left as it was).
The old order (prep.py -> real.txt) follows one upload clock.  The new order (prep_best.py -> real_best.txt) uses st.season(),
both clocks.  Same videos and letters per season; only the order differs.  Processor only; nothing run on the graphics card.

prep_best.py      writes real_best.txt, order_key.txt (both times and the sort key per video), ids_old.txt.  Needs ST_TMP.
order_compare.py  -> order_compare.txt: next neighbours shared by the orders, shared runs, near ties, sensitivity to the offset.
cpu_score.c       processor copy of gpu_search.cu's count for single seeds, plus clock_steps.c's first-2048 count.  Gives the
                  GPU's values for the planted seeds of gpu_planted.txt (same count and window for 7 of 8 planted seeds checked; the eighth
                  differs because the GPU run used fewer draws).  build/cpu_score.
order_plant.py    planted series under order errors: true order = new order with near ties (<= TAU s) swapped at random,
                  videos lost before posting, the file written in the old or the new order.
order_trials.py   run A -> order_trials_A_*.txt, order_summary.py -> order_summary.txt (share found, old against new).
order_chain.py    run B -> order_chain_*.txt: second stage (chain_check_deep.c) on planted series, old against new.
order_seedless.py run C -> order_seedless.txt: js.c and lag_scan.py on planted series, old against new.
Reruns on real_best.txt: stream_best.txt, js_best.txt, season_lag_best.txt, reuse_best.txt, orders_chains_best.txt,
                  s16_confirm_best.txt, s17_confirm_best.txt.  All below their marks.
gpu_commands_best.txt  the graphics-card runs for the new order, with times; not run.
CHECKS.txt        marks, controls and trials, written before each run; later additions marked.
Work split: full seed scans belong on the graphics card; plants, second stages and seedless scans on the processor.
