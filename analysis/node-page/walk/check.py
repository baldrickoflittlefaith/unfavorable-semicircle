"""Checks NODE's pictures against the video: colour order, colour rule, size, completeness, and the community's composite.
   nice python3 -B analysis/node-page/walk/check.py > analysis/node-page/walk/check.txt      (project folder; numpy, PIL, ffmpeg)"""
import subprocess, io, numpy as np
from PIL import Image
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"
def run(vf, fmt, *o): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", F, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", vf, *o, "-pix_fmt", fmt, "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8)
# stored numbers: brightness and two colour differences, one of each for a frame
y = run("extractplanes=y,scale=1:1:flags=area", "gray").astype(float); u = run("extractplanes=u,scale=1:1:flags=area", "gray").astype(float); v = run("extractplanes=v,scale=1:1:flags=area", "gray").astype(float); n = len(y)
print("frames", n, "| labelled BT.709; stored brightness from", y.min(), "to", y.max())
keep = np.arange(n) % 6 != 4
def rgb(kr, kb):
    Y = (y - 16) * 255 / 219; U = (u - 128) * 255 / 224; V = (v - 128) * 255 / 224; r = Y + 2 * (1 - kr) * V; b = Y + 2 * (1 - kb) * U; return np.stack([r, (Y - kr * r - kb * b) / (1 - kr - kb), b], 1)
A = {"BT.601": rgb(.299, .114), "BT.709": rgb(.2126, .0722)}
print("\n1. COLOUR RULE. Colours outside 0 to 255 cannot come from a real colour."); 
for k, c in A.items(): o = np.maximum(-c, c - 255).max(1); print(f"   {k}: over 3 levels outside {100 * (o > 3).mean():.2f}%, over 10 {100 * (o > 10).mean():.2f}%, farthest {o.max():.0f} levels")
print("\n2. PICTURES against the video, mean difference in levels")
pic = np.asarray(Image.open("analysis/widths-and-delock/pictures/node-699.png").convert("RGB")).astype(float); print("   node-699.png", pic.shape, end=" | ")
t = np.asarray(np.fromfile("viewer/composites/one-offs/node.rgb", np.uint8).reshape(-1, 3), float); print("node.rgb", t.shape)
for k, c in A.items():
    q = np.clip(c, 0, 255); p = q[keep].reshape(299, 699, 3)
    for o in ((0, 1, 2), (2, 1, 0)): print(f"   {k}, order {'RGB' if o[0] == 0 else 'BGR'}: node-699.png {np.abs(pic - p[..., o]).mean():.2f}, node.rgb {np.abs(t - q[:, o]).mean():.2f}")
    d = np.abs(pic - p).max(2); print(f"      largest difference in node-699.png {d.max():.0f}; rows with a mean over 10: {(d.mean(1) > 10).sum()}")
im = np.asarray(Image.open("sources/community-wiki/docs/Node_composite_width_839.full.png").convert("RGB")).astype(float); print("\n3. THE COMMUNITY'S COMPOSITE", im.shape)
q = np.clip(A["BT.601"], 0, 255); q7 = np.clip(A["BT.709"], 0, 255)
for w in (838, 839):
    for nm, c in (("BT.601", q), ("BT.709", q7)):
        for o in ((0, 1, 2), (2, 1, 0)):
            for off in (0, -1, 1, 2):
                h = min(300, (n - max(off, 0)) // w); f = c[max(off, 0):max(off, 0) + w * h].reshape(h, w, 3)[..., o]; m = min(838, w); g = np.abs(im[:h, :m] - f[:, :m]).mean()
                if off == 0 or g < 20: print(f"   {w} to a row, {nm}, {'RGB' if o[0] == 0 else 'BGR'}, start {off}: {g:.1f}")
# colour order, once more from single frames written as PNG by ffmpeg
print("\n4. SINGLE FRAMES as PNG files, beside the same pixel of node-699.png")
P = pic.reshape(-1, 3)
for want in (20 * 699 + 30, 20 * 699 + 200, 150 * 699 + 550, 298 * 699 + 698):
    fr = np.flatnonzero(keep)[want]; b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % (fr / 30 - .001), "-i", F, "-frames:v", "1", "-vf", "scale=in_color_matrix=bt601", "-c:v", "png", "-f", "image2pipe", "-"], capture_output=True).stdout
    print(f"   row {want // 699 + 1}, column {want % 699 + 1}, frame {fr}: video", np.asarray(Image.open(io.BytesIO(b)).convert("RGB")).mean((0, 1)).round().astype(int).tolist(), "| picture", P[want].astype(int).tolist())
print("\n5. WHERE THE ROWS OF THE COMMUNITY'S COMPOSITE COME FROM: each row laid on the whole list of frames (BT.601, green), both directions of row and three channel orders")
def find(row, col):
    z = row - row.mean(); M = 2 ** 19; g = col - col.mean(); r = np.fft.irfft(np.fft.rfft(g, M) * np.conj(np.fft.rfft(z, M)), M)[:n - len(z)]; k = int(r.argmax()); s = g[k:k + len(z)]; return k, np.corrcoef(row, s)[0, 1]
for ch in range(3):
    for to in range(3): print(f"   row 151, its channel {'RGB'[ch]} against the video's {'RGB'[to]}: likeness %.3f at frame %d" % find(im[150, :, ch], q[:, to])[::-1])
at = [find(im[r, :, 1], q[:, 1]) for r in range(300)]
print("   rows 1, 2, 3, 100, 200, 298, 299, 300 begin at frame:", [(r + 1, at[r][0], round(float(at[r][1]), 2)) for r in (0, 1, 2, 99, 199, 297, 298, 299)])
