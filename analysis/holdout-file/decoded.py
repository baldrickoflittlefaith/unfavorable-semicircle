"""decoded.py BYTES.npz KEY.npy LIST OUT.tsv [control] : the numbers read from the pieces, as sound at 44,100, against every soundtrack at normal speed (graphics card, under 2 GB)."""
import sys, subprocess, pathlib, numpy as np, torch
P = pathlib.Path(__file__).resolve().parents[2]; torch.cuda.set_per_process_memory_fraction(.12); dev = "cuda"; B = np.load(sys.argv[1])["b"]; key = np.load(sys.argv[2], allow_pickle=True).item(); N = 1 << 21; T = 1240; X = []; nm = []
for g in sorted(key):
    b = B[g][:4996].reshape(-1, 4); s = b > 128; ag = [np.mean(s[:, a] == s[:, a+1]) if a < 3 else np.mean(s[:-1, 3] == s[1:, 0]) for a in range(4)]; fl = [np.mean(s[1:, a] != s[:-1, a]) for a in range(4)]; Q = [a for a in range(4) if ag[a] > .99 and fl[a] > .3]
    if key[g] not in "abcdefghiklmnopqrstu": continue
    st = [(Q[0]+2) % 4] if len(Q) == 1 else [] if len(sys.argv) > 5 else [0, 2] if key[g] in "ts" else [1, 3]
    for a in st: c = B[g][a:a+4*T]; x = c[::4]-256.*(c[1::4] > 128) if len(c[1::4]) == T else None; x = x-x.mean(); X.append(x/np.sqrt((x**2).sum())); nm.append(key[g]+str(a))
X = np.array(X); F = []; print(len(X), nm)
for t in np.concatenate([X, X[:, ::-1]]): b = torch.zeros(N, device=dev); b[:T] = torch.tensor(t.astype("f4").copy(), device=dev); F.append(torch.fft.rfft(b).conj())
F = torch.stack(F); K = len(X)
def scan(y, S, base):
    n = len(y); b = np.zeros(N, "f4"); b[:n] = y; c2 = np.concatenate([[0], np.cumsum(y.astype(float)**2)]); m = n-T
    if m <= 0: return
    e = torch.tensor(np.sqrt(np.maximum(c2[T:T+m]-c2[:m], 0)).astype("f4"), device=dev)+3e-3; s = torch.fft.rfft(torch.tensor(b, device=dev))
    for k in range(0, 2*K, 8): c = (torch.fft.irfft(s*F[k:k+8], N)[:, :m]/e).abs(); v, i = c.max(1); v, i = v.cpu().numpy(), i.cpu().numpy(); u = v > S[0][k:k+8]; S[0][k:k+8][u] = v[u]; S[1][k:k+8][u] = (base+i[u])/44100
def run(cmd, ch):
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); S = [[np.zeros(2*K), np.zeros(2*K)] for _ in range(ch)]; tail = np.zeros((0, ch), "f4"); base = 0
    while True:
        b = p.stdout.read((N-len(tail))*4*ch); a = np.concatenate([tail, np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)])
        for c in range(ch):
            if len(a) > T and np.abs(a[:, c]).max() > 1e-4: scan(a[:, c], S[c], base)
        if len(b) == 0 or len(a) < N: return S
        base += len(a)-T; tail = a[-T:].copy()
if __name__ == "__main__":
    if len(sys.argv) > 5: S = run(["cat", sys.argv[5]], 1)[0]; print("CONTROL (ours): highest of each piece", np.round(S[0][:K], 2), "\nbackwards", np.round(S[0][K:].max(), 2)); sys.exit()
    out = open(sys.argv[4], "a"); done = {l.split("\t")[0] for l in open(sys.argv[4])}
    for l in open(P/sys.argv[3]):
        q = l.rstrip("\n").split("\t"); i, ch, f = q[0], min(int(q[2]), 2), q[-1]
        if i in done: continue
        for c, S in enumerate(run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", "44100", "-f", "f32le", "-"], ch)):
            v = S[0][:K]; bw = S[0][K:].max(); h = [f"{nm[k]}@{S[1][k]:.4f}:{v[k]:.2f}" for k in np.argsort(-v) if v[k] > .35 and v[k] > 1.5*bw]; out.write("%s\t%d\t%s\t%.3f\t%.3f\t%s\t%s\n" % (i, c, nm[int(v.argmax())], v.max(), bw, " ".join(h), f.split("/")[-1][:60]))
        out.flush()
