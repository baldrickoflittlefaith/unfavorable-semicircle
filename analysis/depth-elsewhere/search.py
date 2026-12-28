"""W and F over a list of soundtracks.  python -B search.py LIST.tsv OUT_PREFIX [S = only the third channel]
Appends to OUT_PREFIX.tsv, one line per soundtrack and channel: best of the 100 forwards and of the 100 backwards for each test, as score:sound:seconds[:speed:semitones].
Channels: L, R, and S = right minus what the left predicts. W = 2.08 s of wave, P = loudest 0.8 s, L = 574016's 21 s of wave; Ft = shape tied, Fa = shape any pitch; Lt, La = the same for 574016's 21 s. OUT_PREFIX.npz.d/ID.npz: every sound's best."""
import sys, os, time, numpy as np, torch, queue, threading
from lib import *
only = len(sys.argv) > 3 and sys.argv[3] == "S"
def left_out(z):
    """right minus what left predicts; nothing if that takes away under 3 dB (then it is just the right side again) or leaves only coding dust"""
    from clean_brine import rest
    N = 2048; H = 512; w = np.hanning(N+1)[:-1].astype(np.float32); st = lambda x: np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, N), N)[::H] * w, axis=1)
    if np.abs(z[0]-z[1]).max() < 1e-3: return np.zeros_like(z[:1])
    A, B = st(z[0]), st(z[1]); e, g = rest(A, B); e = np.nan_to_num(e)
    if np.median(np.abs(e[:, 64:436])**2, 0).sum() > .5*np.median(np.abs(B[:, 64:436])**2, 0).sum(): return np.zeros_like(z[:1])
    o = np.zeros(len(e)*H + N, np.float32); q = np.fft.irfft(e, N, axis=1).astype(np.float32) * w
    for i, a in enumerate(q): o[i*H:i*H+N] += a
    return (o[N:N+z.shape[1]] / 1.5)[None].astype(np.float32)
