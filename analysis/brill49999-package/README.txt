WHICH UNREAL FILES ARE PLAYED IN THE RIGHT CHANNEL OF THE LONG BRILL 49999?  (24 December 2026)   Marks, failures and changes: CHECKS.txt
Python with numpy, scipy, matplotlib (PY below, always with -B), run from the project folder. export B49999=WORK W=10
WORK = the work folder of analysis/brill49999-signal after its steps src, rows, est, seq (a.f32, src.npy, first.npy, stream.npy, stream_n0.npy). HEADS = public Unreal files, first 90,001 bytes each (addresses: analysis/season15/files/genuine-files.tsv). NOISE = analysis/season15/inputs/noise.pkl
1  PY waves.py NOISE WORK WORK/waves.pkl  > waves.txt      season 15's noises laid on 0:00-2:30: the first file
2  PY tables.py NOISE WORK                > tables.txt     single columns of its export rows (tables-wrong-start.txt: before the start was corrected)
3  PY tables2.py NOISE WORK               > tables2.txt    order of its rows (tables2-wrong-start.txt: before the correction)
4  PY chain.py joined 623                                  exact sizes and offsets of the second file: failed, stopped
5  PY compare.py HEADS [folders of fetched files] > compare.txt     second file against public packages, with control
6  python3 -I todo.py HEADS analysis/unreal/listing-files.tsv TODO; python3 -I counts.py TODO counts.tsv SECONDS     numbers of exports and imports of further public files (here without the address column)
7  fetched-files.tsv: seven files fetched whole by git hash from Software Heritage, compared in step 5, not kept
8  PY whole.py > whole.txt     where whole numbers of four bytes stand in the whole channel
9  PY others.py NOISE > others.txt     season 15's noises on the whole channel at three speeds
10 PY kind.py HEADS [folders] > kind.txt     map or Blueprint: not decided
11 PY figure.py NOISE figure.png
