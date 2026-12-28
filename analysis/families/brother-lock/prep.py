"""Collect the pictures: LOCK, the LOCK posted in 2022, BROTHER, and the control pictures, all from viewer/composites/ (the 2022 picture is the
community's file, only read). Saves work/pics.npz, work/pics.txt and work/sheet.png.   python3 -I analysis/families/brother-lock/prep.py"""
import sys; from pathlib import Path
H = Path(__file__).resolve().parent; P = H.parents[2]; sys.dont_write_bytecode = True; sys.path.insert(0, str(P / "analysis/pictures-study"))
from pic import *; from expand import expand; from unrate import fit, source_index
from PIL import ImageDraw
C = P / "viewer/composites"; g = {}
one = lambda n: load([C / "one-offs" / (n + ".rgb")])
ser = lambda n, r: [C / "series" / f"{n}-{i}.rgb" for i in r]
def slow(px, f): _, ph, _ = fit(px, f); return px[np.r_[True, np.diff(source_index(len(px), f, ph)) > 0]]
g["LOCK"] = expand(one("lock"), 30 / 38, 250, 250)[0]
im = np.asarray(Image.open(P / "sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGBA"), np.float32); g["LOCK-2022"] = im[..., :3] * im[..., 3:] / 255
g["BROTHER"] = np.concatenate([slow(load([p]), 23) for p in ser("brother", range(32))])[:512 ** 2].reshape(512, 512, 3)
# --- controls. Pictures more than twice as long as they are high are cut into pieces
b = np.concatenate([expand(load([C / f"brine/{i}.rgb"]), .5407, 1000, 10)[0] for i in range(16)])
for k, x in enumerate((0, 340, 680)): g[f"BRINE-{k+1}"] = b[:, x:x + 320]
h = one("harvest").reshape(700, 750, 3); g["HARVEST-topleft"], g["HARVEST-topright"], g["HARVEST-bottomleft"], g["HARVEST-bottomright"] = h[2:320, :400], h[2:285, 405:], h[326:628, :375], h[326:628, 375:]
q = one("golden").reshape(769, 769, 3); g["GOLDEN-tl"], g["GOLDEN-tr"], g["GOLDEN-bl"], g["GOLDEN-br"] = q[:376, :384], q[:360, 385:], q[385:675, :384], q[385:675, 385:]
g["RAPID"] = wrap(one("rapid"), 500, 0, 500)
g["CLEAN"] = np.concatenate([expand(load([p]), 30 / 31, 512, 64)[0] for p in ser("clean", range(8))])
g["BROAD"] = load(ser("broad", range(10))).reshape(1000, 1000, 3); g["STEM"] = one("stem").reshape(1000, 1000, 3)
g["JALVINSACH"] = one("jalvinsach").reshape(500, 500, 3)[8:]; g["REDLOC"] = wrap(one("redloc"), 90, 0, 90); g["DIAGONAL"] = one("diagonal").reshape(210, 210, 3)
g["SLIM"] = np.concatenate([expand(load([p]), .96, 300, 75)[0] for p in ser("slim", range(4))])
g["FOND"] = np.concatenate([slow(load([p]), 4) for p in ser("fond", range(8))])[:45600].reshape(228, 200, 3)
g["FEND"] = wrap(load(ser("fend", range(3))), 297, 198 * 297 + 4, 99).reshape(99, 99, 3, 3).mean(2); g["MOTH"] = wrap(load(ser("moth", [0])), 2673, 0, 374)[:, :748]
for n, w, r in (("port", 332, 332), ("run", 449, 449), ("cfo", 365, 271), ("gen", 240, 208), ("coef", 83, 75)): g[n.upper()] = wrap(slow(one(n), 25), w, 0, r)
n = wrap(slow(one("node"), 25), 699, 0, 299); g["NODE-left"], g["NODE-right"] = n[:, :349], n[:, 350:]
f = wrap(load([C / "one-offs" / f"form-{i}.rgb" for i in range(3)]), 1664, 0, 205)
for k in range(4): g[f"FORM-{k+1}"] = f[:, k * 416:(k + 1) * 416]
g["ROOT"] = wrap(one("root"), 887, 0, 886); g["CULLET"] = wrap(one("cullet"), 1152, 0, 452)[:, :904]; g["LOYAL"] = wrap(one("loyal"), 256, 0, 256)
g["BRING"] = wrap(one("bring"), 73.8, 0, 146)
for n, w in (("brother", 100), ("belt", 365), ("rate", 128)): c = np.fromfile(C / f"columns/{n}.col", np.uint8).reshape(50, -1)[2]; r = len(c) // w; g["SN-" + n] = np.repeat(c[:r * w].reshape(r, w, 1), 3, 2).astype(np.float32)
W = {"season-1": 43, "season-2": 30, "season-3": 27, "season-4": 68, "season-5": 70, "season-6": 70, "season-7a": 78, "season-7b": 78, "season-8": 29, "season-9": 64, "season-10": 72, "season-11": 59, "season-12": 38, "season-13": 34, "season-14": 40, "season-16": 100, "season-17": 95, "el": 70, "ria": 25, "lee": 128}
for n, w in W.items():
    a = load([C / "clips" / (n + ".rgb")]); r = len(a) // w
    if min(r, w) >= 24: a = wrap(a, w, 0, r); g[n.upper()] = a[:2 * w, :2 * r]
# quarters of four large pictures that hold different things in different places
for n in ("RAPID", "CLEAN", "BROAD", "RUN"):
    a = g[n]; y, x = a.shape[0] // 2, a.shape[1] // 2; g[n + "/1"], g[n + "/2"], g[n + "/3"], g[n + "/4"] = a[:y, :x], a[:y, x:], a[y:, :x], a[y:, x:]
# known real pairs, to see whether the search finds what it should
g["known RELOCK"] = expand(one("relock"), 30 / 38, 250, 250)[0]
b = np.asarray(Image.open(P / "sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB"), np.float32); print("large BRILL picture", b.shape); g["known BRILL-2022"] = b[:640, 180:820]
if __name__ == "__main__":
    (H / "work").mkdir(exist_ok=True); out = {}
    for k, v in g.items(): out[k] = np.clip(v, 0, 255).astype(np.uint8); assert max(v.shape[:2]) <= 2.05 * min(v.shape[:2]), (k, v.shape)
    np.savez_compressed(H / "work/pics.npz", **out); (H / "work/pics.txt").write_text("".join(f"{k}\t{v.shape[1]} x {v.shape[0]}\n" for k, v in out.items())); print(len(out) - 5, "controls")
    S = Image.new("RGB", (12 * 160, -(-len(out) // 12) * 175)); d = ImageDraw.Draw(S)
    for i, (k, v) in enumerate(out.items()):
        im = Image.fromarray((levels(v.astype(np.float32)) * 255).astype(np.uint8)); s = 155 / max(im.size); S.paste(im.resize((round(im.width * s), round(im.height * s)), Image.BOX if s < 1 else 0), (i % 12 * 160, i // 12 * 175 + 14)); d.text((i % 12 * 160, i // 12 * 175), k, fill="white")
    S.save(H / "work/sheet.png")
