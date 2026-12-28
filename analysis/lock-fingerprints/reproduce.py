"""Repeats tukkek's steps of 7 April 2024 on LOCK's sound and compares the bits with the files of the archive.
  nice python3 -I -B reproduce.py LOCK.mkv FOLDER_OF_THE_UNPACKED_ARCHIVE > reproduce.txt
Rule found by comparing the 2,352 brightnesses printed in LOCK.log with the sound: LEFT channel, resampled to
480 samples a second (100 of LOCK's samples each), brightness = 1/2 - height/2 (inverted), bit = 1 if >= 0.4."""
import re, subprocess, sys, numpy as np
video, folder = sys.argv[1:]
MARKS = {"PE": "4d5a", "JPG": "ffd8ffe0", "GZIP": "1f8b", "BZIP": "425a", "ICO": "00000100", "TXTa": "fffe0000"}
EXT = {"PE": "pe", "JPG": "jpg", "GZIP": "gz", "BZIP": "bz", "ICO": "ico", "TXTa": "txt"}
def sound(resampler):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample=480:resampler={resampler}", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True)
    return np.frombuffer(r.stdout, "<f4").astype(float)
def places(bits, mark):
    s = bin(int("1" + mark, 16))[3:]; t = bits.astype(np.uint8).tobytes(); p = bytes(int(c) for c in s); out = []; i = t.find(p)
    while i >= 0: out.append(i); i = t.find(p, i + 1)
    return out
log, name = {}, ""; P, V = [], []
for line in open(folder + "/LOCK.log"):
    if m := re.match(r"Searching: (\w+)", line): name = m[1]; log[name] = []
    if m := re.match(r"\d+/\d+ @ ([\d,]+) \[(.*)\]", line):
        p = int(m[1].replace(",", "")); log[name].append(p); v = m[2].split(", "); P += range(p, p + len(v)); V += map(float, v)
P, V = np.array(P), np.array(V)
print("marks in the log:", {k: len(v) for k, v in log.items()}, "together", sum(map(len, log.values())), "| brightnesses printed:", len(V))
theirs = np.unpackbits(np.fromfile(folder + "/LOCK.1.gz", "u1")); first = log["GZIP"][0]
print(f"longest file, LOCK.1.gz: bits {first:,} to {first + len(theirs):,}")
for r in ("swr", "soxr"):
    y = sound(r); b = .5 - y / 2; got = np.clip(b, 0, 1)[P]
    print(f"\nRESAMPLER {r}: {len(y):,} values; brightness against the log: likeness {np.corrcoef(got, V)[0,1]:.4f}, within 0.06 at {(abs(got - V) < .0600001).mean():.4f}, largest difference {abs(got - V).max():.3f}")
    for label, z in (("exact numbers", b), ("rounded to 8 bits", 1 - np.clip(np.round(y * 128 + 128), 0, 255) / 255), ("cut to 8 bits", 1 - np.clip(np.floor(y * 128 + 128), 0, 255) / 255), ("rounded to 16 bits, then cut to 8", 1 - np.clip(np.round(y * 32768) // 256 + 128, 0, 255) / 255)):
        bits = z >= .4; n = min(len(bits) - first, len(theirs)); same = bits[first:first + n] == theirs[:n]
        res = {k: places(bits, m) for k, m in MARKS.items()}
        back = {k: len(set(res[k]) & set(log[k])) for k in MARKS}; near = sum(any(abs(a - c) <= 1 for c in res[k]) for k in MARKS for a in log[k])
        print(f"  {label}: bits equal to the archive's {same.mean():.6f} ({(~same).sum()} of {n:,} differ); marks found {({k: len(v) for k, v in res.items()})}; of the logged ones exactly there {back}, together {sum(back.values())} of {len(P) and sum(map(len, log.values()))}; ones {bits.mean():.4f}")
        if r == "soxr" and label == "exact numbers": print("    lost:", [(k, a) for k in MARKS for a in log[k] if a not in res[k]], "| new:", [(k, a) for k in MARKS for a in res[k] if a not in log[k]])
print("\nbits after the end of the sound in LOCK.1.gz:", len(theirs) - (len(y) - first), "values:", np.unique(theirs[len(y) - first:], return_counts=True))
print("\nEVERY EXTRACTED FILE AGAINST THE LONGEST, moved by the difference of the logged places")
worst = 1.; short = []; ends = []
for k, l in log.items():
    for i, p in enumerate(l, 1):
        f = np.unpackbits(np.fromfile(f"{folder}/LOCK.{i}.{EXT[k]}", "u1")); q = theirs[p - first:]; n = min(len(f), len(q)); s = (f[:n] == q[:n]).mean(); ends.append(p + len(f))
        if s < 1: short.append((f"LOCK.{i}.{EXT[k]}", round(float(s), 5), n))
        worst = min(worst, s)
print("files:", len(ends), "| lowest share of equal bits:", worst, "| not wholly equal:", short, "| ends:", min(ends), "to", max(ends))
