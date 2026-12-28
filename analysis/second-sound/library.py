"""library.py WORK real|controls : pieces of the seven soundtracks (or planted, overloaded pieces of known ones) laid on every soundtrack of items.tsv, tempo and pitch free (step 2 of CHECKS.txt).
WORK keeps one picture for each soundtrack (about 700 MB). Graphics card, under 2.4 GB."""
import sys, os, subprocess, numpy as np, torch; from feat import *
torch.cuda.set_per_process_memory_fraction(.145); dev = "cuda"; W = sys.argv[1]; mode = sys.argv[2]; os.makedirs(W+"/lib", exist_ok=True); L = 60; B = 4096; Q = np.exp(np.linspace(-np.log(4), np.log(4), 47))
IT = [l.rstrip("\n").split("\t") for l in open(P+"/analysis/sound-files/items.tsv")]; IT = [r for r in IT if float(r[3]) >= 13]
def lib(r):
    p = W+"/lib/%s.npy" % r[0]
    if os.path.exists(p): return np.load(p)
    f = r[6] if r[6].startswith("/") else P+"/"+r[6]; raw = (r[1], r[2]) if f.endswith(".s16") else None; o = []; d = float(r[3]); S = 1200
    for a in range(0, int(d)+1, S):                          # 20 minutes at a time, a little more at the end so that no row is lost
        x = load(f, raw=raw, ss=a, t=S+.4) if d > S else load(f, raw=raw)
        if len(x) > 8000: E = picture(x[:, 0])[:S*RS]; o.append(E)
        if d <= S: break
    E = np.concatenate(o) if o else np.zeros((0, NB), "f4"); np.save(p, E.astype("f2") if E.size and E.max() < 6e4 else E); return np.load(p)
def pieces(x):
    """events of 12 s pieces at every tempo: (piece start s, tempo index, L x NB)"""
    o = []
    for iq, q in enumerate(Q):
        E = ev(picture(x, q).astype("f4")); n = len(E)
        for s in np.arange(0, n-L+1, max(1, int(round(6*RS/q)))): o.append((s/RS*q, iq, E[s:s+L]))
    return o
