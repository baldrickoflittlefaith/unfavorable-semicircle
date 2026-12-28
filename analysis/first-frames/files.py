"""The files measured: (title, channel, copy, path). Second copies are YouTube's MP4 files from the archive of 2023, unpacked elsewhere; their folder is the argument SCRATCH of each program."""
import glob, os, re, sys
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; T = "FEND FOND LOCUS DUAL CLEAN BREADTH MOTH BROTHER BROAD SLIM".split(); O = "RAPID FOLD STEM JALVINSACH HARVEST GOLDEN DIAGONAL".split()
def key(p): return re.sub(r"[♐⊕]|^ +", "", os.path.basename(p)).strip()
def files(S):
    r = []
    for t in T:
        for p in glob.glob(A + f"*{t} [0-9]*"):
            m = re.match(rf"{t} (\d+)-", key(p)); r.append((f"{t} {m[1]}", "second", p[-4:].strip("."), p))
    for p in glob.glob("brine/BRINE *.webm"): r.append((re.match(r"BRINE \d+", key(p))[0], "second", "webm", p))
    for t in O: r += [(t, "second", "webm", p) for p in glob.glob(f"one-offs/second-channel/*{t}-*.webm")]
    r += [("BRILL 49999 long", "second", "webm", p) for p in glob.glob("one-offs/second-channel/*BRILL 49999-D9*")]
    r += [("LOYAL", "OT", "webm", "one-offs/ot-channel/LOYAL.webm"), ("CULLET", "OT", "mp4", "one-offs/ot-channel/♐♐CULLET.mp4")]
    for d in ("r13/rar", "rar", "rootsource/rar", "mnat-round12/rar"):
        for p in glob.glob(f"{S}/{d}/*.mp4"):
            k = key(p)[:-4]
            if k.split(" ")[0] in T + O and not any(x[0] == k and x[2] == "mp4 2023" for x in r): r.append((k, "second", "mp4 2023", p))
    for p in glob.glob("archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*.mp4"): r.append((key(p)[:-4], "second", "mp4 2023", p))
    for t, p in (("PORT", "repeat-v3/videos/PORT.mp4"), ("RUN", "run-song/RUN.mp4"), ("NODE", "mnat-run/cache/NODE_rar.mp4")): r.append((t, "THIRD", "mp4", f"{S}/{p}"))
    n = lambda x: (x[1] == "THIRD", x[0].split()[0], int(re.findall(r"\d+", x[0] + " 0")[0]), x[2]); return sorted([x for x in r if os.path.exists(x[3])], key=n)
if __name__ == "__main__":
    f = files(sys.argv[1]); print(len(f)); [print(*x[:3]) for x in f]
