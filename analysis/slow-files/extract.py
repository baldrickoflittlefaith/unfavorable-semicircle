"""extract.py OUT LIST [name part ...]: pieces of each soundtrack at 16,000 samples a second, OUT/ID.npy (sides, pieces, 2^19) as 16-bit, and OUT/ID.txt.
Up to 32 pieces with sound (peak over 0.001), spread evenly: when 32 are full every second one is dropped and the stride doubles."""
import sys, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); N = 1 << 19; FS = 16000
for l in open(P/sys.argv[2]):
    i, d, ch, _, f = l.rstrip("\n").split("\t"); ch = int(ch)
    if (sys.argv[3:] and not any(s in f for s in sys.argv[3:])) or (O/(i+".npy")).exists(): continue
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(FS), "-f", "s16le", "-"], stdout=subprocess.PIPE)
    keep, stride, n, total = [], 1, 0, 0
    while True:
        b = q.stdout.read(N*ch*2)
        if not b: break
        a = np.frombuffer(b[:len(b)//(2*ch)*2*ch], "<i2").reshape(-1, ch).T; total += a.shape[1]
        if np.abs(a.astype(int)).max() < 33: continue
        if a.shape[1] < N:
            if keep and a.shape[1] < N//4: continue
            a = np.pad(a, ((0, 0), (0, N-a.shape[1])))
        if n % stride == 0: keep.append((total, a.copy()))
        n += 1
        if len(keep) == 32: keep = keep[::2]; stride *= 2
    q.stdout.close(); q.wait()
    s = [k for k in range(ch)] if keep else []
    np.save(O/(i+".npy"), np.stack([a for _, a in keep], 1) if keep else np.zeros((ch, 0, 0), "i2"))
    (O/(i+".txt")).write_text(f"{total/FS:.1f}\t{n}\t{len(keep)}\t{f}\n"); print(i, f"{total/FS:.0f} s, {n} pieces with sound, {len(keep)} kept", f.split("/")[-1], flush=True)
