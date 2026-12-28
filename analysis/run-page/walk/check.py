"""Checks RUN's pictures against the video, and what else the marks could say.
   nice python3 -B analysis/run-page/walk/check.py > analysis/run-page/walk/check.txt      (project folder; numpy, PIL, ffmpeg)"""
import subprocess, io, numpy as np
from PIL import Image
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐RUN.mp4"
def run(vf, fmt): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", F, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", vf, "-pix_fmt", fmt, "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8)
y, u, v = (run(f"extractplanes={p},scale=1:1:flags=area", "gray").astype(float) for p in "yuv"); n = len(y); keep = np.arange(n) % 6 != 4
def rgb(kr, kb):
    Y = (y - 16) * 255 / 219; U = (u - 128) * 255 / 224; V = (v - 128) * 255 / 224; r = Y + 2 * (1 - kr) * V; b = Y + 2 * (1 - kb) * U; return np.stack([r, (Y - kr * r - kb * b) / (1 - kr - kb), b], 1)
A = {"BT.601": rgb(.299, .114), "BT.709": rgb(.2126, .0722)}
print("frames", n, "kept", keep.sum(), "= 449 x", keep.sum() / 449, "\n\n1. COLOUR RULE (the file has no label). Colours outside 0 to 255")
for k, c in A.items(): o = np.maximum(-c, c - 255).max(1); print(f"   {k}: over 3 levels outside {100 * (o > 3).mean():.2f}%, over 10 {100 * (o > 10).mean():.2f}%, farthest {o.max():.0f}")
pic = np.asarray(Image.open("analysis/widths-and-delock/pictures/run-449.png").convert("RGB")).astype(float); print("\n2. PICTURES against the video, mean difference in levels; run-449.png", pic.shape)
for k, c in A.items():
    p = np.clip(c, 0, 255)[keep].reshape(449, 449, 3)
    for o in ((0, 1, 2), (2, 1, 0)): print(f"   {k}, {'RGB' if o[0] == 0 else 'BGR'}: run-449.png {np.abs(pic - p[..., o]).mean():.2f}")
    print("      largest %.0f; rows with a mean over 5: %d" % (np.abs(pic - p).max(), (np.abs(pic - p).mean((1, 2)) > 5).sum()))
p = np.clip(A["BT.601"], 0, 255)[keep].reshape(449, 449, 3)
m = np.asarray(Image.open("analysis/widths-and-delock/pictures/run-message.png").convert("RGB")).astype(float); print("   run-message.png", m.shape, end="")
for z in range(2, 17):
    if m.shape[0] % z == 0 and m.shape[1] % z == 0:
        s = m[z // 2::z, z // 2::z]; h, w = s.shape[:2]
        if w <= 449: print(f" | {z} to a pixel, {h} rows, {w} columns: {np.abs(s - p[:h, :w]).mean():.2f}", end="")
print("\n\n3. SINGLE FRAMES as PNG files, beside run-449.png")
for want in (0, 180 + 449 * 5, 449 * 135 + 245, 449 * 200 + 30, 449 * 449 - 1):
    fr = np.flatnonzero(keep)[want]; b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % max(fr / 30 - .001, 0), "-i", F, "-frames:v", "1", "-vf", "scale=in_color_matrix=bt601", "-c:v", "png", "-f", "image2pipe", "-"], capture_output=True).stdout
    print(f"   row {want // 449 + 1}, column {want % 449 + 1}, frame {fr}: video", np.asarray(Image.open(io.BytesIO(b)).convert("RGB")).mean((0, 1)).round().astype(int).tolist(), "| picture", pic.reshape(-1, 3)[want].astype(int).tolist())
