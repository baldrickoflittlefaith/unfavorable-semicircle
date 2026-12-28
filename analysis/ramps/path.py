"""The whole of MOTH as one path. Joins the videos (500,000 held colours each), finds every tile and prints start (in
units of 99 x 99 held colours), hold, scan direction and rows. Writes path.tsv."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from tiles import *
T = 9801
have = MOTHS
pos = lambda k: (k if k < 46 else k - 1) * 500000          # there was never a MOTH 46


def allrows():
    """Rows over the joined series; gaps where videos are missing are marked None."""
    out, run = [], []
    for k in have + [99]:
        if run and pos(k) != pos(run[-1]) + 500000 or k == 99:
            x = np.concatenate([moth(j)[:500000] for j in run]); out.append((pos(run[0]), len(x), rows(x))); run = []
        run.append(k)
    return out


if __name__ == "__main__":
    f = open(OUT + "/path.tsv", "w"); f.write("start\tend\thold\tu_dir\tv_dir\trows\tv_first\tv_last\n")
    for p0, n, R in allrows():
        i = 0
        while i < len(R):
            # a turn row can carry extra samples of the next tile; class every row by nearest power of 3
            h = lambda r: 3.0 ** round(np.log(r[1] / 99) / np.log(3)) if abs(r[1] / 99 / 3.0 ** round(np.log(r[1] / 99) / np.log(3)) - 1) < .05 else None
            j = i + 1
            while j < len(R) and h(R[j]) == h(R[i]) and R[j][2] == R[i][2] and abs(R[j][3] - R[j - 1][3]) < .2: j += 1
            a, b = R[i], R[j - 1]
            f.write(f"{p0+a[0]}\t{p0+b[0]+b[1]}\t{h(a) or a[1]/99:.4g}\t{a[2]}\t{np.sign(b[3]-a[3]):.0f}\t{j-i}\t{a[3]:.2f}\t{b[3]:.2f}\n"); i = j
        f.write("gap\n")
