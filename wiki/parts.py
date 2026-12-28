"""Finds the single pictures in a picture that is joined from several, so that each can have an address of its own.

The caption says how many there are and where: "(left)", "Middle:", "bottom". The cut is made in the empty strips between them.
A picture is left whole where the caption and the strips do not agree. wiki/parts.tsv corrects single pictures: PATH, then "whole", or the cuts by hand."""
import re
from pathlib import Path
import numpy as np
from PIL import Image

VERSION = 1   # to be raised when the cuts are found in another way
ACROSS, DOWN = ("left", "middle", "right"), ("top", "middle", "bottom")
SAME = {"above": "top", "upper": "top", "below": "bottom", "lower": "bottom", "center": "middle"}
PLACE = re.compile(r"(?:\((?:the )?(?:far )?|(?:^|[.;,] |\bthe )(?:on the |at the )?)(left|right|middle|center|top|bottom|above|below|upper|lower)(?:\)|:|,| (?:panel|picture|drawing|part|row|half|one|side)\b)", re.I)
HAND = {l.split("\t")[0]: l.split("\t")[1:] for l in (Path(__file__).parent / "parts.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#"} if (Path(__file__).parent / "parts.tsv").exists() else {}


def named(caption):
    """The places that the caption names, in order: ("left", "right"), or () if it does not divide the picture."""
    said = {SAME.get(w.lower(), w.lower()) for w in PLACE.findall(re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]|\[([^\]]*)\]\([^)]*\)", r"\1\2", caption).replace("**", ""))}
    across, down = {"left", "right"} <= said, {"top", "bottom"} <= said
    if across == down: return ()
    return tuple(w for w in (ACROSS if across else DOWN) if w in said)


def strips(full):
    """(start, end) of each run of empty lines that has something on both sides."""
    at = np.flatnonzero(full)
    if not len(at): return []
    return [(a + 1, b) for a, b in zip(at[:-1], at[1:]) if b - a > 1]


def boxes(path, places):
    """One box (x0, y0, x1, y1) for each place, or [] where the empty strips do not fit the caption."""
    a = np.asarray(Image.open(path).convert("RGB")).astype(int); h, w = a.shape[:2]
    edge = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]); colours, n = np.unique(edge, axis=0, return_counts=True); ground = colours[n.argmax()]
    ink = (abs(a - ground) > 12).any(2); axis = 0 if places[-1] == "right" else 1
    k = len(places) - 1; long = w if axis == 0 else h; wide = lambda g: g[1] - g[0]
    gaps = sorted(strips(ink.any(axis)), key=wide, reverse=True)
    clear = len(gaps) >= k and wide(gaps[k - 1]) >= max(4, long * .004) and (len(gaps) == k or wide(gaps[k - 1]) >= 1.3 * wide(gaps[k]))
    if not clear:   # no strips stand out: parts of equal size are cut at the widest strip near each expected place, which may have a color of its own
        plain_line = (abs(a - np.median(a, axis, keepdims=True)) > 12).any(2).any(axis); gaps = []
        for n in range(1, k + 1):
            near = [g for g in strips(plain_line) if abs((g[0] + g[1]) / 2 - long * n / (k + 1)) < .06 * long and wide(g) >= 4]
            if not near: return []
            gaps.append(max(near, key=wide))
    cuts = [0, *sorted((g[0] + g[1]) // 2 for g in gaps[:k]), long]; out = []
    for s, e in zip(cuts, cuts[1:]):
        part = ink[:, s:e] if axis == 0 else ink[s:e]; ys, xs = np.flatnonzero(part.any(1)), np.flatnonzero(part.any(0))
        x, y = (s, 0) if axis == 0 else (0, s); out.append((x + xs[0], y + ys[0], x + xs[-1] + 1, y + ys[-1] + 1))
    if axis == 0: out = [(x0, min(b[1] for b in out), x1, y1) for x0, _, x1, y1 in out]
    else: x0, x1 = min(b[0] for b in out), max(b[2] for b in out); out = [(x0, b[1], x1, b[3]) for b in out]
    size = [(b[2] - b[0]) * (b[3] - b[1]) for b in out]
    return [tuple(map(int, b)) for b in out] if min(size) > .12 * max(size) else []


def parts(path, ref, caption):
    """[(place, box)] for a joined picture, [] for any other."""
    if (by_hand := HAND.get(ref)) == ["whole"]: return []
    if by_hand: return [(n, tuple(map(int, b.split(",")))) for n, b in (x.split("=") for x in by_hand)]
    places = named(caption)
    return list(zip(places, boxes(path, places))) if places else []