def search(PC, targets):
    """PC: list of pieces; best forwards / backwards for every piece: score, target, place s, shift"""
    A = torch.tensor(np.stack([p[2] for p in PC])); A = torch.cat([A, A.flip(1)]); A = A/A.square().sum((1, 2), keepdim=True).clamp(min=1.).sqrt(); n = len(A); top = np.zeros((n, 5, 4)); top[:, :, 0] = -1; blk = []; nm = []
    def flush():
        X = torch.tensor(np.stack(blk), device=dev); F = torch.fft.rfft2(X, (B, 128)); e = torch.nn.functional.pad(X.square().sum(2).cumsum(1), (1, 0)); e = (e[:, L:]-e[:, :-L]).clamp(min=60.).sqrt()
        for a in range(0, n, 8):
            G = torch.fft.rfft2(A[a:a+8].to(dev), (B, 128)).conj(); r = torch.fft.irfft2(G[:, None]*F[None], (B, 128))[:, :, :B-L+1]; r = torch.cat([r[..., -36:], r[..., :37]], -1)/e[None, :, :, None]; r = r.amax(-1), r.argmax(-1); v, j = r[0].max(-1); sh = torch.gather(r[1], 2, j[..., None])[..., 0]-36; v, j, sh = v.cpu().numpy(), j.cpu().numpy(), sh.cpu().numpy()
            for i in range(len(v)):
                for b in np.argsort(-v[i])[:5]:
                    if v[i, b] > top[a+i, -1, 0]:
                        t, st = nm[b]; same = np.flatnonzero(top[a+i, :, 1] == t)
                        if len(same) and top[a+i, same[0], 0] > 0:
                            if v[i, b] <= top[a+i, same[0], 0]: continue
                            top[a+i, same[0]] = (v[i, b], t, (st+j[i, b])/RS, sh[i, b])
                        else: top[a+i, -1] = (v[i, b], t, (st+j[i, b])/RS, sh[i, b])
                        top[a+i] = top[a+i][np.argsort(-top[a+i, :, 0])]
        blk.clear(); nm.clear()
    for t, r in enumerate(targets):
        E = ev(lib(r).astype("f4")) if len(lib(r)) > L else None
        if E is None or np.abs(E).max() < 1e-3: continue
        for s in range(0, len(E)-L//2, B-L):
            q = np.zeros((B, NB), "f4"); u = E[s:s+B]; q[:len(u)] = u; blk.append(q); nm.append((t, s))
            if len(blk) == 24: flush()
    if blk: flush()
    return top[:n//2], top[n//2:]
if __name__ == "__main__":
    name = lambda r: next((k for k, v in SEV.items() if v in r[6]), r[5])[:34]
    if mode == "controls":
        rng = np.random.default_rng(8); pool = [r for r in IT if any(s in r[5] for s in ("LONE", "LOYAL", "DUAL 0", "RETIO", "DELOCK", "BRING", "LANYARD", "RELOCK", "CREM", "LIMIT", "HOLDOUT", "SQEN", "WINGSET", "N_ BRILL"))]; done = {}; J = []
        for r in pool: done.setdefault(r[5][:7], r)
        J = list(done.values())[:12]; ok = 0
        for c, r in enumerate(J):
            d = float(r[3]); a = float(rng.uniform(0, max(1, min(d, 3000)-50))); tm, pt = np.exp(rng.uniform(-np.log(2), np.log(2), 2)); x = load(P+"/"+r[6], 48000, ss=a, t=40)[:, 0]; x = np.clip(x*30/max(np.abs(x).max(), 1e-3), -1, 1)*.7
            f = W+"/c.f32"; x.astype("<f4").tofile(f); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-i", f, "-af", "asetrate=%d,aresample=48000,atempo=%.5f,volume=20,alimiter=limit=0.9:level=0" % (48000*pt, max(.5, min(100, tm/pt))), "-c:a", "aac", "-b:a", "96k", W+"/c.m4a"], stdin=subprocess.DEVNULL)
            y = load(W+"/c.m4a")[:, 0]; PC = pieces(y); f, b = search(PC, IT); i = int(f[:, 0, 0].argmax()); g = f[i, 0]; hit = IT[int(g[1])][5][:7] == r[5][:7]; ok += hit; q = Q[PC[i][1]]
            # the piece starts PC[i][0] s into the planted sound, which is a + that x tempo in the original
            print("%s from %.0f s, tempo x%.2f, pitch x%.2f (%+.1f): best forwards %.2f in %s at %.1f s (true %.1f), shift %+d, tempo undone x%.2f; backwards %.2f; %s" % (r[5][:20], a, tm, pt, 12*np.log2(pt), g[0], name(IT[int(g[1])]), g[2], a+PC[i][0]*tm, g[3], q, b[:, 0, 0].max(), "FOUND" if hit else "missed"), flush=True)
        print("found", ok, "of", len(J))
    else:
        for k in SEV:
            x = seven(k)[:, 0]; me = [i for i, r in enumerate(IT) if SEV[k] in r[6]][0]; PC = pieces(x); f, b = search(PC, IT[:me]+[["none"]*7]+IT[me+1:] if False else IT); LU = np.sort(np.where(b[:, :, 1] == me, -1, b[:, :, 0]).max(1))[::-1]; R = []
            for i in range(len(PC)):
                for g in f[i]:
                    if g[0] > 0 and int(g[1]) != me: R.append((g[0], name(IT[int(g[1])]), PC[i][0], Q[PC[i][1]], int(g[3]), g[2]))
                    if int(g[1]) == me and abs(g[2]-PC[i][0]) > 3: R.append((g[0], "ITSELF", PC[i][0], Q[PC[i][1]], int(g[3]), g[2]))
            R.sort(reverse=True); print("%s: %d pieces x tempos; best backwards %.2f %.2f %.2f; forwards:" % (k, len(PC), *LU[:3]), "; ".join("%.2f %s from %.0f tempo %.2f shift %+d at %.1f" % r for r in R[:12]), flush=True)
