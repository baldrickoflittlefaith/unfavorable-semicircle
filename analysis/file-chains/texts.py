"""texts.py: stage 2 of CHECKS.txt. The closed list of texts, the heights each byte would have in every way of reading, and the search.
   texts.py list                          prints the texts, the readings and their number
   texts.py own LIST OUT.tsv [name ...]   every soundtrack at its own rate and at 44,100
   texts.py clock JOBS.tsv OUT.tsv [N]    jobs: id, side, rate, channels, file; at most N pieces of a million values (default 16), 4 places in the step
   texts.py noise NOISE.pkl OUT.tsv       season 15's 91 noises at their own rate"""
import sys, io, pathlib, time, hashlib, struct, zlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; w16 = lambda s: s.encode("utf-16le")
def jpeg():
    from PIL import Image; b = io.BytesIO(); Image.new("RGB", (16, 16)).save(b, "JPEG", quality=75); b = b.getvalue(); o = []; i = 2
    while b[i+1] != 0xDA:
        n = struct.unpack(">H", b[i+2:i+4])[0]
        if b[i+1] == 0xC4: o.append(b[i:i+2+n])
        i += 2+n
    return b"".join(o)
def prim(n): o = []; k = 2; \
    exec("while len(o) < n:\n  (o.append(k) if all(k % q for q in o) else None); k += 1", dict(o=o, n=n, k=k)); return o
def rijndael():
    p = q = 1; s = [0]*256
    while True:
        p = p ^ (p << 1 & 255) ^ (0x1B if p & 128 else 0); q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 255; q ^= 9 if q & 128 else 0; r = lambda x, k: (x << k | x >> (8-k)) & 255; s[p] = q ^ r(q, 1) ^ r(q, 2) ^ r(q, 3) ^ r(q, 4) ^ 0x63
        if p == 1: break
    s[0] = 0x63; return bytes(s)
def crc():
    o = []
    for n in range(256):
        c = n
        for _ in range(8): c = 0xEDB88320 ^ c >> 1 if c & 1 else c >> 1
        o.append(c)
    return struct.pack("<256I", *o)
