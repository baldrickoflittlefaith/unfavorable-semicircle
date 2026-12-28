"""controls.py WORK: makes OUR OWN test sounds (none is part of the series). Tables: real files of this computer (paths are not kept, only kinds) and tables made by a rule. Rivals: hum, loop, rhythm, chord, modem.
Names: t_* hold a table (truth in truth.tsv: seconds from, to, bytes a row, clock), r_* are rivals."""
import sys, os, glob, subprocess, struct, numpy as np, pathlib
W = pathlib.Path(sys.argv[1]); (W/"ours").mkdir(parents=True, exist_ok=True); FS = 48000; rng = np.random.default_rng(20261224); truth = open(W/"truth.tsv", "w")
def play(b, clock, start=0.):
    """bytes as unsigned 8-bit heights, joined smoothly"""
    v = (np.frombuffer(bytes(b), "u1").astype(float)-128)/128; n = len(v); from scipy.signal import resample_poly; from fractions import Fraction; f = Fraction(FS/clock).limit_denominator(2000); return resample_poly(v, f.numerator, f.denominator, window=("kaiser", 8.))
def save(name, x, kind="opus"):
    x = np.clip(x*.5, -1, 1); q = (x*32767).astype("<i2").tobytes(); a = ["-c:a", "libopus", "-b:a", "96k"] if kind == "opus" else ["-c:a", "aac", "-b:a", "128k"]
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "s16le", "-ar", str(FS), "-ac", "1", "-i", "-", "-ac", "2"]+a+[str(W/"ours"/(name+(".webm" if kind == "opus" else ".m4a")))], input=q, check=True)
def table(name, body, a, b, row, clock, around=40.):
    """the file from around seconds before byte a to around seconds after byte b"""
    p, e = max(0, a-int(around*clock)), min(len(body), b+int(around*clock)); truth.write(f"{name}\t{(a-p)/clock:.3f}\t{(b-p)/clock:.3f}\t{row}\t{clock}\n"); return play(body[p:e], clock)
def pe(f):
    d = open(f, "rb").read(); o = struct.unpack_from("<I", d, 60)[0]; n, = struct.unpack_from("<H", d, o+6); s, = struct.unpack_from("<H", d, o+20); return d, {d[k:k+8].rstrip(b"\0").decode("latin1"): struct.unpack_from("<IIII", d, k+8) for k in range(o+24+s, o+24+s+40*n, 40)}
def elf(f):
    d = open(f, "rb").read(); so, = struct.unpack_from("<Q", d, 40); es, n, x = struct.unpack_from("<HHH", d, 58); S = [struct.unpack_from("<IIQQQQIIQQ", d, so+k*es) for k in range(n)]; st = S[x][4]; return d, {d[st+s[0]:d.index(b"\0", st+s[0])].decode(): (s[4], s[5]) for s in S}
def exports(n, off=60000):
    """OURS, by the rule of an Unreal package: 68 bytes, offset = last offset + last size"""
    o = b""
    for i in range(n): z = int(rng.lognormal(6.5, 1.2))+40; o += struct.pack("<iiiiiIIiiIIIIIIII", -int(rng.integers(1, 40)), 0, int(rng.integers(0, n)), int(rng.integers(0, 900)), int(rng.integers(0, 3)), 0x70004, 0, z, off, 0, 0, 0, 0, 0, 0, 0, 0)[:68]; off += z
    return o
