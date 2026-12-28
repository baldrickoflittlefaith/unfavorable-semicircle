IS BROTHER AN EDGE-FILTERED COPY OF A PUBLISHED TEXTURE?  (24 December 2026)   Answer: no copy among 1,901 textures. Marks and every change: CHECKS.txt. Numbers: result.txt.
TORCH = a Python with torch and numpy; PY = a Python with numpy, scipy, Pillow, matplotlib. W = an empty work folder. Downloads are only read as data. Everything with nice.
 1  PY -B -I measure.py W/brother.npy > measure.txt ; PY -B -I levels.py > levels.txt          BROTHER alone; then CHECKS.txt was written
 2  python3 -I fetch_swh.py W/starter.tsv W/starter W/starter-log.tsv                          114 starter-content textures by fingerprint, one at a time (starter-files.tsv: blob, bytes, sha256, name)
 3  curl the seven archives in archives.tsv, each into W/dl/<archive>/
 4  PY -B -I pack.py W/store W/list.tsv OLD_TEX.pkl W/starter W/dl/*/*                         OLD_TEX.pkl: step 8 of analysis/unreal/README.txt. The list is textures.tsv
 5  TORCH -B -I search.py W/brother.npy W/store W/list.tsv W/A.tsv A ; the same with B           first run, with the leaning layout (results/*-first-layout)
 6  PY -B -I control.py make W/store W/list.tsv W/controls 24
 7  PY -B -I joins.py > joins.txt ; PY -B -I layout.py W/brother-even.npy even                  second run (results/*-second-layout): one colour dropped at every second join
    PY -B -I surplus.py > surplus.txt ; PY -B -I layout.py W/brother-exact.npy exact           THE EXACT LAYOUT, used for result.txt. Both prints are in layout.txt
 8  TORCH -B -I search.py W/brother-exact.npy W/store W/list.tsv W/A.tsv A ; TORCH -B -I control.py run W/store W/list.tsv W/controls W/controls.tsv exact
    TORCH -B -I control.py run W/store W/list.tsv W/controls W/controls-even.tsv even          BROTHER's surplus with the second run's correction: how blind was it?
    TORCH -B -I search.py W/brother-exact.npy W/store W/list.tsv W/B.tsv B
    Second run only: brother-even.npy, "control.py run ... drift", and search.py PICS.npz ... O    (PICS.npz: prep.py in analysis/families/brother-lock)
 9  PY -B -I judge.py W/brother-exact.npy W/store W/list.tsv W/controls W/A.tsv W/B.tsv W/controls.tsv exact > result.txt
    PY -B -I judge.py W/brother-even.npy W/store W/list.tsv W/controls W/A-second.tsv W/B-second.tsv W/controls-even.tsv even > results/result-even-on-true-surplus.txt
10  PY -B -I seams.py PICS.npz > seams.txt ; PY -B -I figure.py W/A.tsv W/controls.tsv scores.png
Columns of results/A, B, O: texture number, target (0 = BROTHER, others = cut-ups), score, likeness, sign, resolution, repeats or size, channel, filter, turn, place down, place across.
