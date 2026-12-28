"""controls.py OUT.jsonl positive|negative|random|reach [SEED] : controls of CHECKS.txt, run before the survey. Known texts and own files only; results show reach and are never findings."""
import sys, json, glob, time, random, tempfile, os, subprocess, numpy as np
from core import *
CLEAN = "GREETstabilitory...hold...stabilitory...hold......testing...no_results...stabilitory...hold...stabilitory...hold......testing...stabilitory...hold...stabilitory...hold...stabilitory...hold...stabilitory...hold...stabilitory...hold"
DUAL = "THERE IS ALWAYS MORE "*12
POEM = "By the swing of the square man the tide of the seawater seeps beneath the hidden rock In the murkiness a generation will soon arrive Violet orange often gives rise to the the blue moon of yesteryear A day in a drop is an ocean in a monsoon"
SIG = {"raw": .35, "aac": .35, "vorbis": 1., "opus": 1.}
def played(b, R, way):
    """bytes opened as 8-bit sound at R, with silence round them, at 44,100: soxr (as Audacity), swr (ffmpeg) or held steps. Returns heights and where the first byte begins"""
    n = max(120, int(R*.4)); b = bytes([128])*n+b+bytes([128])*n
    if way == "step": k = np.floor(np.arange(int(len(b)*SR/R))*R/SR).astype(int); return np.frombuffer(b, np.uint8)[np.minimum(k, len(b)-1)]-128., n/R
    y = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "u8", "-ar", str(int(R)), "-ac", "1", "-i", "-", "-af", "aresample=44100"+(":resampler=soxr:precision=28" if way == "soxr" else ""), "-f", "f32le", "-"], input=b, capture_output=True, check=True).stdout; return np.frombuffer(y, "<f4")*128., n/R
def code(x, kind, other=None):
    """compress and decode; x in steps of a byte; other: the second side"""
    if kind == "raw": return x
    a = {"aac": ["-c:a", "aac", "-b:a", "128k", "-f", "mp4"], "opus": ["-c:a", "libopus", "-b:a", "128k", "-f", "webm"], "vorbis": ["-c:a", "libvorbis", "-b:a", "128k", "-f", "webm"]}[kind]; z = np.stack([x, x if other is None else other], 1)/128
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "1", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"]+a+[d+"/x"], input=z.astype("<f4").tobytes(), check=True); y = audio(d+"/x", ch=2)[0]
    y = np.pad(y, (0, max(0, len(x)-len(y))))[:len(x)]
    if kind == "opus": F = np.fft.rfft(y); f = np.arange(len(F))*SR/len(y); y = np.fft.irfft(F*(1+(6.3*3/(2*np.pi))/(1j*np.maximum(f, .4))), len(y))      # this computer's libopus: one stage; YouTube's older one: undo_opus
    d = int(np.argmax(np.fft.irfft(np.fft.rfft(y)*np.conj(np.fft.rfft(x)), len(x)))); return np.roll(y, -d)      # decoders shift the sound by 128 to 882 samples
def batches(rows, o, size=16):
    for i in range(0, len(rows), size):
        t = time.time(); b = [(i_, f_().astype(np.float32)) for i_, f_ in rows[i:i+size]]; kinds = {}
        for j, (info, x) in enumerate(b): kinds.setdefault(SIG[info["codec"]], []).append(j)
        for sig, js in kinds.items():
            r = search(np.stack([b[j][1] for j in js]), sig, [False]*len(js))
            for q, j in enumerate(js): o.write(json.dumps(dict(b[j][0], sig=sig, hits=[{k: v for k, v in d.items() if k != "row"} for d in sorted((d for d in r if d["row"] == q), key=lambda d: -d["L"]) if d["L"] > 8][:60]))+"\n")
        o.flush(); print(i+len(b), len(rows), "%.0f s" % (time.time()-t), flush=True)
