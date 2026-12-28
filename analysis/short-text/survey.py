"""survey.py OUT.jsonl NOISEDIR k n [IDS] : the search over every k-th of n soundtracks of inputs.tsv (or of the file in INPUTS; project folder as working folder). Columns: id, copy, rate, channels, seconds, name, file."""
import sys, json, time, os
from core import *; from validate import hit
SIG = {"raw": .35, "aac": .35, "vorbis": 1., "opus": 1.}; HOP = 14
def places(p, du, sr, ch):
    """starts of the stretches of 16 s. Sounds over 2.5 hours: first and last 5 minutes, 30 stretches of 16 s, up to 25 pauses"""
    if du <= 9000: return [i*HOP for i in range(max(1, int(np.ceil((du-2)/HOP))))]
    s = set(range(0, 300, HOP)) | {int(du-300+i) for i in range(0, 300, HOP)}
    for a in np.linspace(400, du-450, 30): s.add(int(a))
    lev = []
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:a:0", "-ar", "8000", "-f", "f32le", "-"], stdout=subprocess.PIPE)
    while True:
        b = q.stdout.read(400*ch*4*1000)
        if len(b) < 400*ch*4: break
        x = np.frombuffer(b[:len(b)//(1600*ch)*1600*ch], "<f4").reshape(-1, 400*ch); lev.append(x.std(1))
    q.wait(); lev = np.concatenate(lev); low = lev < .1*np.median(lev); e = np.flatnonzero(np.diff(np.r_[0, low.astype(int), 0])); a, b = e[::2], e[1::2]; k = np.argsort(-(b-a))[:25]
    return sorted(s | {max(0, int((a[j]+b[j])/40-8)) for j in k if b[j]-a[j] >= 6})
def main():
    out, noise, k, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rows = [l.rstrip("\n").split("\t") for l in open(os.environ.get("INPUTS", "analysis/short-text/inputs.tsv"))]; rows.sort(key=lambda r: float(r[4])); done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set(); o = open(out, "a"); N = BL*SR
    only = set(sys.argv[5].split(",")) if len(sys.argv) > 5 else None      # a list of ids, for sounds to be done again
    for i, c, sr, ch, du, name, p in rows[k::n]:
        if only and i not in only: continue
        if i in done: continue
        t0 = time.time(); p = p.replace("NOISE", noise); ch = int(ch); du = float(du); sig = SIG[c]; st = places(p, du, int(sr), ch); q = []; hits = []; cnt = 0; same = True
        def flush():
            if q:
                r = search(np.stack([v[2] for v in q]), sig, [v[0] == "D" for v in q])
                for d in r:
                    if d["L"] > 12: v = q[d.pop("row")]; d["t"] = round(d["t"]+v[1], 4); hits.append(dict(d, side=v[0]))
                q.clear()
        big = None
        for s in st:
            if p.endswith(".s16"): x = audio(p, sr=int(sr), ch=ch)[:, s*SR:s*SR+N] if s else audio(p, sr=int(sr), ch=ch)[:, :N]
            elif du <= 9000:
                if big is None or s+BL > big[0]+420 or s < big[0]: big = (s, audio(p, s, 420, ch=ch))
                a = (s-big[0])*SR; x = big[1][:, a:a+N]
            else: x = audio(p, s, BL, ch=ch)
            if x.shape[1] < SR//4: continue
            if c == "opus": x = undo_opus(x)
            sides = [("L", x[0])]
            if ch == 2 and np.abs(x[0]-x[1]).max() > .5: sides += [("R", x[1]), ("D", x[0]-x[1])]; same = False
            for nm, y in sides:
                if np.abs(y).max() < 2: continue
                q.append((nm, s, np.pad(y[:N], (0, max(0, N-len(y)))).astype(np.float32))); cnt += 1
                if len(q) == 16: flush()
        flush(); hits.sort(key=lambda d: -d["L"]); rest = [d for d in hits[60:] if d["C"] > .45]; keep = hits[:60]+rest[:200]+[d for d in rest[200:] if hit(d)]
        o.write(json.dumps(dict(id=i, name=name, copy=c, seconds=du, stretches=len(st), rows=cnt, one_side=same, n_read=len(hits), hits=keep), ensure_ascii=False)+"\n"); o.flush(); print(i, name[:30], c, "%.0f s, %d stretches, %d rows, %.0f s of work" % (du, len(st), cnt, time.time()-t0), flush=True)
if __name__ == "__main__": main()
