"""CULLET as filled faces for the 3D viewer, as sent and smoothed.   nice python -B analysis/shape-tools/surfaces.py
Corners, faces and their order: analysis/cullet-shape/cullet.obj, whose groups name the 36 pieces. The file lists the faces piece by piece; their number in the video is found again
from the frames (viewer/composites/one-offs/cullet.rgb: 6 frames a face, corners in frames 1, 2, 3 and 5), since the order inside a piece is kept. Places: analysis/cullet-shape/cullet-parts.model.json and
cullet-parts-smooth.model.json, which hold the same corners in the same order, group by group. Checked below."""
import base64, json, re, sys; sys.path[:0] = ["tools"]
import numpy as np
from model import save, faces
D = "analysis/cullet-shape/"; V, F, G, K, names = [], [], [], [], []
for l in open(D + "cullet.obj"):
    w = l.split()
    if l[0] == "v": V.append([float(x) for x in w[1:4]])
    elif l[0] == "g": names.append(re.sub(r"_\d+$", "", w[1]).replace("_", " "))
    elif l[0] == "f": F.append([int(x) - 1 for x in w[1:5]]); G.append(names[-1]); K.append(len(names) - 1)
V, F, G, K = np.array(V), np.array(F), np.array(G), np.array(K)
print(len(V), "corners,", len(F), "faces,", len(names), "pieces:", list(dict.fromkeys(names)))
video = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3)[:len(F) * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]].astype(float)
queue = [np.flatnonzero(K == k) for k in range(len(names))]; head = np.zeros(len(names), int); sent = np.zeros(len(F), int); miss = np.zeros(len(F)); second = np.zeros(len(F))
for i in range(len(F)):      # the next face of the video is the next unused face of one of the pieces: the one whose corners are nearest
    d = [np.abs(V[F[q[h]]] - video[i]).max() if h < len(q) else 1e9 for q, h in zip(queue, head)]; k = int(np.argmin(d)); miss[i] = d[k]; second[i] = np.partition(d, 1)[1]
    sent[queue[k][head[k]]] = i; head[k] += 1
print("largest difference between a corner in the video and in the file: median %.2f, 99%% %.2f, most %.2f levels; next best piece: 1%% %.1f, least %.1f" % (np.median(miss), np.percentile(miss, 99), miss.max(), np.percentile(second, 1), second.min()))
assert all(head[k] == len(q) for k, q in enumerate(queue))
for n, new, title in (("cullet-parts", "cullet-surface", "CULLET as filled faces, as sent"), ("cullet-parts-smooth", "cullet-surface-smooth", "CULLET as filled faces, smoothed by this project")):
    out = []
    for p in json.load(open(D + n + ".model.json"))["parts"]:
        if "points" not in p: continue
        P = np.frombuffer(base64.b64decode(p["points"]), "<u2").reshape(-1, 3) / 257; mine = np.flatnonzero(G == p["name"]); mine = mine[np.argsort(sent[mine])]; o = np.unique(F[mine]); assert len(P) == len(o)
        if n == "cullet-parts": assert np.abs(P - V[o]).max() < .02
        out.append(faces(p["name"], P, np.searchsorted(o, F[mine]), p["colour"], number=sent[mine]))
    save(f"analysis/shape-tools/{new}.model.json", title, out, sent=dict(key="one-offs/cullet", frames=6))
