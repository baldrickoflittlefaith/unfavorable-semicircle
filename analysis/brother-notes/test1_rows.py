"""Times of the main sample in BROTHER 16, for round35.py"""
import csv; from pathlib import Path
def main16():
    o = []
    for r in csv.DictReader(open(Path(__file__).resolve().parent / "shared-16.tsv"), delimiter="\t"):
        if r["sample"] == "A00" and r["semitone"] == "-1" and (not o or float(r["seconds"]) - o[-1] > .9): o.append(float(r["seconds"]))
    return o
