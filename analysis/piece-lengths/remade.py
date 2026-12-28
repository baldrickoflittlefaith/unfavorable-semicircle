"""remade.py WORK NAME SECONDS RULE OUT : the restored sound stretched again by a known rule, saved as AAC twice, as raw_/path_ files for joins.py, course.py, choice.py. The path is the true one."""
import sys, subprocess, numpy as np, laid
W, name, sec, rule, O = sys.argv[1:6]; r = np.load(f"{W}/{name}.npy").astype(float); D = np.load(f"{W}/path_{name}.npz")["D"]; r = r[:, :int(float(sec)*44100)]; hf = float(sys.argv[6]) if len(sys.argv) > 6 else 0
if hf:                                       # what a coder takes away: noise above 11,000 Hz, hf times as loud as the sound, present only while the places are chosen
    n = np.random.default_rng(1).normal(size=r.shape); F = np.fft.rfft(n); F[:, :int(F.shape[1]*11000/22050)] = 0; n = np.fft.irfft(F, r.shape[1]); r = r+n/n.std()*r.std()*hf
y, pos = laid.stretch(r, 5160/float(D), rule); 
if hf: F = np.fft.rfft(y); F[:, int(F.shape[1]*11000/22050):] = 0; y = np.fft.irfft(F, y.shape[1])
y = y/np.abs(y).max()*.9
for i in (1, 2):
    c = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", str(len(y)), "-i", "-", "-c:a", "aac", "-b:a", "128k" if len(y) == 2 else "96k", f"{O}/c.m4a"], input=y.T.astype("<f4").tobytes()); y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{O}/c.m4a", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, len(y)).T
t = f"re-{name}-{rule.replace(' ', '')}"+(f"-hf{hf:g}" if hf else ""); np.savez(f"{O}/raw_{t}.npz", x=y[0].astype("f4"), p=0); np.savez(f"{O}/path_{t}.npz", pos=pos+352, q=np.round(pos-np.arange(len(pos))*float(D)).astype(int), fit=0, p=0, D=D); print(t, len(pos), "pieces")
