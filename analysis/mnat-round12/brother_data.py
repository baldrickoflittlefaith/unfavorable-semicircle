"""BROTHER 512 x 512 from two separate compressions. python -B brother_data.py RAR WORK ; RAR/brother holds the 32 MP4 of the archive of 2023. Colour of a frame = its middle 26 x 26 pixels."""
import sys, re; from lib import *
sys.path[:0] = [P + "/analysis/pictures-study", P + "/analysis/brother-texture"]
from unrate import fit as ufit, source_index
RAR, W = sys.argv[1:3]
def px(f):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=26:26:12:12,scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(q, np.uint8).reshape(-1, 3).astype(float)
def files(k):
    if k == "MP4": return [f"{RAR}/brother/♐BROTHER {i}.mp4" for i in range(32)]
    return [sorted(glob.glob(f"{P}/archive-org/unfavorablesemicircle_201912/youtube2/♐BROTHER {i}-*.webm"))[-1] for i in range(32)]
def follow(x, y):
    "for every frame of x (WebM) the frame of y (MP4, some frames left out) that shows it: offsets that only grow, cheapest path; -1 = left out"
    n, m = len(x), len(y); K = n - m; c = np.full((n, K + 1), 1e9)
    for o in range(K + 1): i = np.arange(o, min(n, m + o)); c[i, o] = np.abs(x[i] - y[i - o]).sum(1)
    D = c.copy(); back = np.zeros((n, K + 1), bool)
    for i in range(1, n):
        stay = D[i - 1]; skip = np.r_[1e9, D[i - 1][:-1]] + 0.; back[i, 1:] = skip[1:] < stay[1:]; D[i] = np.where(back[i], skip, stay) + c[i]      # the frame before the growth is matched to a neighbour: harmless
    o = K; out = np.zeros(n, int)
    for i in range(n - 1, -1, -1): out[i] = i - o; o -= back[i, o]
    return np.clip(out, 0, m - 1)


if __name__ == "__main__":
    V, U = [], []
    for i, (f, g) in enumerate(zip(files("WebM"), files("MP4"))):
        x, y = px(f), px(g); w, ph, _ = ufit(x, 23); s = source_index(len(x), 23, ph); s -= s[0]; last = np.r_[np.where(np.diff(s) > 0)[0], len(s) - 1]; j = follow(x, y) if len(y) < len(x) else np.arange(len(x))
        a, b = x[last], y[j][last]; V.append(a[1:] if i > 15 else a); U.append(b[1:] if i > 15 else b); print(i, "frames", len(x), len(y), "colours", len(V[-1]), "changes at a repeat %.4f" % w, "| WebM and MP4: likeness %.4f, colours over 40 apart %.4f" % (co(a, b), (abs(a - b).max(1) > 40).mean()), flush=True)
    for k, q in (("WebM", V), ("MP4", U)): q = np.concatenate(q); print(k, len(q)); np.save(f"{W}/brother_{k}.npy", q)
