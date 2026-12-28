"""Do any other season 15 noises hold the same file as the three phone-sound (GSM) ones?
A GSM player reads 33 bytes at a time and makes a new block of sound only if the first half-byte is 13, so the first byte is 208 to 223. Otherwise it repeats the last block.
So the phone-sound noises tell us which 33-byte pieces of their file begin with 208 to 223. If another noise is the same file played one byte at a time, its sound must be at one steady level at exactly those places.
Every other noise is laid beside the two noises that give enough places (279 and 367), at every shift of up to 3,000 bytes, with 1 or 2 values a byte or 2 bytes a value.
Each noise is first evened out: its own average and loudness over 331 values are taken away.
Score: the average at those places, less the middle value over all 6,001 shifts of the same pair, in units of the usual spread over those shifts. By luck it stays under about 5 in this many tries.
In a file played as we think, shift 0 is the right one: the noises all start 448 values into their file (see ../season15/files/README.txt).
Run from the project folder: nice python3 -I analysis/season-15-page/gsm_same_file.py > analysis/season-15-page/gsm_same_file.txt"""
import subprocess, pickle, json, glob, numpy as np
G = json.load(open("analysis/season15/files/gsm_frames.json"))
def video(n):
    p = glob.glob(f"archive-org/first-channel-clips/original/*{n}-*")[0]
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
# this noise is not in noise.pkl, because its two saved forms were never decoded there; both are the same sound
a, b = video(318834), video(48930); print("318834 and 48930 hold the same sound: likeness %.4f" % np.corrcoef(a, b)[0, 1])
C = {m[:8]: o["a"].astype(float) for m, o in pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")).items() if 15 in o["seasons"] and m[:8] not in G}; C["4d5ae083"] = a[:, None]
R = []; n = 0
for c, x in C.items():
    two = x.shape[1] == 2 and np.abs(x[:, 0] - x[:, 1]).max() > 1e-4; s = x[1152:].reshape(-1) if two else x[1152:, 0]; s = s[:np.flatnonzero(np.abs(s) > .02)[-1]]
    box = np.ones(331) / 331; near = np.convolve(s, box, "same"); s = (s - near) / np.sqrt(np.convolve((s - near) ** 2, box, "same") + 1e-6)      # so that loud and quiet stretches of a file count the same
    for per in (1, 2, .5):
        for k in ("f47ccf3f", "5e1085c4"):
            A = np.array(G[k]["accepted_frames"]); w = s[448:]
            Z = []
            for o in range(-3000, 3001):
                q = ((A * 33 + o) * per).astype(int); q = q[(q >= 448) & (q < len(s))]
                if len(q) >= 60: Z.append((s[q].mean() * len(q) ** .5, o, len(q)))
            if Z: v = np.array([z[0] for z in Z]); mid = np.median(v); sp = np.median(np.abs(v - mid)) * 1.4826; n += len(Z); R += [((z[0] - mid) / sp, c, k, per, z[1], z[2]) for z in Z]
R.sort(key=lambda r: -abs(r[0])); print("noises", len(C), "comparisons", n)
for r in R[:8]: print("  score %6.1f  noise %s against %s, %s values a byte, shift %d bytes, %d places" % r)
R = [r for r in R if r[1] != "4d5ae083"]; print("strongest among the other noises: score %.1f  %s against %s, shift %d" % (R[0][0], R[0][1], R[0][2], R[0][4]))
A = np.array(G["f47ccf3f"]["accepted_frames"]); F = G["f47ccf3f"]["frames"]; y = a[1152:]; rest = np.setdiff1d(np.arange(F), A); w = y[448:148000]
for nm, q in (("first half", A[:len(A) // 2]), ("second half", A[len(A) // 2:])):
    v = np.array([(y[(q * 33 + o)[(q * 33 + o >= 448)]].mean() - w.mean()) for o in range(-3000, 3001)]); print(nm, "of the places on its own: best shift", int(np.abs(v).argmax()) - 3000)
i, j = A * 33, rest * 33; i, j = i[i >= 448], j[(j >= 448) & (j < len(y))]
print("level where the phone sound moved on: average %.2f, spread %.2f (%d places); where it did not: %.2f, spread %.2f (%d places)" % (y[i].mean(), y[i].std(), len(i), y[j].mean(), y[j].std(), len(j)))
e = np.flatnonzero(np.abs(a) > .02)[-1] - 1152 + 1; print("bytes in the file: about %d by one byte a value, %d by the phone sound (whole pieces of 33, up to the last one heard)" % (e, F * 33))
