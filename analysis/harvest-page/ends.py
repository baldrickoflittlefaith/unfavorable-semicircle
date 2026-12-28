"""python ends.py WORK : check F of CHECKS.txt. After sound.py, with the same folder."""
import sys, numpy as np; sys.stdout_ = sys.stdout; import io, contextlib
src = open("analysis/harvest-page/sound.py").read().split("# the long recording")[0]; exec(src)
z = resample(np.array(v[:len(v) // 20 * 20]), len(v) // 20); y = white(z, 2205); rng = np.random.default_rng(1)
def go(nm, t0, zero, line, secs):
    print(nm)
    for a in secs:
        p = white(cut(t0 + a - zero - 1, 4), R)[R:-R]; p = p / np.linalg.norm(p)
        def at(s): i = int(round(s * R)); q = y[max(i - 22, 0):i + len(p) + 22]; return 0 if len(q) < len(p) else max(abs(float(q[k:k + len(p)] @ p)) / (np.linalg.norm(q[k:k + len(p)]) + 1e-9) for k in range(len(q) - len(p) + 1))
        c = at(a + line); b = max(at(s) for s in rng.uniform(5, 470, 200)); print("  second %5.1f of the recording = HARVEST %s : %.2f, luck %.2f %s" % (a, hm(max(0, a + line) * 70.56), c, b, "in line" if c > b else ""))
go("first tone recording, from the play at 2:09:43, which goes on after the handshake", 7783.450, 0, -47 / 70.56, [150, 160, 166, 168, 170, 172, 174, 176, 178, 180, 184, 188, 192])
go("first tone recording, start, from the play at 2:52:49", 10368.906, 0, -47 / 70.56, [1, 3, 5, 7, 9, 11])
go("second, start, from the play at 2:14:51", 8091.0, 0, 21654 / 70.56, [0, 2, 4, 10, 20, 30, 32, 34, 36, 38, 40, 42, 50]); go("second, start, on the later line", 8091.0, 0, 21646.7 / 70.56, [30, 32, 34, 36, 38, 40, 42, 50, 60])
go("second, end, from the play at 5:54:21", 21261.871, 0, 26656 / 70.56 - 71, [150, 160, 164, 166, 168, 169, 170, 171])
