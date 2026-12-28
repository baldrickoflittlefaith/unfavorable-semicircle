"""python -B select_videos.py > selection.tsv : mark 0 of CHECKS.txt. The 2023 archive's files that are not unpacked are skipped; the copy in use is judged in any case."""
from lib import *
for name, C in groups().items():
    w, h = size(C[0]["file"]); end = min(float(r["v_seconds"]) for r in C); best = 0; out = []
    for r in C:
        if not os.path.exists(real(r["file"])): continue
        k = []
        for i in range(40):
            b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", f"{end * (i + .5) / 40:.3f}", "-i", "file:" + real(r["file"]), "-map", "0:v:0", "-frames:v", "1", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=None).stdout
            if b: q = np.percentile(np.frombuffer(b, np.uint8), (10, 90)); k.append(q[1] - q[0] > 10)
        out.append(f"{np.mean(k):.3f}" if k else "none"); best = max(best, np.mean(k) if k else 0)
        if r is C[0] and best == 0 and len(C) > 1 and not os.path.exists(real(C[1]["file"])): break
    print(name, f"{w}x{h}", len(C), " ".join(out), "detail" if best >= .1 else "", sep="\t", flush=True)
