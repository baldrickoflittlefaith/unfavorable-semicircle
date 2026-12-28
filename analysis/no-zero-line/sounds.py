"""sounds.py: the made sounds of CHECKS.txt. make(kind, number, group, folder) gives (samples, rate of samples, truth). Group "dev" or "gate" sets the random numbers."""
import subprocess, re, glob, pathlib, zlib, numpy as np, scipy.fft as sf
import core
P = pathlib.Path(__file__).resolve().parents[2]
MUSIC = ["one-offs/second-channel/RETIO-80pIrtSdFsU.webm", "one-offs/second-channel/LOVE-y7FTAXLzWzg.webm", "one-offs/ot-channel/LOYAL.webm", "one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", "one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"]


def rng(kind, i, group): return np.random.default_rng(zlib.crc32(f"{group}/{kind}/{i}".encode()))


def through(x, codec, folder, name):
    """saved as Opus (48,000) or AAC (44,100) and read back; x is already at that rate"""
    sr = 48000 if codec == "opus" else 44100; f = f"{folder}/{name}.{'opus' if codec == 'opus' else 'm4a'}"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "pipe:0", "-c:a", "libopus" if codec == "opus" else "aac", "-b:a", "96k", f], input=np.clip(x, -1, 1).astype("<f4").tobytes(), check=True)
    y = core.load(f, 0, sr); pathlib.Path(f).unlink(); return core.undo(y, 1) if codec == "opus" else y, sr


def text(kind, n, g):
    if kind == 0:
        t = re.sub(r"\s+", " ", open("/usr/lib/go/src/testdata/Isaac.Newton-Opticks.txt", errors="replace").read()); a = g.integers(5000, len(t)-n-5000); return t[a:a+n]
    if kind == 1: return "".join(",".join(str(v) for v in g.integers(0, 256, 3))+"\r\n" for _ in range(n//8+9))[:n]
    w = re.findall(r"[a-z]{3,}", " ".join(open(f, errors="replace").read() for f in sorted(glob.glob("/usr/share/vim/vim*/doc/usr_*.txt"))[:20])); a = g.integers(0, len(w)-n//3)
    if kind == 2: return "...".join(w[a:a+n])[:n]
    p = " ".join(x.capitalize() for x in w[a:a+6])[:g.integers(10, 21)]+"\r\n"; return (p*(n//len(p)+1))[:n]


def play(v, r, hard, sr, T=60):
    n = len(v); m = int(sr*T); t = np.arange(m)/sr*r
    if hard: return v[np.minimum(t.astype(int), n-1)]
    F = sf.rfft(v); k = int(n*.475); return sf.irfft(np.r_[F[:k], np.zeros(m//2+1-k)], m)*(m/n)


def make(what, i, group, folder):
    g = rng(what, i, group); name = f"{what}{i}"; codec = ("opus", "aac")[i % 2]; sr = 48000 if codec == "opus" else 44100; m = sr*60
    if what in ("text", "file"):
        r = int(round(40*25**g.random())); vol = g.uniform(.3, 1); hard = (i//4) % 4 == 3
        if what == "text": b = text(i % 4, r*60, g).encode("latin1", "replace")
        else:
            f = ("/usr/bin/bash", "/usr/bin/ffmpeg", "/usr/bin/git", "/usr/bin/tar", "/usr/bin/gawk")[i % 5]; b = open(f, "rb").read(); a = g.integers(len(b)//4, len(b)//2); b = b[a:a+r*60]
        v = (np.frombuffer(b, "u1").astype(float)-128)/128*vol; x = play(v, r, hard, sr); codec = codec if what == "file" else ("opus", "aac")[(i+i//4+i//16) % 2]
        if (48000 if codec == "opus" else 44100) != sr: sr = 48000 if codec == "opus" else 44100; x = play(v, r, hard, sr)
        if codec == "aac": x = x-x.mean()
        return (*through(x, codec, folder, name), f"rate {r}, volume {vol:.2f}, {'hard' if hard else 'smooth'}, {codec}, kind {i % 4 if what == 'text' else 'file'}", r)
    top = 20*25**g.random(); slow = g.uniform(3, 20); kind = i % 5
    if kind in (0, 1, 2):                                            # speech, music, music
        if kind == 0:
            fs = [l.rstrip("\n").split("\t")[4] for l in open(P/"analysis/side-difference/list.tsv")]; fs = [f for f in fs if "BRILL 2" in f or re.search(r"/♐\d{6}-", f)]; x = []
            while sum(map(len, x)) < m/slow+sr: x.append(core.load(P/fs[g.integers(len(fs))], 0, sr))
            x = np.concatenate(x)
        else:
            f = P/MUSIC[g.integers(5)]; x = core.load(f, 0, sr)
        k = int(m/slow); a = g.integers(0, max(1, len(x)-k)); x = x[a:a+k]; F = sf.rfft(x, k); f = np.arange(len(F))*sr/k/slow; x = sf.irfft(np.r_[F, np.zeros(m//2+1-len(F))], m); src = ("speech", "music", "music")[kind]
    elif kind == 3:
        t = np.arange(m)/sr; f0 = g.uniform(3, top/2); x = sum(np.sin(2*np.pi*f0*h*t+g.uniform(0, 7))/h**g.uniform(.3, 1.5) for h in range(1, int(top/f0)+2)); src = "hum"
    else: x = g.normal(size=m); src = "noise"
    F = sf.rfft(x); f = np.arange(len(F))/60; soft = g.random() < .5; F = F*(1/(1+np.exp(np.minimum((f-top)/(top*.03), 60))) if soft else f < top); x = sf.irfft(F, m); x = x/np.abs(x).max()*g.uniform(.2, .95)
    return (*through(x, codec, folder, name), f"{src}, up to {top:.0f} Hz, slowed {slow:.1f}, {codec}", 0)