def main():
    lst = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; pre = sys.argv[2]; os.makedirs(pre + ".d", exist_ok=True)
    done = {l.split("\t")[0] for l in open(pre + ".tsv")} if os.path.exists(pre + ".tsv") else set()
    S = sounds(); S = S - S.mean(1, keepdims=True); LL = dec(TW, .1, 21, 1)
    pad = R // 2
    def w4(x): return band4k(torch.nn.functional.pad(torch.tensor(x, device=D), (pad, pad)))[..., pad//2:-pad//2]
    A = w4(S); c = torch.cumsum(torch.nn.functional.pad(A.double()**2, (1, 0)), -1); w = 3200; st = (c[:, w:] - c[:, :-w]).argmax(1).tolist()
    B = torch.stack([a[s:s+w] for a, s in zip(A, st)]); lw = w4(LL)
    TWv = unit(torch.cat([A, A.flip(-1)])); TP = unit(torch.cat([B, B.flip(-1)])); TL = unit(torch.cat([lw, lw.flip(-1)]))
    both = np.concatenate([S, S[:, ::-1]]); lb = np.concatenate([LL, LL[:, ::-1]])
    FT = [make_templates(both, s) for s in SPEEDS]; FL = [make_templates(lb, s) for s in SPEEDS]; print("templates ready", torch.cuda.memory_allocated()/1e9, flush=True)
    M = 2048 - 100; n = M * HOP; over = 100 * HOP; mark = {}
    Q = queue.Queue(12)
    def reader():
        for l in lst:
            if l[0] in done: continue
            for pos, z in stream(l[4], int(l[2]), n, over):
                z = z[:2]
                if len(z) == 2: s = left_out(z); z = s if only else np.concatenate([z, s])
                elif only: break
                Q.put((l, pos, z))
            Q.put((l, None, None))
        Q.put(None)
    threading.Thread(target=reader, daemon=True).start()
    st = None; t0 = time.time(); hrs = 0; buf = []; longx = None; held = {}
    def new(): return dict(W=np.zeros((3, 200, 2)), P=np.zeros((3, 200, 2)), Ft=np.zeros((3, 200, 4)), Fa=np.zeros((3, 200, 4)), L=np.zeros((3, 2, 2)), Lt=np.zeros((3, 2, 4)), La=np.zeros((3, 2, 4)))
    def upd(H, key, c, v, *cols):
        b = H[key][c]; u = v > b[:, 0]; b[u] = np.stack([v, *cols], -1)[u]
    @torch.no_grad()
    def run(items):
        x = torch.tensor(np.concatenate([z for _, _, z in items]), device=D); own = [(l[0], c, pos) for l, pos, z in items for c in range(len(z))]
        y = band4k(x)
        for key, T in (("W", TWv), ("P", TP)):
            for a in range(0, len(own), 4):
                v, i = wave_scores(T, y[a:a+4]); v, i = v.cpu().numpy(), i.cpu().numpy()
                for j in range(v.shape[1]): o = own[a+j]; upd(held[o[0]], key, o[1], v[:, j], i[:, j]/4000 + o[2]/R)
        G = feat(x)[..., :M]
        for sem, (T, off) in zip(SPEEDS, FT):
            v, i = shape_scores(T, off, G, 2048); ti = tied(sem); vt, rt = v[ti].max(0); va, ra = v.max(0); rt = torch.tensor(ti, device=D)[rt]
            it = i.gather(0, rt[None])[0]; ia = i.gather(0, ra[None])[0]; vt, rt, it, va, ra, ia = (q.cpu().numpy() for q in (vt, rt, it, va, ra, ia))
            for j, o in enumerate(own):
                H = held[o[0]]; z = np.full(200, 2**(sem/12)); upd(H, "Ft", o[1], vt[:, j], it[:, j]/20 + o[2]/R, z, rt[:, j]-12.); upd(H, "Fa", o[1], va[:, j], ia[:, j]/20 + o[2]/R, z, ra[:, j]-12.)
    @torch.no_grad()
    def runlong(id, xs, pos):
        """574016 in one piece: 21 s, up to 42 s when slowed"""
        x = torch.tensor(xs, device=D); y = band4k(x); v, i = wave_scores(TL, y); v, i = v.cpu().numpy(), i.cpu().numpy(); H = held[id]
        for c in range(len(xs)): upd(H, "L", c, v[:, c], i[:, c]/4000 + pos/R)
        G = feat(x)[..., :xs.shape[1]//HOP]
        for sem, (T, off) in zip(SPEEDS, FL):
            if T.shape[-1] > G.shape[-1]: continue
            v, i = shape_scores(T, off, G, 8192); ti = tied(sem); vt, rt = v[ti].max(0); va, ra = v.max(0); rt = torch.tensor(ti, device=D)[rt]
            it = i.gather(0, rt[None])[0]; ia = i.gather(0, ra[None])[0]; vt, rt, it, va, ra, ia = (q.cpu().numpy() for q in (vt, rt, it, va, ra, ia))
            for c in range(len(xs)): z = np.full(2, 2**(sem/12)); upd(H, "Lt", c, vt[:, c], it[:, c]/20 + pos/R, z, rt[:, c]-12.); upd(H, "La", c, va[:, c], ia[:, c]/20 + pos/R, z, ra[:, c]-12.)
    out = open(pre + ".tsv", "a"); LM = 6400 * HOP; LO = 860 * HOP; roll = {}; finished = []
    def flush():
        nonlocal buf
        if buf: run(buf); buf = []
        while finished:
            l = finished.pop(0); H = held.pop(l[0]); np.savez_compressed(f"{pre}.d/{l[0]}.npz", **H)
            for c in ((0,) if only else (0,) if l[2] == "1" else (0, 1, 2)):
                f = []
                for key in ("W", "P", "Ft", "Fa", "L", "Lt", "La"):
                    b = H[key][c]; k = len(b)//2
                    for part in (b[:k], b[k:]): i = part[:, 0].argmax(); f.append(f"{part[i,0]:.3f}:{i+1}:{part[i,1]:.1f}" + ("" if b.shape[1] == 2 else f":{part[i,2]:.2f}:{part[i,3]:.0f}"))
                out.write("\t".join([l[0], l[1], ("S" if only else "LRS"[c]), *f, l[4]]) + "\n")
            out.flush()
    def longpush(l, pos, z, end):
        r = roll.get(l[0])
        if z is not None:
            if r is None: r = [pos, z]
            else: k = r[0] + r[1].shape[1] - pos; r = [r[0], np.concatenate([r[1], z[:, k:]], 1)]
        while r is not None and (r[1].shape[1] >= LM or end):
            q = r[1][:, :LM]; q = q if q.shape[1] == LM else np.pad(q, ((0, 0), (0, LM - q.shape[1]))); runlong(l[0], q, r[0])
            if r[1].shape[1] <= LM: r = None if end else [r[0] + LM - LO, r[1][:, LM-LO:]]; 
            else: r = [r[0] + LM - LO, r[1][:, LM-LO:]]
            if end and (r is None): break
        roll[l[0]] = r
    k = 0
    while True:
        it = Q.get()
        if it is None: break
        l, pos, z = it; held.setdefault(l[0], new())
        if pos is None:
            longpush(l, 0, None, True); roll.pop(l[0], None); finished.append(l); hrs += float(l[1])/3600; k += 1
            if k % 20 == 0: print(k, l[4][-40:], f"{hrs:.1f} h in {time.time()-t0:.0f} s, card {torch.cuda.max_memory_reserved()/1e9:.1f} GB", flush=True)
            if not buf: flush()
            continue
        z = z if len(z) == 1 or np.abs(z[0]-z[1]).max() > 1e-3 else z                 # both sides always searched
        buf.append((l, pos, z)); longpush(l, pos, z, False)
        if sum(len(b[2]) for b in buf) >= 24: flush()
    flush(); print("done", k, f"{hrs:.1f} h, {time.time()-t0:.0f} s", flush=True)
main()