def texts():
    import math; J = jpeg(); T = {
    "DOS stub": b"\x0e\x1f\xba\x0e\x00\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21This program cannot be run in DOS mode.\r\r\n$\0\0\0\0\0\0\0", "DOS sentence": b"This program cannot be run in DOS mode.", "Win32 sentence (Delphi)": b"This program must be run under Win32\r\n$7", "manifest": b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">', "execution level": b'<requestedExecutionLevel level="asInvoker" uiAccess="false"', "runtime library": b"Microsoft Visual C++ Runtime Library", "runtime library, wide": w16("Microsoft Visual C++ Runtime Library"),
    "version block, wide": w16("VS_VERSION_INFO"), "OriginalFilename, wide": w16("OriginalFilename"), "FileDescription, wide": w16("FileDescription"), "months and days": b"JanFebMarAprMayJunJulAugSepOctNovDec", "months, runtime": b"January\0\0\0\0\0February\0\0\0\0March\0\0\0April\0\0\0June\0\0\0\0July"[:52],
    "GPL": b"This program is free software; you can redistribute it and/or modify", "GPL warranty": b"but WITHOUT ANY WARRANTY; without even the implied warranty of", "MIT": b"Permission is hereby granted, free of charge, to any person obtaining a copy", "MIT warranty": b'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR', "BSD": b"Redistribution and use in source and binary forms, with or without", "Apache": b'Licensed under the Apache License, Version 2.0 (the "License");',
    "XHTML": b'<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"', "HTML 4": b'<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"', "meta": b'<meta http-equiv="Content-Type" content="text/html; charset=utf-8"', "XML": b'<?xml version="1.0" encoding="UTF-8"?>', "XML, small": b'<?xml version="1.0" encoding="utf-8"?>', "SVG": b'xmlns="http://www.w3.org/2000/svg"', "XMP": b'id="W5M0MpCehiHzreSzNTczkc9d"?>', "RDF": b'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">', "XMP name": b"http://ns.adobe.com/xap/1.0/\0",
    "sRGB profile": b"Copyright (c) 1998 Hewlett-Packard Company", "sRGB condition": b"Reference Viewing Condition in IEC61966-2.1", "JPEG code tables": J, "JPEG table, brightness": J[J.find(b"\xff\xc4\0\xb5"):][:183], "PNG sRGB gAMA": b"\0\0\0\x01sRGB\0\xae\xce\x1c\xe9\0\0\0\x04gAMA\0\0\xb1\x8f\x0b\xfc\x61\x05\0\0\0\x09pHYs\0\0\x0e\xc3\0\0\x0e\xc3\x01\xc7\x6f\xa8\x64", "PNG end": b"\0\0\0\0IEND\xaeB`\x82"*1,
    "WAV head, two channels": b"WAVEfmt \x10\0\0\0\x01\0\x02\0\x44\xac\0\0\x10\xb1\x02\0\x04\0\x10\0data", "WAV head, one channel": b"WAVEfmt \x10\0\0\0\x01\0\x01\0\x44\xac\0\0\x88\x58\x01\0\x02\0\x10\0data", "MP3 LAME filling": b"LAME3.99.5"+b"U"*40, "PDF object": b"0000000000 65535 f\r\n", "base64 letters": b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", "digits and letters": b"0123456789abcdefghijklmnopqrstuvwxyz", "zlib": b" inflate 1.2.8 Copyright 1995-2013 Mark Adler ", "bytes 0 to 255": bytes(range(256)), "bytes 0 to 255, two bytes": np.arange(256, dtype="<u2").tobytes(), "CRC-32 table": crc(), "AES box": rijndael(),
    "SHA-256 constants": struct.pack("<64I", *[int((k**(1/3) % 1)*2**32) for k in prim(64)]), "MD5 constants": struct.pack("<64I", *[int(abs(math.sin(i+1))*2**32) for i in range(64)]), "zlib lengths": struct.pack("<29I", 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258), "Lorem ipsum": b"Lorem ipsum dolor sit amet, consectetur adipiscing elit", "Lorem ipsum, older": b"Lorem ipsum dolor sit amet, consectetuer adipiscing elit"}
    T = {k: v[:384] for k, v in T.items() if len(v) >= 30 and not k.startswith("WAV head")}
    for r in (8000, 11025, 22050, 32000, 44100, 48000, 96000):
        for c in (1, 2):
            for b in (8, 16, 24): T[f"WAV head {r} Hz, {c} ch, {b} bit"] = b"WAVEfmt "+struct.pack("<IHHIIHH", 16, 1, c, r, r*c*b//8, c*b//8, b)+b"data"
        e = r.bit_length()-1; T[f"AIFF head {r} Hz, 16 bit"] = b"\0\x10"+struct.pack(">HQ", 16383+e, r << (63-e))+b"SSND"
    return T
b256 = np.arange(256)
def alaw(b): a = np.asarray(b, int) ^ 0x55; e = a >> 4 & 7; m = (a & 15) << 4; v = np.where(e == 0, m+8, (m+264) << np.maximum(e-1, 0)); return np.where(a & 128, v, -v)/32768
def ulaw(b): a = ~np.asarray(b, int) & 255; v = (((a & 15) << 3)+132 << (a >> 4 & 7))-132; return np.where(a & 128, -v, v)/32768
def lin(b): return ((np.asarray(b, int)+128) % 256-128)/128      # signed 8 bit
def ulin(b): return (np.asarray(b, int)-128)/128
STEP = [16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552]
IMA = [7, 8, 9, 10, 11, 12, 13, 14]+STEP+[1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767]
def adpcm(b, table, top, hi):
    b = bytes(b); lead = b*(1+80//len(b)); n = [x for c in lead+b for x in ((c >> 4, c & 15) if hi else (c & 15, c >> 4))]; s = i = 0; o = []
    for q in n:
        d = table[i]; e = (d >> 3)+(d if q & 4 else 0)+(d >> 1 if q & 2 else 0)+(d >> 2 if q & 1 else 0); s = max(-top, min(top-1, s-e if q & 8 else s+e)); i = max(0, min(len(table)-1, i+[-1, -1, -1, -1, 2, 4, 6, 8][q & 7])); o.append(s/top)
    return np.array(o[2*len(lead):])
FULL = {"8 bit, signed": lin, "8 bit, unsigned": ulin, "A-law": alaw, "mu-law": ulaw}
for k in (2, 3, 4):
    for p in range(k): FULL[f"{8*k} bit, byte {p+1}"] = lambda b, k=k, p=p: lin(b[p::k])
for p in (0, 1): FULL[f"A-law, two channels {p+1}"] = lambda b, p=p: alaw(b[p::2]); FULL[f"mu-law, two channels {p+1}"] = lambda b, p=p: ulaw(b[p::2])
for h in (1, 0): FULL["VOX "+("high" if h else "low")+" half first"] = lambda b, h=h: adpcm(b, STEP, 2048, h); FULL["IMA "+("high" if h else "low")+" half first"] = lambda b, h=h: adpcm(b, IMA, 32768, h)
# A file opened as 8-bit or telephone sound, saved with 16, 24 or 32 bits, and that file's bytes opened again: the byte that counts stands at every 2nd, 3rd or 4th value. "Opened as unsigned" = top bit turned.
def top(f): return lambda b: (np.round(f(b)*32768).astype(int).clip(-32768, 32767) >> 8) & 255
HALF = {}
for n1, f1 in (("signed", lin), ("unsigned", ulin), ("A-law", alaw), ("mu-law", ulaw)):
    for n2, f2 in (("8 bit", lin), ("A-law", alaw), ("mu-law", ulaw)): HALF[f"opened as {n1}, saved wide, opened as {n2}"] = lambda b, f1=f1, f2=f2, low=0: f2(top(f1)(b)-low & 255)
def fine(w, h, h1, lo, hi):
    """w: the values under a text; h: its heights; h1: the heights where the rounding noise was below 0, so that the high byte is one lower. Each value takes the nearer of the two; six rounds. Returns miss, spread, scale, how many took h1"""
    L = len(h); Q = slow(L, True); u = h.copy()
    for _ in range(6):
        z = u-(u@Q.T)@Q; y = w-(w@Q.T)@Q; a = (y@z)/(z@z+1e-12); a = np.sign(a)*np.clip(abs(a), lo, hi); drift = ((w/a-u)@Q.T)@Q; g = w/a-drift; u = np.where(np.abs(g-h1) < np.abs(g-h), h1, h)
    z = u-(u@Q.T)@Q; return float(np.sqrt(np.mean((w/a-drift-u)**2))*128), float(rest(h, True).std()*128), float(a), int((u == h1).sum())
def slow(L, half):
    """the slow waves left free over a text of L values: an offset and every cosine under 0.03 of the clock (LOCUS lost all under 0.032); orthonormal"""
    k = 1+int(2*L*(2 if half else 1)*.03); a = np.cos(np.pi*(np.arange(L)[None]+.5)*np.arange(k)[:, None]/L); return a/np.sqrt((a*a).sum(1, keepdims=True))
def rest(h, half): Q = slow(len(h), half); return h-(h@Q.T)@Q
def arr(t): return np.frombuffer(t, np.uint8).copy()
def bank():
    """every (group, text, reading, heights); group full or half. Signed and unsigned heights that differ only by an offset are kept once; the sign is free too; at least 24 values and a spread of 8 units, since nothing else can be a HIT; WAV heads only as bytes of the sound itself."""
    o = []
    for k, t in texts().items():
        for G, R in (("full", FULL), ("half", HALF)):
            seen = []
            for r, f in R.items():
                h = f(arr(t))[:256]
                if len(h) < 24: continue
                z = rest(h, G == "half")
                if len(z) < 24 or z.std()*128 < 8 or (G == "half" and "WAV head" in k) or any(len(s) == len(z) and (np.allclose(s, z, atol=2e-3) or np.allclose(-s, z, atol=2e-3)) for s in seen): continue
                seen.append(z); o.append((G, k, r, z))
    return o
def mixed(t, g): b = arr(t); q = b != 0; b[q] = g.permutation(b[q]); return b
def setup():
    global torch, dev; import torch as T; torch = T; dev = "cuda"; torch.cuda.set_per_process_memory_fraction(.25)
FIRST = "first" in sys.argv; NAMES = [a for a in sys.argv[4:] if a != "first"]      # first: only the first million values, own sample rate, no difference of the sides
STRIDES = (2,) if len(sys.argv) > 1 and sys.argv[1] in ("own", "clock") else (2, 3, 4)
class Search:
    N = 1 << 20
    def __init__(self):
        self.B = {g: [x for x in bank() if x[0] == g] for g in ("full", "half")}; self.K = {}; self.H = {}; self.n = {}; self.hh = {}
        for L in self.B.values(): L.sort(key=lambda x: len(x[3]))
        for g, L in self.B.items(): self.H[g], self.n[g], self.hh[g] = self.pad([x[3] for x in L])
    def pad(self, L, N=None):
        a = np.zeros((len(L), 256), "f4")
        for i, z in enumerate(L): a[i, :len(z)] = z
        return torch.tensor(a, device=dev), torch.tensor([len(z) for z in L], device=dev), torch.tensor([float(z@z) for z in L], device=dev, dtype=torch.float32)
    def run(self, y, H, n, hh, lo, hi, half):
        """y: one series on the card. For every template: smallest miss, its place, the scale there, and the smallest miss more than 300 values away"""
        m = len(y); B = 1 << 16 if m > 40000 else 1 << 13; hop = B-256; nb = max(1, int(np.ceil((m-24)/hop))); Yb = torch.nn.functional.pad(y, (0, nb*hop+256-m)).unfold(0, B, hop); mu = Yb.mean(1, keepdim=True); Yb = Yb-mu; F = torch.fft.rfft(Yb); z0 = torch.zeros(nb, 1, device=dev, dtype=torch.float64); c2 = torch.cat([z0, torch.cumsum(Yb.double()**2, 1)], 1); out = torch.full((len(H), 4), 1e9, device=dev); bs = max(1, (1 << 24)//(nb*B))
        for L in torch.unique(n).tolist():
            J = torch.nonzero(n == L)[:, 0]
            if L > m: continue
            S = (c2[:, L:]-c2[:, :-L]).float()[:, :hop]
            if (L, half, B) not in self.K: self.K[L, half, B] = torch.conj(torch.fft.rfft(torch.tensor(slow(L, half), device=dev, dtype=torch.float32), B))
            q = self.K[L, half, B]; w = max(1, (1 << 24)//(nb*B))
            for s in range(0, len(q), w): S = S-(torch.fft.irfft(F[None]*q[s:s+w, None], B)[:, :, :hop]**2).sum(0)
            S = S.clamp(min=0); start = torch.arange(nb, device=dev)[:, None]*hop+torch.arange(hop, device=dev)[None]; S = torch.where(start <= m-L, S, torch.full_like(S, 1e12))
            key = (id(H), L, B); TT = self.K[key] if key in self.K else torch.conj(torch.fft.rfft(H[J], B))
            if any(H is x for x in self.H.values()): self.K[key] = TT
            for s in range(0, len(J), bs):
                j = J[s:s+bs]; e = hh[j][:, None, None]; T = TT[s:s+bs]; c = torch.fft.irfft(F[None]*T[:, None], B)[:, :, :hop]/e; a = c.abs().clamp(lo, hi); d = ((S[None]/e-2*a*c.abs())/(a*a)+1).clamp(min=0).flatten(1); v, p = d.min(1); near = (torch.arange(d.shape[1], device=dev)[None]-p[:, None]).abs() <= 300; cc = c.flatten(1).gather(1, p[:, None])[:, 0]; far = d.masked_fill(near, 1e12).min(1).values; q = torch.sqrt(hh[j]/L)*128; out[j] = torch.stack([torch.sqrt(v)*q, p.float(), cc, torch.sqrt(far)*q], 1)
        return out.cpu().numpy()
    def series(self, v):
        """the ways of taking the values: name, group, series, place of its first value, step"""
        yield "full", "every value", v
        for k in STRIDES:
            for p in range(k): yield "half", f"every {k}. value from {p+1}", v[p::k]
    def values(self, v, note, out, tally):
        """v: numpy series of values. Writes every reading whose miss is at most half of the text's own spread, with 20 mixtures; keeps the best ratio in tally"""
        if len(v) < 300 or v.std() < 2e-4: return
        x = torch.tensor(np.asarray(v, "f4"), device=dev); lo = max(.5*float(np.quantile(np.abs(v), .999)), .01); hi = 1.6; lo = min(lo, 1.5)
        for g, nm, u in self.series(x):
            for back in (0, 1):
                y = torch.flip(u, [0]) if back else u
                R = self.run(y, self.H[g], self.n[g], self.hh[g], lo, hi, g == "half"); sp = np.sqrt(self.hh[g].cpu().numpy()/self.n[g].cpu().numpy())*128; q = R[:, 0]/sp; tally["n"] = tally.get("n", 0)+len(q)
                i = int(q.argmin())
                if q[i] < tally.get("best", (9,))[0]: tally["best"] = (float(q[i]), self.B[g][i][1], self.B[g][i][2], nm, "backwards" if back else "forwards", note)
                yn = None
                for i in np.flatnonzero(q <= (.45 if g == "half" else .25)):
                    _, k, r, z = self.B[g][i]; f = (FULL if g == "full" else HALF)[r]; p = int(R[i, 1]); L = len(z); miss, spr, sc = float(R[i, 0]), float(sp[i]), float(R[i, 2]); low = 0
                    if g == "half":
                        if yn is None: yn = y.cpu().numpy().astype("f8")
                        h = arr(texts()[k]); h, h1 = f(h)[:256], f(h, low=1)[:256]
                        miss, spr, sc, low = fine(yn[p:p+L], h, h1, lo, hi)
                    if miss > .25*spr: continue
                    rg = np.random.default_rng(1); mx = [mixed(texts()[k], rg) for _ in range(20)]; M = [rest(f(m)[:256], g == "half") for m in mx]; o = self.run(y, *self.pad(M), lo, hi, g == "half"); om = o[:, 0]
                    if g == "half": om = np.array([fine(yn[int(e[1]):int(e[1])+L], f(m)[:256], f(m, low=1)[:256], lo, hi)[0] for e, m in zip(o, mx)])
                    p0 = len(y)-1-p if back else p; ra = miss/spr; hit = ra <= (.1 if any(w in k for w in SMOOTH) else .2) and miss <= .5*om.min() and om.min() >= .5*spr
                    out.write("\t".join([note, nm, "backwards" if back else "forwards", k, r+(f" ({low} one lower)" if low else ""), str(L), str(p0), "%.2f" % miss, "%.2f" % spr, "%.3f" % ra, "%.3f" % sc, "%.2f" % R[i, 3], "%.2f" % om.min(), "%.2f" % np.median(om), "HIT" if hit else ""])+"\n"); out.flush()
SMOOTH = ("0 to 255", "zlib lengths", "digits and", "base64", "LAME")      # ramps and steps, which ordinary waves also have
HEAD = "id\tside\trate\tplace in step\tstart\tseries\tdirection\ttext\treading\tvalues\tat value\tmiss\tspread\tmiss/spread\tscale\tnext best miss\tmixtures smallest\tmixtures middle\tresult\n"
def at(x, r, sr, d, D=8):
    """values at rate r, place d of D, from a wave at sr: 8 times oversampled, straight lines between"""
    import scipy.fft as sf; n = len(x); up = sf.irfft(sf.rfft(x), n*8)*8; q = (np.arange(int((n-4)*r/sr))+d/D)*sr/r*8; i = q.astype(int); i = np.minimum(i, len(up)-2); w = q-i; return up[i]*(1-w)+up[i+1]*w
if __name__ == "__main__":
    if sys.argv[1] == "list":
        B = bank()
        for k, t in texts().items(): print(f"{k:28s}{len(t):4d} bytes, {sum(b[1] == k for b in B):3d} readings  {t[:60]!r}")
        print(len(texts()), "texts;", len(FULL), "+", len(HALF), "readings;", len(B), "pairs that can be a HIT; full", sum(b[0] == "full" for b in B), "half", sum(b[0] == "half" for b in B)); sys.exit()
    setup(); sys.path.insert(0, str(pathlib.Path(__file__).parent)); S = Search(); outp = pathlib.Path(sys.argv[3]); tl = open(str(outp)[:-4]+"_best.tsv", "a"); done = {l.split("\t")[0]+l.split("\t")[1]+l.split("\t")[2] for l in open(str(outp)[:-4]+"_best.tsv")}; new = not outp.exists(); o = open(outp, "a")
    if new: o.write(HEAD)
    import clock as C
    def close(i, s, r, tally, name, t0): b = tally.get("best"); tl.write("\t".join([i, s, str(r), str(tally.get("n", 0))]+(["%.3f" % b[0]]+list(b[1:5])+[b[5].split("\t", 3)[-1].replace("\t", " ")] if b else ["silent or short"]+[""]*5)+[name])+"\n"); tl.flush(); print(i, s, r, name, tally.get("n"), b and b[:2], "%.0f s" % (time.time()-t0), flush=True)
    if sys.argv[1] == "noise":
        import pickle
        for k, d in pickle.load(open(sys.argv[2], "rb")).items():
            a = np.asarray(d["a"], "f4").T
            for s, x in C.sides(a): t0 = time.time(); ta = {}; S.values(x, f"{k[:8]}\t{s}\t{d['sr']}\t0\t0", o, ta); close(k[:8], s, d["sr"], ta, str(d["label"])[:40], t0)
    if sys.argv[1] == "own":
        for l in open(P/sys.argv[2]):
            i, d, ch, _, f = l.rstrip("\n").split("\t"); ch = min(int(ch), 2); d = float(d); name = f.split("/")[-1][:50]
            if any(k.startswith(i) for k in done) or (NAMES and not any(s in f for s in NAMES)): continue
            c, sr = C.probe(P/f)
            for r in ([sr] if FIRST else sorted({sr, 44100})):
                L = (S.N-1024)/r; st = [0.] if d <= L else list(np.arange(0, d, L)) if d <= 3*L else list(np.linspace(0, d-L-1, 3)); tal = {}; t0 = time.time(); order = []; st = st[:1] if FIRST else st
                for s0 in st:
                    a = C.cut(P/f, ch, r, s0, S.N-1024)
                    if a.shape[1] < 300: continue
                    for s, x in C.sides(a):
                        if FIRST and s == "L-R": continue
                        for pl in range(4 if r != sr else 1): tal.setdefault(s, {}); S.values(x if not pl else at(x.astype("f8"), r, r, pl, 4), f"{i}\t{s}\t{r}\t{pl}/4\t{s0:.3f}", o, tal[s])
                for s, t in (tal or {"-": {}}).items(): close(i, s, r, t, name, t0)
    if sys.argv[1] == "clock":
        for l in open(sys.argv[2]):
            i, side, r, ch, f = l.rstrip("\n").split("\t"); r = float(r); ch = int(ch); name = f.split("/")[-1][:50]
            if i+side+str(r) in done: continue
            c, nat = C.probe(P/f); sr = next((q for q in (1000, 2000, 4000, 8000, 16000, 32000) if q >= 3*r and q < nat), nat); L = min((S.N-2000)/r, (1 << 23)/sr); s0 = 0.; tal = {}; t0 = time.time(); D = float(C.subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout or 0); jump = max(L, (D-L)/15) if D > 16*L else L
            if len(sys.argv) > 4: m = int(sys.argv[4]); L = min(L, D); jump = max(L, (D-L)/max(m-1, 1)) if D > m*L else L      # at most m pieces, spread evenly
            while True:
                a = C.cut(P/f, ch, sr, s0, int((L+400/r)*sr))
                if a.shape[1] < 300*sr/r: break
                x = dict(C.sides(a)); x = x.get(side, a[1] if side == "R" and len(a) > 1 else a[0])
                for d in range(4): S.values(at(x.astype("f8"), r, sr, d, 4), f"{i}\t{side}\t{r}\t{d}/4\t{s0:.3f}", o, tal)
                if a.shape[1] < int((L+400/r)*sr)-sr: break
                s0 += jump
                if s0 >= D-300/r: break
            close(i, side, r, tal, name, t0)
