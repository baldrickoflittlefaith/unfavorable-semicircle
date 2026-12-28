fire_match.py  0ab8597b = stock StarterContent Blueprint_Effect_Fire.uasset (needs a genuine copy, git blob 6cfd6f11, 8332 bytes)
uasset.py      reads the tables of genuine .uasset files
vocab.py       builds vocab.pkl (names per genuine file) from ./heads/<blob> and ./urls.txt ("blob url" lines)
names.py       run where vocab.pkl, firbase.npy are: names.py clip maxbytes sigma-schedule unknown-penalty noise.pkl (SCR=1 scrambles the letters as a control)
picture.py     noise.pkl out.png 18 0 -> pictures_clean.png (caf5ccfe, d7eb3980, both averaged, 06c77a84)
names_*.txt    byte offset, length, best known name, rms error; '?' = no known name. Names with a rare or project-specific look are often wrong guesses of the right length.
