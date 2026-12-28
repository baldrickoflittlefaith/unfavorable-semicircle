"""Shared by the programs of this folder: the videos of the ten seasons, the better order, and the grid of neighboring sounds. Run everything from the project folder."""
import csv
import datetime as DT
import os

import numpy as np

SIGNS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789*"
SEASONS = "2 3 4 5 7b 8 11 13 14 16".split()
A, B = SEASONS[0::2], SEASONS[1::2]                       # the two halves of CHECKS.txt
CONFUSED = "BC BE CE GC GZ CZ H8 NM PT Q2 UG VZ 3Q".split()


def code(sound):
    return SIGNS.index(sound) if len(sound) == 1 else 36 if sound.startswith("ABC") else -1


def seconds(s):
    return int(DT.datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=DT.timezone.utc).timestamp())


def load(sizes=False):
    """Season -> columns, in the order of videos.csv (file time)."""
    with open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", encoding="utf-8") as f:
        listed = {r["youtube_id"]: seconds(r["upload_time_as_listed"]) for r in csv.DictReader(f, delimiter="\t")}
    rows = {}
    for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
        if r["series"] == "unnamed":
            t = int(r["time_utc_epoch"])
            s = r["season"] if r["season"] != "7" else "7b" if t >= 1429300000 else "7a"
            rows.setdefault(s, []).append((t, listed[r["youtube_id"]], code(r["char"]), int(r["number"]), int(r["r"]), int(r["g"]), int(r["b"]),
                                           os.stat(r["path"]).st_size if sizes else 0, r["audio_md5"]))
    out = {}
    for s in SEASONS + ["17"]:
        c = list(zip(*rows[s]))
        out[s] = dict(file=np.array(c[0]), listed=np.array(c[1]), x=np.array(c[2]), title=np.array(c[3]), color=np.array(c[4:7]).T, size=np.array(c[7]), md5=np.array(c[8]))
    return out


def back(s):
    return 4 if s in ("16", "17") else 6


def better(d, seconds_back, third=None):
    """Order by the earlier of the file time and the listed time less some seconds; ties as in st.py, or by `third`."""
    first = np.minimum(d["file"], d["listed"] - seconds_back)
    return np.lexsort((d["listed"], d["file"], first)) if third is None else np.lexsort((third, first))


def ordered(data):
    """Every column in the better order."""
    out = {}
    for s, d in data.items():
        o = better(d, back(s))
        out[s] = {k: v[o] for k, v in d.items()}
        out[s]["when"] = np.minimum(out[s]["file"], out[s]["listed"] - back(s))
    return out


def grids(parts, k=1):
    """One grid of pairs for each season, as rows of 1,369."""
    g = np.empty((len(parts), 1369))
    for i, x in enumerate(parts):
        a, b = x[:-k], x[k:]
        ok = (a >= 0) & (b >= 0)
        g[i] = np.bincount(a[ok] * 37 + b[ok], minlength=1369)
    return g


def expect(g):
    q = g.reshape(-1, 37, 37)
    return (q.sum(2)[:, :, None] * q.sum(1)[:, None, :] / np.maximum(q.sum((1, 2)), 1)[:, None, None]).reshape(g.shape)


def uneven(g):
    g = g.reshape(37, 37)
    e = g.sum(1, keepdims=True) * g.sum(0) / g.sum()
    return ((g - e) ** 2 / np.maximum(e, 1e-9)).sum()


def U(parts, k=1):
    return uneven(grids(parts, k).sum(0))


def cells(g, e):
    """z of each cell over the seasons given"""
    return (g.sum(0) - e.sum(0)) / np.sqrt(np.maximum(e.sum(0), 1e-9))


a_, b_ = np.divmod(np.arange(1369), 37)
_pairs = {(SIGNS.index(p[0]), SIGNS.index(p[1])) for p in CONFUSED}
_len = {l.split("\t")[0]: float(l.split("\t")[1]) for l in open("analysis/mnat-repo/first/voice_lengths.tsv") if l[0] in SIGNS and l[1] == "\t"}
LENGTH = np.array([_len[c] for c in SIGNS[:36]] + [67.0])
_long = LENGTH > np.median(LENGTH[:36])
_both = (a_ < 36) & (b_ < 36)
_letter = lambda q: q < 26
GROUPS = {
    "same sound": a_ == b_, "next in the alphabet": (b_ == a_ + 1) & _both, "the one before": (b_ == a_ - 1) & _both, "second one later": (b_ > a_) & _both,
    "easily confused": np.array([(a, b) in _pairs or (b, a) in _pairs for a, b in zip(a_, b_)]), "letter and digit": _both & (_letter(a_) != _letter(b_)),
    "alike in length": _both & (_long[a_] == _long[b_]), "* and any": (a_ == 36) | (b_ == 36)}
GMASK = np.array(list(GROUPS.values())).astype(float)


def pval(real, copies, two=False):
    copies = np.asarray(copies, float)
    if two:
        m = copies.mean(0)
        return ((abs(copies - m) >= abs(real - m) - 1e-9).sum(0) + 1) / (len(copies) + 1)
    return ((copies >= real - 1e-9).sum(0) + 1) / (len(copies) + 1)
