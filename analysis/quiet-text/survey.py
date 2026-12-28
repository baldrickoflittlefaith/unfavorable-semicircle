"""survey.py LIST OUT.jsonl [--swap] [--only NAMEPART ...] : steps A and B over every sound of LIST (id, seconds, channels, _, path from the project's folder).
One line for each side of each block of 32 s: the best gain forwards and backwards among the candidates, and every candidate followed further."""
import sys, json, time, pathlib, numpy as np, core; from core import *
P = pathlib.Path(__file__).resolve().parents[2]; BL = 32; SR = 44100; D64, D24, LIKE = 8., 9., .98; OPUS = set(); BACK = "--back" in sys.argv
def sides(a, swap):
    if len(a) == 1: return {"one": a[0]}
    if not swap and np.abs(a[0]-a[1]).max() < 1e-6: return {"one": a[0]}
    lone = np.std(a[0]-a[1]) < .01*max(np.std(a[0]), np.std(a[1]))      # sides alike to 40 dB: their mean stands for both
    s = {} if swap or lone else {"L": a[0], "R": a[1]}; s["M"] = (a[0]+a[1])/2; s["S"] = (a[0]-a[1])/2; return s
def blocks(f, ch, swap, dur):
    n = BL*SR
    if swap:
        a = audio(P/f, ch, SR).copy(); a[1] = np.roll(a[1], a.shape[1]//2)
        for i in range(0, a.shape[1], n): yield i//n*BL, a[:, i:i+n]
        return
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE); t = 0
    while True:
        b = p.stdout.read(n*4*ch); b = b[:len(b)//(4*ch)*4*ch]
        if not b: break
        x = np.frombuffer(b, "<f4").reshape(-1, ch).T; yield t, (x[:, ::-1] if BACK else x); t += BL
    p.wait()
def batch(items, o):
    for wait in range(200):
        try: r = batch1(items); break
        except (torch.OutOfMemoryError, RuntimeError) as e:       # the card is shared: wait and try again
            if "memory" not in str(e) and "ALLOC" not in str(e): raise
            m = str(e)[:60]
        torch.cuda.empty_cache(); print("no memory, waiting:", m, flush=True); time.sleep(15)
    for x in r: o.write(json.dumps(x)+"\n")
    o.flush()
def batch1(items):
    n = BL*SR; X = torch.zeros(len(items), n, device=dev)
    for i, (_, _, _, x) in enumerate(items): X[i, :len(x)] = torch.tensor(x.copy(), device=dev)
    sc = X.std(1, keepdim=True); X = X/(sc+1e-20); X = undo(X, SR, torch.tensor([i[0] in OPUS for i in items], device=dev)); c = stepA(X, SR); rec = [dict(id=i, side=s, t=t, db=round(float(20*torch.log10(sc[k, 0]+1e-20)), 1), c=[]) for k, (i, s, t, _) in enumerate(items)]
    C = []; I = []
    for N, lim in ((64, D64), (24, D24)):
        z = torch.cat([v for (m, _), v in c.items() if m == N], 1); B, W, _ = z.shape; z1 = z.reshape(B*W, -1); keep = (z1[:, 0] > LIKE).nonzero()[:, 0]
        if len(keep) == 0: continue
        v = z1[keep, 4:]*z1[keep, 1:2]; gf, r, sf = fits(v, N, P2, 4); gb, _, sb = fits(v, N, PB, 4); D = torch.where((sf < 6) & (sb < 9), gf-gb, torch.full_like(gf, -99.)); Db = torch.where((sb < 6) & (sf < 9), gb-gf, torch.full_like(gf, -99.))
        for k in range(B):
            m = (keep//W == k).nonzero()[:, 0]
            if len(m) == 0: continue
            d = D[m]; rec[k]["f%d" % N] = round(float(d.max()), 1); rec[k]["b%d" % N] = round(float(Db[m].max()), 1); rec[k]["n%d" % N] = len(m); top = d.topk(min(3, len(d))); seen = []
            for x, j in zip(top.values.tolist(), top.indices.tolist()):
                q = z1[keep[m[j]]]; R, t0 = float(q[2]), float(q[3])
                if x < lim or any(abs(R/a-1) < .02 and abs(t0-b) < 64/R for a, b in seen): continue
                seen.append((R, t0)); C.append((k, R, t0, float(q[1]), N)); I.append(dict(N=N, d1=round(x, 1), like=round(float(q[0]), 3), sign=int(q[1])))
    for c, i, e in zip(C, I, refine(X, SR, C)): e.update(i); rec[c[0]]["c"].append({a: (round(b, 4) if isinstance(b, float) else b) for a, b in e.items()})
    return rec
def main():
    a = sys.argv[1:]; swap = "--swap" in a; only = [q for q in a[a.index("--only")+1:] if not q.startswith("--")] if "--only" in a else []; tri(); torch.cuda.set_per_process_memory_fraction(.2)
    done = {json.loads(l)["id"] for l in open(a[1])} if pathlib.Path(a[1]).exists() else set(); o = open(a[1], "a"); q = []; t0 = time.time(); secs = 0
    for l in open(a[0], encoding="utf-8"):
        i, d, ch, _, f = l.rstrip("\n").split("\t"); ch = min(int(ch), 2)
        if i in done or (only and not any(s in f for s in only)) or (swap and ch == 1): continue
        if subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout.startswith("opus"): OPUS.add(i)
        for t, x in blocks(f, ch, swap, float(d)):
            for s, y in sides(x, swap).items():
                y = y-y.mean()
                if len(y) < SR or np.abs(y).max() < 1e-9: continue
                q.append((i, s, t, y)); secs += len(y)/SR
                if len(q) == 16:
                    batch(q, o); q = []
        print(i, f.split("/")[-1][:40], "%.0f s, %.0f s of sound" % (time.time()-t0, secs), flush=True)
    if q: batch(q, o)
if __name__ == "__main__": main()
