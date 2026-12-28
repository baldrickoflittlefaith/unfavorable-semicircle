"""Draws the still picture at the top of the LOCUS page from the two 3D models that the page also shows: python3 -B analysis/locus-page/v2/shape.py   (from the project folder; needs numpy and Pillow)"""
import base64, json, sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import sheet, words, font, INK
from PIL import Image
def model(n):
    P, C = [], []
    for p in json.load(open(f"analysis/locus-page/locus-{n}.model.json"))["parts"]:
        P.append(np.frombuffer(base64.b64decode(p["points"]), "<u2").reshape(-1, 3) / 65535. - .5); C.append(np.frombuffer(base64.b64decode(p["tints"]), "u1").reshape(-1, 3))
    return np.concatenate(P), np.concatenate(C)
def draw(P, C, size, yaw, tilt, dot):
    P = P - (P.max(0) + P.min(0)) / 2; c, s = np.cos(yaw), np.sin(yaw); x, z = c * P[:, 0] + s * P[:, 2], -s * P[:, 0] + c * P[:, 2]; c, s = np.cos(tilt), np.sin(tilt); y, z = c * P[:, 1] - s * z, s * P[:, 1] + c * z
    k = size * .96 / max(np.ptp(x), np.ptp(y)); u = ((x - (x.max() + x.min()) / 2) * k + size / 2).astype(int); v = (size / 2 - (y - (y.max() + y.min()) / 2) * k).astype(int); im = np.full((size, size, 3), 12, "u1")
    for i in np.argsort(z): im[max(v[i] - dot, 0):v[i] + dot, max(u[i] - dot, 0):u[i] + dot] = C[i]   # far points first
    return Image.fromarray(im)
im, d = sheet(560); im.paste(draw(*model("piece"), 480, 1.05, .25, 2), (8, 70)); im.paste(draw(*model("copies"), 480, -.4, .35, 2), (512, 70))
for x, t in ((248, "One piece"), (752, "Its eight copies")): d.text((x, 45), t, font=font(36), fill=INK, anchor="ms")
im.quantize(64, dither=0).save("analysis/locus-page/v2/shape.png", optimize=True)