print("\n4. THE COMMUNITY'S PICTURES, green channel, rows laid on the list of frames")
import glob
for f in ("RUNcomposite_539s673.full.png", "Panhandles.png"):
    im = np.asarray(Image.open("sources/community-wiki/docs/" + f).convert("RGB")).astype(float); print("  ", f, im.shape, end=" ")
    g = np.clip(A["BT.601"], 0, 255); W = min(538, im.shape[1])
    if f[0] == "R":
        for o in ((0, 1, 2), (2, 1, 0)): h = min(im.shape[0], n // 539); print("| 539 to a row, %s %.1f" % ("RGB" if o[0] == 0 else "BGR", np.abs(im[:h, :W] - g[:539 * h].reshape(h, 539, 3)[:, :W][..., o]).mean()), end=" ")
    print()
s = p.mean(2); print("\n5. THE PICTURE. Brightness by block of 45 x 45 (rows down)"); print(np.array([[s[r:r + 45, c:c + 45].mean() for c in range(0, 449, 45)] for r in range(0, 449, 45)]).round().astype(int))
sat = p.max(2) - p.min(2); print("   mean difference between the strongest and weakest colour, rows 1 to 24:", sat[:24].mean(1).round().astype(int).tolist(), "| rows 25 on", round(float(sat[24:].mean())))
print("   red minus blue, rows 1 to 24:", (p[:24, :, 0] - p[:24, :, 2]).mean(1).round().astype(int).tolist(), "| rows 25 on", round(float((p[24:, :, 0] - p[24:, :, 2]).mean())))
print("   pixels over 250 in all channels: rows 110 to 160, columns 195 to 285: %d; elsewhere from row 2: %d" % ((p[109:160, 194:285].min(2) > 250).sum(), (p[1:].min(2) > 250).sum() - (p[109:160, 194:285].min(2) > 250).sum()))
print("\n6. THE MARKS"); q = p[0, :180].reshape(20, 9, 3); b8 = q[:, :8]; w = b8.min(2) > 200; b = b8.max(2) < 55
print(f"   160 marks: {w.sum()} white (darkest channel {b8[w].min():.0f} or more), {b.sum()} black (lightest channel {b8[b].max():.0f} or less), {160 - w.sum() - b.sum()} neither; 20 grey marks, channels {q[:, 8].min():.0f} to {q[:, 8].max():.0f}; next pixels", p[0, 180:184].round().astype(int).tolist())
B = w.astype(int); ok = lambda t: sum(32 <= c < 127 for c in t); show = lambda t: "".join(chr(c) if 32 <= c < 127 else "." for c in t); two = 2 ** np.arange(7, -1, -1)
for nm, X in (("as read", B), ("black and white exchanged", 1 - B), ("smallest place first", B[:, ::-1]), ("both", 1 - B[:, ::-1])): t = X @ two; print(f"   {nm}: {ok(t)} of 20 printable  {show(t)}")
al = p[0, :200]; code = np.where(al.min(1) > 200, 1, np.where(al.max(1) < 55, 0, 2)); print("   groups begun elsewhere (grey counted as 0):", end=" ")
for st in range(1, 9): t = np.where(code == 2, 0, code)[st:st + 171].reshape(19, 9)[:, :8] @ two; print(f"{st}: {ok(t)} of 19 '{show(t)}'", end=" ")
o = code[(code != 2) & (np.arange(200) < 180)]; print("\n   grey left out, seven digits to a letter:", *[f"start {k}: {show(o[k:k + (160 - k) // 7 * 7].reshape(-1, 7) @ two[1:])}" for k in range(7)], sep="\n      ")
allf = np.clip(A["BT.601"], 0, 255)
for d in range(6):
    r = allf[:400][np.arange(400) % 6 != d][:180].reshape(20, 9, 3); cl = np.where(r.min(2) > 200, 1, np.where(r.max(2) < 55, 0, 2)); good = (cl[:, :8] < 2).all(1) & (cl[:, 8] == 2); print(f"   place {d} of six left out: {good.sum()} of 20 groups are eight marks and a grey one;", show(np.where(cl[:, :8] == 1, 1, 0) @ two))
print("   lengths of the white runs, repeats left out:", dict(zip(*map(np.ndarray.tolist, np.unique([len(r) for r in "".join(map(str, code[:180])).replace("2", "0").split("0") if r], return_counts=True)))))
print("   printable: 95 of 256 = %.3f; 20 groups by chance %.1e" % (95 / 256, (95 / 256) ** 20)); print("   changing one mark gives another printable character in %.0f%% of the 160 cases" % (100 * np.mean([32 <= int(B[i] @ two) ^ (1 << k) < 127 for i in range(20) for k in range(8)])))
