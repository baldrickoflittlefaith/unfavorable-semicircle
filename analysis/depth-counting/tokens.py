"""Words from recorded talk, one man at a time, for lists of kind D and the controls.   PYTHON -B tokens.py BUCKEYEFOLDER s03 s06 ...      WORK = scratch folder; writes WORK/tok_sNN.npz (8,000 values a second)"""
import sys, os, re, io, zipfile, wave, numpy as np
from scipy.signal import resample_poly
for sp in sys.argv[2:]:
    z = zipfile.ZipFile(f"{sys.argv[1]}/{sp}.zip"); tok = {}
    for nme in sorted(q for q in z.namelist() if q.endswith(".zip")):
        y = zipfile.ZipFile(io.BytesIO(z.read(nme))); wv = wave.open(io.BytesIO(y.read([q for q in y.namelist() if q.endswith(".wav")][0]))); sr = wv.getframerate(); x = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype("f4")/32768; t0 = 0
        assert sr == 16000
        for l in y.read([q for q in y.namelist() if q.endswith(".words")][0]).decode("latin1").split("#\n", 1)[-1].splitlines():
            g = re.match(r"\s*([\d.]+)\s+\d+\s+([^;]+);", l)
            if not g: continue
            t1 = float(g[1]); w = g[2].strip().lower()
            if re.fullmatch(r"[a-z']+", w) and .30 <= t1-t0 <= .90: tok.setdefault(w, []).append(resample_poly(x[int(t0*sr):int(t1*sr)], 1, 2))
            t0 = t1
    names = []; data = []; 
    for w, v in sorted(tok.items()):
        for a in v[:80]: names.append(w); data.append(a)
    np.savez(f"{os.environ['WORK']}/tok_{sp}.npz", names=np.array(names), ends=np.cumsum([len(a) for a in data]), x=np.concatenate(data)); c = [len(v) for v in tok.values()]
    print(sp, "words", len(tok), "with 14 or more", sum(k >= 14 for k in c), "with 6 or more", sum(k >= 6 for k in c), "most", max(c), flush=True)
