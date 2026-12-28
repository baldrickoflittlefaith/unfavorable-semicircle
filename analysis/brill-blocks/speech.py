"""Is there speech in the restored sound?   SPEECHPY speech.py WORK READING.npy > speech.txt   (silero-vad, scipy)"""
from common import *; import torch, restore_lib as rl; from silero_vad import load_silero_vad; from scipy.signal import resample_poly
torch.set_num_threads(1); vad = load_silero_vad(); rg = np.random.default_rng(3); SR = 16000; N = 34544; fs = N / B
def to16(x): return resample_poly(np.asarray(x, float) - np.mean(x), 160, 441)
def run(x):
    a = x / np.quantile(np.abs(x), .999) * .6; a = a.clip(-1, 1).astype("f4"); vad.reset_states()
    with torch.no_grad(): p = np.array([vad(torch.from_numpy(a[i:i + 512].copy()), SR).item() for i in range(0, len(a) - 512, 512)])
    return p.mean(), (p > .5).mean()
def show(nm, x): r = run(x); print(f"{nm}: {len(x) / SR:.0f} s, mean {r[0]:.3f}, share over 0.5 {r[1]:.1%}", flush=True); return r
T = np.load(W + "tapeA.npy").astype(float); tl = lambda m: T[(m + 1) * N:(m + 2) * N]; Rr = np.array(A[:, 1], float); rows = [l.split() for l in list(open(H + "/placed.tsv"))[1:]]
ab = [(k, int(round(float(u) + (k - int(a)) * (1 - 2 * int(d)))), int(d)) for a, b, u, v, d, s in rows if s != "OPEN" and float(u) <= 614 and float(u) % 1 == 0 for k in range(int(a), int(b) + 1)]
x16 = to16(T); a0 = show("A restored", x16); show("A restored, backwards", x16[::-1]); raw = to16(np.concatenate([rl.block(Rr, k, 0) for k, m, d in ab])); r0 = show("the same blocks as posted", raw)
n16 = int(N / 2.75625); o = []
for _ in range(40): o.append(run(np.concatenate([x16[i * n16:(i + 1) * n16] for i in rg.permutation(615)]))[1])
print(f"A in 40 random orders: share middle {np.median(o):.1%}, 38th of 40 {np.sort(o)[37]:.1%}, highest {max(o):.1%}")
rest = []; lev = []
for k, m, d in ab:
    y = rl.block(Rr, k, d); a = tl(m) - tl(m).mean(); y = y - y.mean(); y = y - (y @ a) / (a @ a + 1e-9) * a; rest.append(y[::-1] if d else y); lev.append(np.std(y) / np.std(a))
print(f"right side less A: middle height {np.median(lev):.2f} of A's; blocks with more than half: {np.mean(np.array(lev) > .5):.1%}, places {[k for (k, m, d), v in zip(ab, lev) if v > .8][:60]}"); show("right side less A", to16(np.concatenate(rest)))
show("reading B, right side", to16(np.load(W + "tapeB.npy"))); show("S (left less right)", to16(np.array(A[:, 0], float) - np.array(A[:, 1], float)))
v = np.load(W + "voice_clean.npy").astype(float); lv = np.std(v[int(7.2 * N):int(8.6 * N)]); q = np.load(sys.argv[2]).astype(float); q = q / np.std(q[np.abs(q) > .1 * np.abs(q).max()]) * lv; q = np.tile(q, int(np.ceil(len(x16) / len(q))))[:len(x16)]; show("the voice's own passage as posted", to16(np.concatenate([rl.block(Rr, k, 0) for k in range(124, 144)]))); show("the voice's own passage less A", to16(v))
print(f"level of the voice {20 * np.log10(lv / np.std(T)):.1f} dB against A"); c1 = show("CONTROL: reading laid into A at that level", x16 + q); show("CONTROL: at half", x16 + q / 2)
print("MARK, speech in A:", "met" if a0[1] > np.sort(o)[37] and a0[1] > r0[1] else "not met", "; control", "good" if c1[1] >= .3 else "FAILED")
