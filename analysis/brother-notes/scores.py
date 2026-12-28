"""Writes the scores: every voice's notes.   WORK=.. python -B scores.py   -> scores.tsv"""
import os, voices; from pathlib import Path
W = Path(os.environ["WORK"]); f = open(Path(__file__).resolve().parent / "scores.tsv", "w"); print("soundtrack", "voice", "samples_joined", "seconds", "semitone", sep="\t", file=f)
for v in ("0", "1", "2", "4", "5", "13", "15", "16", "32", "45", "48", "RATE1"):
    V, mem = voices.voices(W / ("with-16-RATE.tsv" if v == "RATE1" else "notes-%s-0.40.tsv" % v))
    for k in sorted(V, key=lambda k: -len(V[k])): [print(v, k, len(mem[k]), "%.3f" % t, s, sep="\t", file=f) for t, s in V[k]]
