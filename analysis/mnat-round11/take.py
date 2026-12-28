"""Takes the pictures and sounds found by games.py out of the sound of LOCUS 2, tests them (marks 2 and 3 in CHECKS.txt) and repeats everything on nine invented ones.
   nice PY -B analysis/mnat-round11/take.py WORKFOLDER OUTFOLDER > analysis/mnat-round11/take.txt"""
import sys, wave; from games import *; from PIL import Image
OUT = sys.argv[2] + "/"; PER = 33832; ICON = [1932456 + PER * k for k in range(16)] + [3482924 + PER * k for k in range(3)]
SET = [(0, 16, 8), (1384, 16, 24), (2256, 32, 8), (4472, 32, 24), (7712, 48, 8), (11464, 48, 24), (18800, 16, 32), (19928, 32, 32), (24192, 48, 32)]; st = lambda w, b: (w * b + 31) // 32 * 4
def joint(h, g, places, n):
    """the byte that fits the heights at all the places best"""
    out = []; A = np.arange(256)
    for o in range(0, n, 4096):
        m = min(4096, n - o); c = 0
        for p in places: q = slice(p + o, p + o + m); c = c + np.minimum((h[q][:, None] - L[(A - g[q][:, None]) & 255]) ** 2, 9)
        out.append(c.argmin(1))
    return np.concatenate(out).astype("u1")
