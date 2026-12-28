"""slowed.py FOLDER SCRATCH : were BELT's loops whole samples long before the sound was slowed to 92 %? See CHECKS.txt, step 3. tempo.py's functions are used."""
import sys, os, subprocess, glob, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tempo.py")).read().split("\nfor n in (5")[0]; exec(src)
OTHER = {"RATE": sys.argv[3:4], "BROTHER 16": sys.argv[4:5], "BROTHER 32": sys.argv[5:6]}
def other(name, path):
    f = os.path.join(sys.argv[2], name.replace(" ", "") + ".npy")
    if not os.path.exists(f):
        b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-t", "370", "-f", "f32le", "-c:a", "pcm_f32le", "-ar", str(SR), "-"], capture_output=True).stdout; np.save(f, np.frombuffer(b, "f4").reshape(-1, 2))
    return np.load(f, mmap_mode="r")
F = np.arange(.30, 1.30, 1e-7)
def test(name, x):
    g = distances(sosfiltfilt(butter(4, 300, "high", fs=SR, output="sos"), np.asarray(x[:, 0], "f8"))); D = np.array([np.median([k[0] for k in q if k[1] >= .95]) for q in g if max(k[1] for k in q) >= .95])
    if len(D) < 4: print(name, "only", len(D), "distances"); return
    D = D[np.linspace(0, len(D) - 1, min(len(D), 60)).astype(int)]; R = lambda f: abs(np.exp(2j * np.pi * np.outer(f, D)).mean(1))
    a = R(np.array([.92, .46, 1., .91, .93])); top = np.concatenate([R(F[k:k + 50000]) for k in range(0, len(F), 50000)]); i = np.argsort(-top); k = []
    for j in i:
        if all(abs(F[j] - F[m]) > 1e-5 for m in k): k.append(j)
        if len(k) == 4: break
    y = D * .92; print(name, "distances", len(D), "| R at 0.92 %.2f, 0.46 %.2f, 1 %.2f, 0.91 %.2f, 0.93 %.2f" % tuple(a), "| best f", [(round(float(F[j]), 7), round(float(top[j]), 3)) for j in k], "| middle miss at 0.92: %.3f of a sample" % np.median(abs(y - y.round())), flush=True)
for n in (2, 6, 9, 12, 0, 1, 5, 14, 15, 16, 19, 20): test("BELT %d" % n, load(n))
for n, p in OTHER.items():
    if p: test(n, other(n, p[0]))
