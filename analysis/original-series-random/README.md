Did a common random-number generator pick the letters, titles or season-17 digits of the original series?
December 25 and 26, 2026.  README.txt and README_order.txt describe the earlier steps and are left as they were; CHECKS.txt holds
every mark, control and number of trials, written before each run.

Question
  The original series (seasons 1 to 25, 48,259 videos) has a number title and one of 37 sounds ("letter") per video.  Did .NET's
  System.Random, a one-number generator (LCG) or the Mersenne Twister draw them, and from which seed?

Inputs
  ../videos.csv.  prep.py -> real.txt (old order, one upload clock); prep_best.py -> real_best.txt (new order, both clocks).
  One line per video: season, letter (0-36, 99 where there is none), title.

Result
  No seed was found.  None of the searched settings of .NET's System.Random, seven one-number generators (LCGs) or one
  running glibc or Mersenne Twister stream gives the letters or titles beyond chance.  This does not show that no generator
  was used: it covers only the settings listed below, and only as far as planted series are found there.
  Run G (the last runs, new order): 1,113 screen hits among about 3.0 billion seeds (in the five letter orders 1,107, against
  1,193 for the same commands on the old order);
  their chains are 8 to 14 videos long, where random seeds give 9 to 11, planted series 33 to 918, and the mark is 25.
  No title, digit or one-number-generator hit.  Details: results_g.txt, CHECKS.txt.

Steps (programs; build lines in README.txt)
  1. clock_steps.c, all_seeds.c (processor): every clock-step seed and every seed 0 to 2^31-1, first 2,048 draws.
  2. small_seasons.c, lossy_letters.c, chain_check.c, js.c, lag_scan.py, reuse.py, stream_test.c: small seasons, lost videos,
     generators without a seed (JavaScript 2015, minstd), one shared stream (glibc, Mersenne Twister), reused runs.
  3. gpu_search.cu (graphics card): deep windows, letters with one lost video allowed, titles and digits; lcg.cu: seven
     one-number generators through their whole cycle; mt.cu was written but has no saved run.
  4. Order repair (README_order.txt): planted series under order errors, runs A to F on the processor.
  5. Run G (26 December): run_g.sh, the graphics-card commands of gpu_commands_best.txt on real_best.txt;
     planted check first (planted_g0.txt); second stage hits_g.py and chain_g.sh -> chains_g.txt.

Result tables
  results_g.txt   run G: seeds and settings, best counts against the marks, hits and their chains (table_g.py).
  planted_g0.txt  run G0: the planted check of the binaries before run G.
  chains_g.txt    run G: chain of every screen hit.

Not covered
  - Reach (planted letters, new order, order errors of up to 1 s; order_summary.txt): the deep screen found 6 of 6 trials with
    up to 55% of the videos lost at 1 to 4 draws a video (seasons 4, 5, 7, 13, 16), and at 6 draws up to 35% (45%: 3 to 6 of 6,
    55%: 0 to 2 of 6).  The chain stage was checked under order errors only to 35% lost (162 of 162, run B).  With the file in
    the old order the screen's reach is lower (6 draws, 45% lost: 0 to 3 of 6).  Titles were planted only three times (found
    at 25 to 60% lost).
  - A run that drew more than about 8,000 numbers before a season (65,536 for clock-step seeds) is not seen; nor more than
    8 draws a video, a fresh generator for each video beyond clock steps and 12 draws (per_video.c), or seeds from system
    randomness.
  - The chain stage reads letters only, in the ten seasons that use all 37 sounds (2, 3, 4, 5, 7, 8, 11, 13, 14, 16).
    Letters of seasons 6, 7a, 9 and 10 (0 and 1 only) and the colors of the videos were not searched; dot rows and columns
    only per video (per_video.c).
  - The Mersenne Twister only as one running stream (stream_test.c) and in its first 64 draws per seed (analysis/generator);
    mt.cu has no saved run.  Java, drand48 and PHP only in the earlier folders analysis/generator and analysis/hunt.
  - Season 17's digits are counted by the programs but were not examined further in this step.
