"""python -B small.py TWOFOLDER > small.txt: (1) the two first-channel clips that differ between the 2019 and the 2023 archive; (2) the 99 videos BRILL 50000 to 50099 as WebM and MP4. TWOFOLDER holds y/ (from youtube1.7z) and r/ (from the RAR)."""
import subprocess, sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from lib import *
T = Path(sys.argv[1]); P = Path(__file__).resolve().parents[2]; db = lambda v: 10 * np.log10(v + 1e-20)
for n in ("198571", "606318"):
    y, r = next((T / "y").rglob(f"*{n}-*")), next((T / "r").rglob(f"*{n}-*")); a, b = y.read_bytes(), r.read_bytes(); d = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
    print(n, len(a), len(b), "bytes differ:", len(d), "first", d[:1], "last", d[-1:], "2019 there:", a[d[0]:d[0] + 24].hex(), "2023 there:", b[d[0]:d[0] + 24].hex())
    for w, f in (("2019", y), ("2023", r)):
        e = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-f", "null", "-"], capture_output=True, text=True).stderr.replace(str(f), "FILE"); m = [subprocess.run(["ffmpeg", "-nostdin", "-v", "quiet", "-i", str(f), "-map", s, "-f", "md5", "-"], capture_output=True, text=True).stdout.strip() for s in ("0:v:0", "0:a:0")]
        print("  ", w, "decoder errors:", len(e.splitlines()), re.sub(r"0x[0-9a-f]+", "", " / ".join(e.splitlines()[:2])), "| picture", m[0][:12], "sound", m[1][:12])
W = {re.search(r"500\d\d", f.name)[0]: f for f in (P / "archive-org/unfavorablesemicircle_201912/youtube2").glob("*BRILL 500*.webm")}; M = {re.search(r"500\d\d", f.name)[0]: f for f in (T / "r").rglob("*BRILL 500*.mp4")}; L, E, S2 = [], [], []; keep = {}
for k in sorted(set(W) & set(M)):
    a, b = sound(str(W[k]), 0, 30, 2), sound(str(M[k]), 0, 30, 2); x = a.mean(1); n = len(x)
    if len(x) < R // 2 or (x ** 2).mean() < 1e-9: print("silent or short", k, len(x)); continue
    y, d, l = line_up(x, np.pad(b.mean(1), (0, R // 2)), R // 4); L.append((l, k)); E.append(edge(spectrum(b.mean(1))) - edge(spectrum(x))); S2.append((len(b) - len(a)) / R)
print("BRILL 500xx pairs", len(L), "of", len(W), "WebM and", len(M), "MP4 | likeness lowest", sorted(L)[:3], "median", round(float(np.median([q[0] for q in L])), 4), "| edge MP4 - WebM: median", np.median(E), "MP4 higher by 500 Hz in", sum(e >= 500 for e in E), "WebM higher in", sum(e <= -500 for e in E), "| length difference", round(min(S2), 3), "to", round(max(S2), 3))
