"""whole.py BYTES FILE [W STEP VIDEOS]: every piece of W values of every BRINE sound against FILE at every place, on the graphics card. Likeness after slow changes (101 values) are taken off. Control: FILE with its bytes reversed. Saves nothing; prints one line a video, and with OUT the table.
Run with python -I and an absolute path; the file is read as bytes."""
import sys, os, collections, numpy as np, torch; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lay import flat
D, f = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 and __name__ == "__main__" else 256 if __name__ != "__main__" else 4096; ST = int(sys.argv[4]) if len(sys.argv) > 4 and __name__ == "__main__" else W; V = [int(x) for x in sys.argv[5].split(",")] if __name__ == "__main__" and len(sys.argv) > 5 and sys.argv[5] != "all" else [n for n in range(16) if n != 14]; OUT = sys.argv[6] if len(sys.argv) > 6 else None
dev = "cuda"; N = 1 << 20; torch.cuda.set_per_process_memory_fraction(.35)
def search(q, x):
    """q (m, W), x (n): best likeness and place of each"""
    m = len(q); q = q/q.norm(dim=1, keepdim=True).clamp(min=1e-6); b = torch.zeros(m, device=dev)-1; p = torch.zeros(m, dtype=torch.long, device=dev); c = torch.cat([torch.zeros(1, device=dev, dtype=torch.double), (x.double()**2).cumsum(0)]); H = N-W
    for a in range(0, max(1, len(x)-W+1), H):
        s = x[a:a+N]; X = torch.fft.rfft(s, N); k = min(H, len(x)-W+1-a); sd = (c[a+W:a+W+k]-c[a:a+k]).clamp(min=W*25.).sqrt().float()
        for i in range(0, m, 64):
            r = torch.fft.irfft(torch.fft.rfft(q[i:i+64], N).conj()*X, N)[:, :k]/sd; v, j = r.max(1); g = v > b[i:i+64]; b[i:i+64] = torch.where(g, v, b[i:i+64]); p[i:i+64] = torch.where(g, j+a, p[i:i+64])
    return b.cpu().numpy(), p.cpu().numpy()
if __name__ == "__main__":
    raw = np.fromfile(f, np.uint8); x = torch.tensor(flat(raw), device=dev); y = x.flip(0).clone(); al = []; print(os.path.basename(f), len(raw), "bytes, pieces of", W, "every", ST)
    for n in V:
        u = flat(np.clip(np.load(f"{D}/{n}.npy")[:900000], -20, 275)); A = np.arange(0, len(u)-W+1, ST); q = torch.tensor(np.stack([u[a:a+W] for a in A]), device=dev); v, p = search(q, x); w, _ = search(q, y); L = collections.Counter((p-A)[v >= .8].tolist()).most_common(3); al.append(np.c_[np.full(len(A), n), A, v, p, w])
        print(f"BRINE {n:2d}: {np.mean(v >= .8)*100:5.1f}% of {len(A)} pieces at 0.8 or more; middle {np.median(v):.2f}, reversed file {np.median(w):.2f}, highest there {w.max():.2f}; lines (place in file less place in video, pieces):", L, flush=True)
    if OUT: np.save(OUT, np.concatenate(al))
