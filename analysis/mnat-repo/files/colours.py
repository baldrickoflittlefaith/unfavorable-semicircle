"""colours.py 574016 JALVINSACH.webm : is 574016 the opening of JALVINSACH with one frame in seven left out, as mnat states (first 900 frames; frame 15 and every seventh after it missing)?
Set before the run. The middle colour of each frame of both videos. PASS: the stated rule gives an average difference under 3 levels of 255, and the same rule moved by one frame, or with every sixth or eighth
left out, gives more than 10. The pattern is also found blind: from frame to frame the next best partner in JALVINSACH may be 1 to 3 frames on.
Rival: both show the same kind of random colours; then no rule stands out."""
from common import *
def frames(p, n):
    if p.endswith(".rgb"): return np.fromfile(p, np.uint8).reshape(-1, 3)[:n].astype(float)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-an", "-frames:v", str(n), "-vf", "scale=50:50:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.median(np.frombuffer(raw, np.uint8).reshape(-1, 2500, 3), 1)
a, b = frames(sys.argv[1], 5000), frames(sys.argv[2], 2500); print("frames:", len(a), "and the first", len(b))
def rule(first, step, n=900, shift=0):
    k = np.array([i for i in range(n + 60) if not (i >= first and (i - first) % step == 0)])[:len(a)] + shift; return np.abs(a[:len(k)] - b[np.clip(k, 0, len(b) - 1)]).mean(), k[-1] + 1
print(f"as stated: difference {rule(15, 7)[0]:.2f} levels, last frame used {rule(15, 7)[1]}")
print(f"nothing left out {np.abs(a - b[:len(a)]).mean():.2f}; moved by one {rule(15, 7, shift=1)[0]:.2f}; every 6th {rule(15, 6)[0]:.2f}; every 8th {rule(15, 8)[0]:.2f}; other starts {[round(rule(s, 7)[0], 2) for s in range(12, 22)]}")
INF = 1e9; D = np.abs(a[:, None] - b[None, :1200]).mean(2); C = np.full(D.shape, INF); C[0, :30] = D[0, :30]; back = np.zeros(D.shape, int)
for i in range(1, len(a)):
    for s in (1, 2, 3):
        c = np.r_[np.full(s, INF), C[i - 1][:-s]] + (s > 1) * 3; m = c < C[i]; C[i][m] = c[m]; back[i][m] = s
    C[i] += D[i]
j = int(np.argmin(C[-1])); p = [j]
for i in range(len(a) - 1, 0, -1): j -= back[i][j]; p.append(j)
p = np.array(p[::-1]); miss = sorted(set(range(p[0], p[-1] + 1)) - set(p)); g = np.diff(miss)
print(f"blind: frames {p[0] + 1} to {p[-1] + 1} of JALVINSACH, difference {D[np.arange(len(a)), p].mean():.2f}; left out {len(miss)}, first ones (from 0) {miss[:6]}, distances {dict(zip(*[x.tolist() for x in np.unique(g, return_counts=True)]))}")
black = (a.max(1) < 40); print("dark frames in 574016:", int(black.sum()))
# The drawing: three rows of 300 of the first 900 pixels, 574016 above and JALVINSACH below, each frame at its place; black in 574016's strips where a frame is missing.
from PIL import Image, ImageDraw, ImageFont
f = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 34); im = Image.new("RGB", (1000, 690), "white"); dr = ImageDraw.Draw(im); up = np.zeros((900, 3)); up[p[p < 900]] = a[:(p < 900).sum()]
for r in range(3):
    y = 10 + r * 228; dr.text((10, y), f"Pixels {r * 300} to {r * 300 + 299}:  574016 above, JALVINSACH below", fill="black", font=f)
    for k, s in enumerate((up, b[:900])): im.paste(Image.fromarray(np.clip(s[r * 300:r * 300 + 300] * 1.0, 0, 255).astype(np.uint8)[None]).resize((980, 72), Image.NEAREST), (10, y + 48 + k * 78))
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "574016-jalvinsach.png"))