def picture(d, w, ht, b):
    """d: bytes from the head on. Colours, own likeness of neighbouring rows, best other width"""
    q = 40 + (1024 if b == 8 else 0); pal = d[40:1064].reshape(256, 4)[:, 2::-1]; raw = d[q:q + st(w, b) * ht]
    def rows(v): s = st(v, b); r = raw[:len(raw) // s * s].reshape(-1, s); return pal[r[:, :v]] if b == 8 else r[:, :v * b // 8].reshape(len(r), v, -1)[:, :, 2::-1]
    def like(v): a = rows(v).astype("f8").mean(2); x, y = a[:-1].ravel(), a[1:].ravel(); return float(np.corrcoef(x, y)[0, 1]) if x.std() * y.std() > 0 else -1.
    own = like(w); other = max((like(v), v) for v in range(8, 301) if st(v, b) != st(w, b) and len(raw) >= 4 * st(v, b)); a = rows(w)[::-1].astype("f8")
    if b == 32: al = raw.reshape(ht, w, 4)[::-1, :, 3:] / 255.; a = a * al + 128 * (1 - al)
    return a.clip(0, 255).astype("u1"), own, other
def sound(h, g, p, n, c, off):
    """each sample by itself: mean of the possible samples; how often a size occurs is learned from the sound"""
    q = np.arange(p + 44 + off, p + 44 + off + n // (2 * c) * 2 * c); d = np.abs(h[q][:, None] - L[(np.arange(256) - g[q][:, None]) & 255]); K = np.exp(-.5 * (d / .13) ** 2) + .02 * np.exp(-d) + 1e-9; lo, hh = K[::2], K[1::2]; sg = ((np.arange(256) + 128) & 255) - 128.; b = 20.
    for i in range(12): w = hh * np.exp(-np.abs(sg + .5) / b); e = (w @ sg) / w.sum(1); b = max(.3, float(((w @ np.abs(sg + .5)) / w.sum(1)).mean()))
    x = (e * 256 + (lo @ np.arange(256.)) / lo.sum(1)).reshape(-1, c); return float(np.mean([np.corrcoef(x[:-1, k], x[1:, k])[0, 1] for k in range(c)])), x
if __name__ == "__main__":
    big = Image.new("RGB", (3 * 400 + 40, 400 + 230 * 2), (128,) * 3); ok = 0; tot = 0
    for name, pl in (("round emblem, 17 copies together", ICON[:17]), ("round emblem, one copy", ICON[:1]), ("three-cornered emblem, one copy", ICON[17:18]), ("arched emblem, one copy", ICON[18:])):
        d = joint(hi, neg, pl, PER)
        for o, w, b in SET:
            a, own, oth = picture(d[o:], w, w, b)
            if w >= 32: good = own > oth[0]; tot += good * 0 + 1; ok += good; print(f"{name}: {w} x {w}, {b} bits: likeness of rows {own:.3f}, best other width {oth[1]} {oth[0]:.3f} {'recovered' if good else 'FAILS'}")
            if (w, b) == (48, 32) and "one copy, " not in name and name != "round emblem, one copy": k = 0 if "17" in name else 1 if "three" in name else 2; big.paste(Image.fromarray(a).resize((384, 384), 0), (10 + 410 * k, 8))
    for k, p in enumerate((3453436, 3468180)):
        a, own, oth = picture(joint(hi, neg, [p], 14740), 140, 35, 24); good = own > oth[0]; tot += 1; ok += good; print(f"arrows {k + 1}: 140 x 35, 24 bits: {own:.3f}, best other width {oth[1]} {oth[0]:.3f} {'recovered' if good else 'FAILS'}"); big.paste(Image.fromarray(a).resize((840, 210), 0), (200, 400 + 228 * k))
    print("PICTURES RECOVERED (mark 3):", ok, "of", tot); big.save(sys.argv[1] + "/locus2-only.png")
    f = [near(hi[p + 24232:p + 33448], neg[p + 24232:p + 33448]).astype("f8") for p in ICON]; print("likeness of the first emblem's 48 x 48 bytes with the other 18 copies:", [round(float(np.corrcoef(f[0], q)[0, 1]), 2) for q in f[1:]])
    z = []
    for p, c, n in ((3212972, 2, 9091), (3222192, 2, 110940), (3333296, 1, 68087)):
        r, x = sound(hi, neg, p, n, c, 0); r1, _ = sound(hi, neg, p, n, c, 1); print(f"sound at {p}: {len(x) / 48000:.3f} s, {c} channel(s); neighbours {r:.3f}, one byte off {r1:.3f} {'recovered' if r >= .5 and r >= 3 * r1 else 'FAILS'}; left and right {np.corrcoef(x.T)[0, 1] if c == 2 else 0:.3f}"); z += [np.repeat(x, 2, 1) if c == 1 else x, np.zeros((24000, 2))]
    z = np.concatenate(z); z = z / np.abs(z).max() * 30000; w = wave.open(sys.argv[1] + "/three.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(z.astype("<i2").tobytes()); w.close()
    # nine invented ones, laid into the backwards bytes
    R = np.random.default_rng(11); t = slice(1940000, 2400000); e = hi[t][(neg[t] == 0) & (np.abs(hi[t] + 21.5) < 2.5)] + 21.5; e = np.concatenate([e, R.uniform(-3, 3, len(e) // 100)]); BH, BN = hi[::-1].copy(), neg[::-1].copy(); at = 300000; done = 0
    def put(b):
        global at
        b = np.frombuffer(b, "u1").astype(int); g = (R.random(len(b)) < neg.mean()).astype(int); BH[at:at + len(b)] = L[(b - g) & 255] + R.choice(e, len(b)); BN[at:at + len(b)] = g; at += len(b) + 50000; return at - len(b) - 50000
    soft = lambda h, w: (lambda q: ((q - q.min()) / np.ptp(q) * 255))(np.real(np.fft.ifft2(np.fft.fft2(R.normal(size=(h, w))) / (1e-3 + np.hypot(*np.meshgrid(np.fft.fftfreq(h), np.fft.fftfreq(w), indexing="ij"))) ** 1.5)))
    pics = []
    for w, ht, b in ((48, 48, 32), (48, 48, 24), (48, 48, 8), (32, 32, 24), (140, 35, 24), (64, 64, 8)):
        hd = struct.pack("<IiiHHIIiiII", 40, w, ht, 1, b, 0, st(w, b) * ht, 0, 0, 0, 0)
        if b == 8: body = np.repeat(np.arange(256), 4).astype("u1"); body[3::4] = 0; px = np.zeros((ht, st(w, 8)), "u1"); px[:, :w] = soft(ht, w); body = body.tobytes() + px.tobytes()
        else: px = np.zeros((ht, st(w, b)), "u1"); px[:, :w * b // 8] = np.stack([soft(ht, w) for _ in range(b // 8)], 2).reshape(ht, -1); body = px.tobytes()
        pics.append((put(hd + body), w, ht, b))
    snd = []
    for c, n in ((2, 48000), (1, 24000), (2, 9000)):
        x = R.normal(size=(n + 200, c)); x = np.stack([np.convolve(x[:, k], np.hanning(9), "same") for k in range(c)], 1)[:n] * np.linspace(1, .1, n)[:, None]; x = (x / x.std() * 600).astype("<i2").tobytes(); snd.append((put(b"RIFF" + struct.pack("<I", len(x) + 36) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, c, 48000, 96000 * c, 2 * c, 16) + b"data" + struct.pack("<I", len(x)) + x), c, len(x)))
    HP = {b: {q[0] for q in lay(BH, BN, head(b)) if q[2] <= 3} for b in (8, 24, 32)}; HS = {q["place"]: q for q in sounds(BH, BN, 0)}
    for p, w, ht, b in pics: a, own, oth = picture(joint(BH, BN, [p], 40 + 1024 + st(w, b) * ht), w, ht, b); good = p in HP[b] and own > oth[0]; done += good; print(f"invented picture {w} x {ht}, {b} bits: head {'found' if p in HP[b] else 'MISSED'}, rows {own:.3f}, other {oth[0]:.3f}")
    for p, c, n in snd: r, _ = sound(BH, BN, p, n, c, 0); r1, _ = sound(BH, BN, p, n, c, 1); good = p in HS and HS[p]["rate"] == 48000 and r >= .5 and r >= 3 * r1; done += good; print(f"invented sound {c} channel(s): head {'found' if p in HS else 'MISSED'}, neighbours {r:.3f}, one byte off {r1:.3f}")
    print("INVENTED ONES FOUND AND RECOVERED:", done, "of 9 | heads in the backwards bytes that are not planted:", sum(len(v - {q[0] for q in pics}) for v in HP.values()), "pictures,", len(HS) - sum(p in HS for p, _, _ in snd), "sounds")
