Did .NET's Random make the titles, letters or dots of the original series?  25 December 2026.
prep.py ../videos.csv writes real.txt.  Build: gcc -O3 -march=native -fwrapv -fopenmp X.c -o X -lm (needs AVX-512).
clock_steps.c  every start that is a step of the Windows clock (137,438,953).  Output real_tick.txt.  Planted starts found: 96 of 96 (planted_clock_steps.py, program built as f2).
all_seeds.c    every start from 0 to 2^31-1.  Output all_seeds.txt, in 16 parts.  Planted starts found: 64 of 64 (planted_all_seeds.py, built as h).
per_video.c    a new generator for each video, clock steps only, title at draw 1-12 against letter, column and row at draw 1-12, beside shuffled copies.
digits.py      follow-up of the two starts that reached the mark in real_tick.txt: luck, they do not go on.
Cannot see: a run that had drawn more than about 2,000 numbers before the season began; more than 8 numbers for each video (letters);
letters of seasons 6, 7a, 9 and 10 (only 0 and 1); another generator; system randomness.

Added later on 25 December 2026, with lost videos in mind:
small_seasons.c   seasons 18 to 25 alone (3 to 173 titles each, too few to show in the pooled count): every start, first 128 draws,
                  Next(1000000) and Next() % 1000000.  Planted 9 of 9 and 6 of 6 found.  Real: below every mark.  small_seasons.txt
lossy_letters.c   letters, 2 to 4 draws per video, runs of 5 that may skip one lost video between neighbours; 3,072 draws; clock steps.
chain_check.c     second stage for its candidates: longest chain of a season's letters matched in order, up to 5 lost between neighbours.
                  Planted 70 to 217, random starts 9 to 11; mark 25.  gap_all.txt, gap_verify.txt
js.c, js.py       without a seed: JavaScript's Math.random of 2015 (MWC1616, both forms) and minstd 16807 / 48271, 1 to 8 draws per video,
                  up to 3 lost videos between neighbours.  Planted chains 40 (the cap); real titles at most 2.  javascript_minstd.txt
Loss reached by the first search (planted): letters 1 draw a video to 65%, 4 draws to 45%; titles to 75% in large seasons.
Neighbours posted in the same second, whose order is unsure: 2.3 to 4.8% by season.
If rows are 100 wide, the measured widths (68, 70, 76, 95, 99) mean about 32, 30, 24, 5 and 1% lost.

GPU (25 December 2026, evening).  Build: nvcc -O3 -arch=sm_120 X.cu -o X.  Usage: X real.txt FIRST COUNT DRAWS tick|raw marks_deep.txt [ORDER]
gpu_search_first.cu   first version: letters with one lost video allowed (1-4 draws a video), letters without loss (5-8), titles, season 17's
                      digits (1-8); best window of 2,048 draws.  Planted: 12 of 12 found, starts up to 14,000 draws deep, loss to 55%.
gpu_search_v2.cu      rewrite, about twice as fast: 55 draws a turn so that the state stays in registers; letters and titles/digits in two kernels.
                      Gives the same per-seed totals as the first version (gpu_search_first_totals.cu, mode "totals") for 8,192 of 8,192 seeds.
                      Windows of 2 x 1,045 draws.
gpu_search.cu (now)   third version, build with -DPF_BITS=18: filter of 32 KB with two hashes, so 3 blocks fit on each processor in
                      place of 1.  Same per-seed totals for 4,096 of 4,096 seeds.  About 1.6 times gpu_search_v2.cu (the second version),
                      about 3 times the first.
chain_check_deep.c    second stage for any hit, at its window.  Planted start 9,000 draws deep: chain 1,322; random start: 10.
deep_tick_*.txt       all clock-step starts, 65,536 draws.  Parts 0-2 with the first version, 3-7 with the rewrite.
