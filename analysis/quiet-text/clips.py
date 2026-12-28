"""clips.py OUT.jsonl : steps A and B over the short clips of the first channel and of Twitter. Clips are laid end to end into stretches of 32 s; one line of OUT names the clips of each stretch.
A clip with two different sides goes through as L, R, L+R and L-R, each laid in its own row."""
import sys, json, time, pathlib, subprocess, tempfile, os, re, numpy as np, survey; from core import *; from survey import P, SR, BL, OPUS, sides; tri()
D = [P/"archive-org/first-channel-clips/original", P/"archive-org/first-channel-clips/brill", P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter"]; G = 48      # the folder above also holds recordings of up to 7 hours
def clips():
    seen = set()
    for d in D:
        for f in sorted(p for p in d.rglob("*") if p.suffix in (".mp4", ".webm", ".mkv", ".m4a")):
            m = re.search(r"-([\w-]{11})\.\w+$", f.name); k = m.group(1) if m and "extracted" not in str(f) else str(f)
            if k not in seen and f.stat().st_size > 0: seen.add(k); yield f
def decode(fs, tmp):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    for f in fs: c += ["-threads", "1", "-t", str(BL), "-i", str(f)]
    for i in range(len(fs)): c += ["-map", "%d:a:0?" % i, "-ac", "2", "-ar", str(SR), "-f", "f32le", "%s/%d" % (tmp, i)]
    r = subprocess.run(c, capture_output=True); out = []
    for i, f in enumerate(fs):
        q = "%s/%d" % (tmp, i); out.append(np.fromfile(q, "<f4").reshape(-1, 2).T if os.path.exists(q) and os.path.getsize(q) else None)
        if os.path.exists(q): os.remove(q)
    if all(x is None for x in out) and len(fs) > 1: return [decode([f], tmp)[0] for f in fs]      # one bad file stops them all: one by one
    return out
def main():
    torch.cuda.set_per_process_memory_fraction(.2); done = set(); p = pathlib.Path(sys.argv[1])
    if p.exists(): done = {n for l in open(p) for n in json.loads(l).get("clips", [])}
    o = open(p, "a"); fs = [f for f in clips() if f.name not in done]
    if "--twitter" in sys.argv: import random; fs = [f for f in fs if "/Twitter/" in str(f)]; random.seed(14); fs = random.sample(fs, int(sys.argv[sys.argv.index("--twitter")+1]))
    print(len(fs), "clips to do", flush=True); rows = {}; q = []; num = [len(done), 0, 0]; t0 = time.time()
    def out(k):
        x, names, at = rows.pop(k); q.append(("c%d" % num[0], k, 0, np.concatenate(x))); o.write(json.dumps(dict(row="c%d" % num[0], side0=k, clips=names, at=at), ensure_ascii=False)+"\n"); num[0] += 1
        if len(q) == 16: survey.batch(q, o); q.clear()
    with tempfile.TemporaryDirectory(dir=os.environ.get("QT_TMP")) as tmp:
        for a in range(0, len(fs), G):
            for f, x in zip(fs[a:a+G], decode(fs[a:a+G], tmp)):
                if x is None or x.shape[1] < SR//4: num[1] += 1; continue
                for s, y in sides(x, False).items():
                    y = y-y.mean()
                    if np.abs(y).max() < 1e-9: num[2] += 1; continue
                    y = y[:BL*SR]; e = min(220, len(y)//4); y = y.copy(); y[:e] *= np.arange(e)/e; y[-e:] *= np.arange(e)[::-1]/e; y = y/(y.std()+1e-20)*.1      # equal loudness, so that a loud neighbour doesn't cover a quiet clip
                    r = rows.setdefault(s, ([], [], []))
                    if sum(map(len, r[0]))+len(y) > BL*SR: out(s); r = rows.setdefault(s, ([], [], []))
                    r[2].append(round(sum(map(len, r[0]))/SR, 3)); r[0].append(y); r[1].append(f.name)
            if a//G % 20 == 0: print(a, "clips, %.0f s; no sound track or under 0.25 s: %d; silent sides: %d" % (time.time()-t0, num[1], num[2]), flush=True)
        for k in list(rows): out(k)
        if q: survey.batch(q, o)
    print("done", num, flush=True)
if __name__ == "__main__": main()
