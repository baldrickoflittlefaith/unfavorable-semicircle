TWO STATEMENTS BY mnat, TESTED (24 December 2026). Marks, failures and changes: CHECKS.txt. PY = Python with numpy, scipy, Pillow, always with -B; run from the project folder. WORK = an empty folder outside the project.
A. BRILL 49999 and jfxwebkit.dll. Fetch the packages of files.txt and unpack jfxwebkit.dll (7z); never run them.
1  ffmpeg -i "one-offs/second-channel/♐BRILL 49999-D9X9r2QYFlc.webm" -map 0:a:0 -f f32le WORK/a.f32
2  PY search.py WORK/a.f32 FILE WORK/NAME.tsv plain 5000        (and "scrambled"; about 3 minutes a file, under 2 GB)
3  PY lines.py WORK/*.tsv > lines.txt                            which pieces lie on one line
4  PY decide.py WORK/a.f32 FILE > decide-8u66.txt                 THE DECISIVE RUN: held-out pieces at the calculated byte
5  PY addresses.py WORK/a.f32 FILE > addresses.txt                the addresses in the tables (mark failed, see CHECKS.txt)
6  PY cover.py WORK/a.f32 FILE > cover.txt                        which seconds and which bytes
B. The two pictures
7  PY pictures.py pictures.png > pictures.txt                     both clips decoded without comparing neighbouring blocks
8  PY mnat_frame.py 187.9 (and 187.7, 188.1) > mnat_frame.txt       mnat's drawings against the layers of our page; needs mnat's video