def main():
    o = open(sys.argv[1], "a"); SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 7; g = np.random.default_rng(SEED); N = BL*SR
    if sys.argv[2] in ("positive", "reach"):
        rows = []
        def later():
            for n in (15, 30, 60, 100, 200):
                for R in (50, 100, 300, 1000, 3000, 8000, 12000):
                    for way in ("soxr", "step"):
                        for c in ("aac", "vorbis", "opus") if sys.argv[2] == "positive" else ("aac",)*5:
                            for nm, ot in zip(g.choice(["CLEAN", "DUAL", "POEM"], 2, replace=False), ("alike", "loud") if sys.argv[2] == "positive" else ("alike",)):
                                t = dict(CLEAN=CLEAN, DUAL=DUAL, POEM=POEM)[nm]; a = int(g.integers(0, max(1, min(60, len(t)-n)))); a = 5 if nm == "CLEAN" and a < 5 else a; yield n, R, way, c, str(nm), t[a:a+n], ot
        for n, R, way, c, nm, t, ot in later():
            def make(ot=ot, n=n, R=R, way=way, c=c, t=t, seed=len(rows)+1000*SEED):
                h = np.random.default_rng(seed); y, l = played(t.encode("latin1"), R, way); x = h.normal(0, .02, N); s = int(5*SR); y = y[:N-s]; x[s:s+len(y)] += y; F = np.fft.rfft(h.normal(0, 1, N)); F /= np.maximum(np.arange(len(F)), 50)**.5; q = np.fft.irfft(F, N); return code(x, c, q/q.std()*20 if ot == 'loud' else None)
            l = max(120, int(R*.4))/R; rows.append((dict(kind="positive", n=n, R=R, way=way, codec=c, name=nm, other=ot, text=t, t=round(5+l+.5/R, 5)), make))
        order = np.random.default_rng(1).permutation(len(rows)); batches([rows[i] for i in order], o)
    if sys.argv[2] == "negative":
        P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); rows = []; cl = sorted(glob.glob(P+"/archive-org/first-channel-clips/original/*.mp4")); random.Random(SEED).shuffle(cl); buf = []
        for f in cl[:260]:      # spoken letters, end to end
            x = audio(f, ch=None)[0]; buf.append(x)
            if sum(map(len, buf)) >= N: rows.append((dict(kind="speech", codec="aac"), lambda v=np.concatenate(buf)[:N].astype(np.float32): v)); buf = []
        t = np.arange(N)/SR
        for f0 in ((50, 60, 83.3, 120) if SEED == 7 else (47, 55, 71.7, 100, 151, 240)): h = sum(g.normal()*np.sin(2*np.pi*f0*k*t+g.uniform(0, 6))/k for k in range(1, 9)); rows.append((dict(kind="hum", codec="aac"), (lambda v=code(h/h.std()*12-20+g.normal(0, .3, N), "aac").astype(np.float32): v)))
        for s_ in range(16):      # music: chords of decaying strings, made here
            x = np.zeros(N)
            for k in range(60): f0 = 55*2**(g.integers(0, 36)/12); a = int(g.integers(0, N-SR)); tt = np.arange(min(2*SR, N-a))/SR; x[a:a+len(tt)] += sum(np.sin(2*np.pi*f0*h*tt)/h for h in range(1, 7))*np.exp(-tt*g.uniform(1, 6))
            rows.append((dict(kind="music", codec="aac"), (lambda v=code(x/x.std()*float(g.choice([5, 12, 25])), "aac").astype(np.float32): v)))
        fs = [sorted(glob.glob(p, recursive=True), key=os.path.getsize)[slice(-3, None) if SEED == 7 else slice(-9, -6)] for p in ("/usr/share/icons/**/*.png", "/usr/share/fonts/**/*.ttf", "/usr/share/fonts/**/*.otf", "/usr/share/man/man1/*.gz")]; fs = [f for q in fs for f in q]
        for i, f in enumerate(fs):
            b = open(f, "rb").read()
            for R in (100, 300, 1000, 1500, 3000, 6000, 8000, 12000):
                def make(q=b[len(b)//3:][:int(R*14)], R=R, w="soxr" if (i+R//100) % 2 else "step"): y, l = played(q, R, w); x = np.zeros(N); y = y[:N]; x[:len(y)] = y; return code(x, "aac")
                rows.append((dict(kind="file", codec="aac", R=R, ext=f[-3:]), make))
        print({k: sum(r[0]["kind"] == k for r in rows) for k in ("speech", "hum", "music", "file")}); batches(rows, o)
    if sys.argv[2] == "random":      # random heights in the range of small letters, place and rate given: what C does the fit reach by itself?
        for n, w in ((15, 16), (22, 16), (30, 32), (40, 32), (60, 64)):
            for rep in range(12):
                x = np.zeros(N); q = []; R = 2000.; y = np.zeros(int(N*R/SR)+1); 
                for j in range(60): a = 200+j*500; y[a:a+n] = g.uniform(96.5, 122.5, n)-128
                k = np.arange(N)*R/SR; F = np.fft.rfft(y); T = len(y); G = np.zeros(N//2+1, complex); X_ = np.fft.rfft(np.repeat(y, 1)); M = N; m = min(int(.4772*T), M//2); G[:m] = X_[:m]; x = np.fft.irfft(G, N)*N/T; RR = SR*T/N
                C = torch.tensor([[0, (200+j*500+(n-w)/2)/RR, RR, w, md, 1, 128, 1, 0] for j in range(60) for md in (0, 1, 2)], device=dev, dtype=torch.float32); X = torch.fft.rfft(torch.tensor(x[None].astype("f4"), device=dev))
                for d in refine(X, N, C, .35): o.write(json.dumps(dict(kind="random", n0=n, mode=d["mode"], n=d["n"], C=d["C"], L=d["L"], O=d["O"]))+"\n")
            print(n, flush=True); o.flush()
if __name__ == "__main__": main()
