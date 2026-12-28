"""rates.py LIST OUT.jsonl [name part ...] : steady value rates over the whole length of every sound (CHECKS.txt). Graphics card, under 2 GB.
One line of JSON for each side: for each curve the strongest frequencies [Hz, mean score, stretches with a line, -log10 chance, geometric mean], and the number of stretches."""
import sys, subprocess, pathlib, time, json, numpy as np, torch
from scipy.special import gammaincc
P = pathlib.Path(__file__).resolve().parents[2]; dev = "cuda"; LO, HI, CAP, HIT = 80., 12600., 30., 9.
def probe(f):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip().split(","); return q[0], int(q[1])
def stretches(f, ch, sr, n):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], stdout=subprocess.PIPE); m = n*4*ch
    while True:
        b = p.stdout.read(m)
        if len(b) < m: break
        yield np.frombuffer(b, "<f4").reshape(-1, ch).T
    p.wait()
def med(S, w=301):
    k = S.shape[-1]; m = k//w; b = S[..., :m*w].reshape(*S.shape[:-1], m, w).median(-1).values; b = b.repeat_interleave(w, -1); return torch.cat([b, b[..., -1:].expand(*S.shape[:-1], k-m*w)], -1)
def cutline(d):
    q = d*d; k = max(1, q.shape[-1]//997); return torch.minimum(q, torch.quantile(q[..., ::k][..., :100000], .99, dim=-1, keepdim=True))
def curves(X, sr):
    """X: stretches x samples. Returns three curves at twice the sample rate."""
    n = X.shape[-1]; F = torch.fft.rfft(X-X.mean(-1, keepdim=True)); up = lambda G: torch.fft.irfft(torch.cat([G, torch.zeros(*G.shape[:-1], n+1-G.shape[-1], dtype=G.dtype, device=dev)], -1), 2*n)
    a = cutline(torch.diff(up(F))); p = F.abs(); m = med(p)+1e-9*p.amax(-1, keepdim=True)+1e-12; G = F*torch.clamp(4*m/(p+1e-30), max=1.); b = cutline(torch.diff(up(G))); w = up(G/(m+.003*m.amax(-1, keepdim=True))); w = w/(w.std(-1, keepdim=True)+1e-20)
    return {"d2": a, "t2": b, "w4": w.clamp(-4, 4)**4}
def score(q, sr):
    n = q.shape[-1]; h = torch.hann_window(n, device=dev); S = torch.fft.rfft((q-q.mean(-1, keepdim=True))*h).abs()**2; f = 2*sr/n; k0, k1 = int(LO/f), int(HI/f); S = S[..., k0:k1+1]; return S/(med(S, 201)/np.log(2)+1e-30), k0, f
def sides(a):
    if len(a) == 1: return {"one": a[0]}
    d = a[0]-a[1]; big = max(a[0].std(), a[1].std()); return {"one": a[0]} if d.std() < big*.00316 else {"L": a[0], "R": a[1], "L-R": d/2}
def run(f, ch, d, sr):
    L = 30. if d >= 90 else max(d/3.02, .8); n = int(L*sr)//2*2; acc = {}; buf = {}; kinds = None
    def flush(s):
        X = torch.tensor(np.stack(buf[s]), device=dev); buf[s] = []
        for c, q in curves(X, sr).items():
            R, k0, fr = score(q, sr); R3 = torch.nn.functional.max_pool1d(R[:, None], 3, 1, 1)[:, 0]; A = acc.setdefault((s, c), [0, 0, 0, k0, fr, 0]); A[5] = A[5]+torch.log(R+1e-3).double().sum(0); A[0] = A[0]+R.clamp(max=CAP).double().sum(0); A[1] = A[1]+(R3 > HIT).float().sum(0); A[2] += len(R)
    for a in stretches(f, ch, sr, n):
        if np.abs(a).max() < 3e-4: continue
        for s, x in sides(a).items():
            if x.std() < 1e-5: continue
            buf.setdefault(s, []).append(x)
            if len(buf[s]) == 4: flush(s)
    for s in buf:
        if buf[s]: flush(s)
    out = {}
    for (s, c), (S, C, K, k0, fr, G) in acc.items():
        m = (S/K).cpu().numpy(); C = C.cpu().numpy(); G = np.exp((G/K).cpu().numpy()); o = np.argsort(-(m+.01*np.log(G)))[:400]; top = []; used = []
        for i in o:
            if any(abs(i-u) < 4 for u in used): continue
            used.append(i); pv = gammaincc(K, K*m[i]); top.append([round((i+k0)*fr, 3), round(float(m[i]), 2), int(C[i]), round(float(-np.log10(max(pv, 1e-300))), 1), round(float(G[i]), 1)])
            if len(top) == 40: break
        out.setdefault(s, {"K": K, "bin": round(fr, 4)})[c] = top
    return out
if __name__ == "__main__":
    torch.cuda.set_per_process_memory_fraction(.115); out = pathlib.Path(sys.argv[2]); done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set(); o = open(out, "a")
    for l in open(P/sys.argv[1]):
        i, d, ch, _, f = l.rstrip("\n").split("\t"); nm = f.split("/")[-1]
        if i in done or (sys.argv[3:] and not any(s in f for s in sys.argv[3:])): continue
        t = time.time(); c, sr = probe(P/f); r = run(P/f, min(int(ch), 2), float(d), sr); o.write(json.dumps({"id": i, "name": nm[:60], "codec": c, "sr": sr, "dur": float(d), "sides": r}, ensure_ascii=False)+"\n"); o.flush(); torch.cuda.empty_cache()
        print(i, nm[:40], "%.0f s" % (time.time()-t), flush=True)