if __name__ == "__main__":
    big = lambda pat: sorted((f for f in glob.glob(pat) if os.path.getsize(f) > 1 << 20), key=os.path.getsize)[0]
    d, s = pe(big("/usr/lib/nvidia/wine/*.dll")); z = s[".pdata"]; n = min(z[0], 24000)
    for c in (180, 5000, 44100): table_x = table(f"t_functions_{c}", d, z[3], z[3]+n, 12, c); save(f"t_functions_{c}", table_x)
    d, s = elf("/usr/lib/libsqlite3.so.0"); a, m = s[".rela.dyn"]; m = min(m, 24000)
    for c in (360, 2400): save(f"t_relocations_{c}", table(f"t_relocations_{c}", d, a, a+m, 24, c), "aac")
    a, m = s[".dynsym"]; m = min(m, 24*400); save("t_symbols_1500", table("t_symbols_1500", d, a, a+m, 24, 1500))
    d = open("/usr/share/nvim/runtime/neovim.ico", "rb").read(); k = max(range(struct.unpack_from("<H", d, 4)[0]), key=lambda k: struct.unpack_from("<I", d, 6+16*k+8)[0]); w = d[6+16*k] or 256; l, o = struct.unpack_from("<II", d, 6+16*k+8); png = d[o:o+4] == b"\x89PNG"; print("icon", w, "png" if png else "plain", l)
    if not png:
        for c in (1500, 5000): save(f"t_icon_{c}", table(f"t_icon_{c}", d, o+40, o+l, w*4, c))
    noise = lambda n: rng.integers(0, 256, n, dtype="u1").tobytes()
    for c, kd in ((180, "opus"), (2400, "opus"), (5000, "aac"), (22050, "opus")):
        t = exports(300); body = noise(int(20*c))+t+noise(int(20*c)); save(f"t_exports_{c}", table(f"t_exports_{c}", body, 20*c, 20*c+len(t), 68, c), kd)
    # how short and how faint: rows of 68 and 12 bytes in another file, beside a second file or music at the given level
    d, s = pe(big("/usr/lib/nvidia/wine/*.dll")); z = s[".pdata"]; mus = subprocess.run(["ffmpeg", "-v", "error", "-ss", "30", "-t", "60", "-i", sorted(glob.glob("one-offs/second-channel/*REDLOC-*"))[0], "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True).stdout; mus = np.frombuffer(mus, "<f4").astype(float)
    for row, clock, get in ((68, 2400, exports), (12, 5000, lambda n: d[z[3]+1200:z[3]+1200+12*n])):
        for N in (12, 25, 50, 100, 200, 600):
            for db in (99, 0, -6, -12, -18):
                for mk in (("file",) if db == 99 else ("file", "music")):
                    t = get(N); body = noise(int(8*clock))+t+noise(int(8*clock)); x = play(body, clock); 
                    if db != 99: y = play(noise(int(len(x)/FS*2500)+10), 2500)[:len(x)] if mk == "file" else np.resize(mus, len(x)); y = np.pad(y, (0, len(x)-len(y))); x = x+y*(x.std()/y.std())*10**(-db/20); x /= np.abs(x).max()
                    nm = f"s_{row}_{N}_{'alone' if db == 99 else mk+str(db)}"; truth.write(f"{nm}\t8\t{8+N*row/clock:.3f}\t{row}\t{clock}\n"); save(nm, x)
    # rivals
    t = np.arange(FS*60)/FS; wn = lambda n=len(t): rng.normal(size=n); saw = lambda f: 2*((t*f) % 1)-1
    save("r_hum_sharp", saw(50)*.5+wn()*.1); save("r_hum_faint", saw(60)*.1+wn()*.2); save("r_hum_wavering", 2*((50*t+.3*np.sin(2*np.pi*.2*t)) % 1)*.5-.5+wn()*.1); save("r_chord", sum(np.sin(2*np.pi*f*t) for f in (110, 220, 275, 330, 440))/5+wn()*.02)
    for ms in (3, 28.333, 200, 1000):
        L = int(FS*ms/1000); b = wn(L)*.3; save(f"r_loop_{ms}", np.resize(b, len(t))); save(f"r_loop_{ms}_with_noise", np.resize(b, len(t))+wn()*.2)
    for bpm in (90, 140): 
        L = int(FS*60/bpm/2); x = np.zeros(len(t)); e = np.exp(-np.arange(L)/FS*30); 
        for k in range(len(t)//L): x[k*L:(k+1)*L] = e*(wn(L)*.3 if k % 2 else np.sin(2*np.pi*70*np.arange(L)/FS)*.9)*rng.uniform(.8, 1)
        save(f"r_rhythm_{bpm}", x); save(f"r_rhythm_{bpm}_music", x+np.resize(mus, len(t))*.3)
    fsk = lambda bits, bd, f0, f1: np.cos(2*np.pi*np.cumsum(np.where(np.asarray(bits)[np.minimum((t*bd).astype(int), len(bits)-1)], f1, f0))/FS)*.5
    save("r_modem_flags_300", fsk(np.resize([0, 1, 1, 1, 1, 1, 1, 0], 20000), 300, 1650, 1850)); save("r_modem_data_300", fsk(rng.integers(0, 2, 20000), 300, 980, 1180)); save("r_modem_data_1200", fsk(rng.integers(0, 2, 80000), 1200, 1300, 2100))
    sy = np.exp(1j*np.pi/2*np.cumsum(rng.integers(0, 4, 40000))); i = np.minimum((t*600).astype(int), len(sy)-1); save("r_modem_phase_600", (sy[i]*np.exp(2j*np.pi*1200*t)).real*.5); sy = np.exp(1j*np.pi/2*np.cumsum(np.resize([1, 3], 40000))); save("r_modem_training_600", (sy[i]*np.exp(2j*np.pi*1200*t)).real*.5)
    x = np.zeros(len(t)); d2 = rng.integers(0, 2, 40000)*2-1.; f = t*600; k = f.astype(int); x = d2[np.minimum(k, 39999)]*np.sin(np.pi*(f-k)); save("r_line_code_600", x*.5)
