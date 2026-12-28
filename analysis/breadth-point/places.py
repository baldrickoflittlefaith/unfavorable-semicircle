"""B0: which frames of BREADTH hold the same colour, by place in the 90-frame pattern and distance in frames. No list of dropped frames is assumed.
nice PYTHON -B analysis/breadth-point/places.py WORK > analysis/breadth-point/places.txt"""
import numpy as np, sys
def raw(v): return np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(np.int32)
if __name__ == "__main__":
    out = []
    for v in (1, 0):
        P = raw(v); m = (len(P) - 200) // 90; T = np.zeros((90, 131))
        for d in range(1, 131):
            q = ((P[d:d + m * 90] - P[:m * 90]) ** 2).sum(1); T[:, d] = (q <= 4).reshape(m, 90).mean(0)
        out.append(T); print(f"BREADTH {v}: for each place, the distances (frames) at which the share within 2 levels stands out: share over 0.25 and over 2 x the mean of the four next distances")
        for i in range(90):
            r = [(d, round(float(T[i, d]), 2)) for d in range(1, 129) if T[i, d] > .25 and T[i, d] > 2 * np.mean([T[i, e] for e in (d - 2, d - 1, d + 1, d + 2) if e > 0])]; print(f"  {i:2d} (group {i * 17 / 90:5.2f}):", " ".join(f"+{d}:{s}" for d, s in r))
    np.save(sys.argv[1] + "/places.npy", np.array(out))
