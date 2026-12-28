"""Which SLIM 1 is SLIM 1? python -B slim.py RAR ; marks: CHECKS.txt, test 6."""
import sys; sys.argv = [sys.argv[0], sys.argv[1], ""]; from brother_data import px; from whistle import sound; from lib import *; import hashlib
RAR = sys.argv[1]; A = {}
for i in range(4):
    for k, f in (("WebM", glob.glob(f"{P}/archive-org/unfavorablesemicircle_201912/youtube2/♐SLIM {i}-*.webm")[0]), ("MP4", f"{RAR}/♐SLIM {i}.mp4")):
        x = px(f); r, s = sound(f); n = int(r * .1); m = len(s) // n; A[f"{k} {i}"] = (x, np.log10((s[:m * n].reshape(m, n, 2) ** 2).mean(1) + 1e-9)); print(k, i, os.path.basename(f), len(x), "frames, %.2f s of sound, sum of the file" % (len(s) / r), hashlib.sha256(open(f, "rb").read()).hexdigest()[:16], flush=True)
def pic(a, b, best=-1):
    n = min(len(a), len(b)); g = np.linspace(100, n - 700, 12).astype(int)      # 12 pieces of 300 frames, each at its best slide of -40 to 40 frames
    return float(np.median([max(co(a[k:k + 300], b[k + d:k + d + 300]) for d in range(-90, 91)) for k in g]))
N = list(A); print("colours (upper number) and sound (left, right):")
for i, a in enumerate(N):
    for b in N[i + 1:]: m = min(len(A[a][1]), len(A[b][1])); print(f"   {a} - {b}: {pic(A[a][0], A[b][0]):.3f} | {co(A[a][1][:m, 0], A[b][1][:m, 0]):.3f} {co(A[a][1][:m, 1], A[b][1][:m, 1]):.3f}")
