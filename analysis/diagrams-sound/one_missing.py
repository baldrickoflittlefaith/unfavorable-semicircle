"""Draws what lost videos do to a picture (one-missing.png), with a piece of BRILL, whose titles number the pixels. Run from the project folder: nice python3 -B analysis/diagrams-sound/one_missing.py
Colours and numbers come from analysis/layout/tab.npz (season 99 is BRILL). A row is 1,000 pixels."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
z = np.load("analysis/layout/tab.npz"); s = z["season"] == 99; num, rgb = z["num"][s], z["rgb"][s].astype(np.uint8); o = np.argsort(num); num, rgb = num[o], rgb[o]
A = np.full((30000, 3), 999); A[num] = rgb; lost = A[:, 0] == 999; Y0, Y1, X0, X1 = 13, 29, 296, 344; LOST = 17333; assert lost[LOST]
G = np.array([255, 0, 200]); whole = A.copy(); whole[lost] = G; one = np.delete(whole, LOST, 0); gone = lost & (np.arange(len(A)) >= Y0 * 1000); held = np.where(lost[:, None], G, A)[~gone]      # held: only the videos lost from the first row shown onwards are taken out
crop = lambda a: a[:29000].reshape(-1, 1000, 3)[Y0:Y1, X0:X1].astype(np.uint8)
inside = [int(q) for q in np.flatnonzero(lost) if Y0 <= q // 1000 < Y1]; print("lost in rows", Y0 + 1, "to", Y1, ":", len(inside), "| before them", int(lost[:Y0 * 1000].sum()), "| marked in the crop", [q for q in inside if X0 <= q % 1000 < X1], "| shift at the last row", int(lost[:Y1 * 1000].sum()))
if __name__ == "__main__":
    fig = plt.figure(figsize=(10, 13.2)); h = .96 * 10 / 13.2 * (Y1 - Y0) / (X1 - X0)
    for k, (a, t) in enumerate(((whole, "Every video in its place"), (one, "One lost: everything after it slides left"), (held, "With all 75 lost from these rows, it smears"))):
        b = .686 - k * .322; ax = fig.add_axes([.02, b, .96, h]); ax.imshow(crop(a), interpolation="nearest", aspect="auto", extent=(X0, X1, Y1, Y0)); ax.axis("off"); fig.text(.02, b + h + .022, t, va="center")
        q, r = LOST % 1000, LOST // 1000
        if k == 0: ax.add_patch(plt.Rectangle((q, r), 1, 1, fill=False, ec=ORANGE, lw=6, clip_on=False))
        if k == 1: ax.plot([X0, q, q, X1], [r + 1, r + 1, r, r], color=ORANGE, lw=4)
    fig.savefig(O + "one-missing.png", dpi=100)
