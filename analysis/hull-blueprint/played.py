"""played.py HEADS URLS WORK : genuine Blueprints of known versions played by ourselves as HULL's first piece is: 20,700 bytes from 1,500 before their first pin, 1,829.725 a second, through the same filter, coded in Opus at 128 kbit/s and back.
Then the version is told as in versions_pieces.py, with every file of the same project left out. Fourth word: only these versions, and 9,000 bytes are enough. Run: PYTHON -B played.py HEADS URLS WORK [434-434,451-451]"""
from common import *; import struct, subprocess, collections
H, U, W = sys.argv[1:4]; own = {l.split()[0]: "/".join(l.split()[1].split("/")[3:5]) for l in open(U)}; rng = np.random.default_rng(5); C = collections.defaultdict(dict); here = os.path.dirname(os.path.abspath(__file__)); V = {"352-385": (352, 385), "401-413": (401, 413), "434-434": (434, 434), "451-451": (451, 451), "482-482": (482, 482)}
for f in sorted(own):
    if not os.path.exists(H+"/"+f): continue
    b = open(H+"/"+f, "rb").read(); i = b.find(b"\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0")-1500
    if b[:4] != b"\xc1\x83\x2a\x9e" or i < 1000 or len(b)-i < (20800 if len(sys.argv) < 5 else 9000): continue
    v = struct.unpack_from("<i", b, 12)[0]; k = next((k for k, (lo, hi) in V.items() if lo <= v <= hi), None)
    if k and (len(sys.argv) < 5 or k in sys.argv[4].split(",")): C[k].setdefault(own[f], (f, i))   # one file of each project
right = n = 0
for k in V:
    for p in rng.permutation(sorted(C[k]))[:4]:
        f, i = C[k][p]; b = np.frombuffer(open(H+"/"+f, "rb").read()[i:i+20760], "u1").astype("f4"); L = int(12.6*FS); t = (torch.arange(L, device=dev, dtype=torch.float64)/FS-.8)*R-.25; j = torch.arange(-40, 41, device=dev); c = torch.floor(t).long(); y = torch.zeros(L, device=dev, dtype=torch.float32); B = torch.tensor(b.copy(), device=dev)
        for q in j.tolist(): u = c+q; ok = (u >= 0) & (u < len(B)); y += torch.where(ok, B[u.clamp(0, len(B)-1)], torch.zeros_like(y))*kern((t-u).float(), .955, 40)
        y = ((y.clamp(0, 255)-128)/128*32767).clamp(-32768, 32767).cpu().numpy().astype("<i2"); w = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "libopus", "-b:a", "128k", "-f", "webm", W+"/played.webm", "-y"], input=y.tobytes()); d = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", W+"/played.webm", "-f", "s16le", "-ar", "44100", "-ac", "1", "-"], capture_output=True).stdout
        z = np.zeros(int(20.4*FS), "i2"); d = np.frombuffer(d, "<i2")[:len(z)]//2; z[:len(d)] = d; np.save(W+"/played.npy", z); open(W+"/skip.txt", "w").write("\n".join(a for a in own if own[a] == p)); o = []
        for v in V: subprocess.run([sys.executable, "-B", here+"/compose.py", W+"/played.npy", H, W+"/played.npz", "256", "128", "A", v], env={**os.environ, "SKIP": W+"/skip.txt"}, check=True, capture_output=True); o.append(float(np.median(np.load(W+"/played.npz")["best"][:max(1, (min(len(b), 20700)-256)//128), 0])))
        g = list(V)[int(np.argmax(o))]; n += 1; right += g == k; print("played %s: middle likeness to 4.3-4.4 / 4.5-4.6 / 4.7 / 4.8 / 4.9-4.10: %s -> %s" % (k, " ".join("%.3f" % a for a in o), g), flush=True)
print("told rightly: %d of %d" % (right, n))
