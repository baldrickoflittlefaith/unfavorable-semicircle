"""signatures.py DIR : fixed bytes of formats on the whole of BROAD (and HULL 0.8 to 12.1 s). Run: PYTHON -B signatures.py DIR"""
import sys, struct; from solver import *
D = sys.argv[1]; per = 3; rng = np.random.default_rng(8); S = {}
i4 = lambda *a: struct.pack("<%di" % len(a), *a)
S["PNG head"] = [b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR\0\0"]; S["PNG end"] = [b"\0\0\0\0IEND\xaeB`\x82"]
S["icon or bitmap header"] = [i4(40, w, h*w)+struct.pack("<HH", 1, b)+i4(0) for w in (16, 32, 48, 256) for h in (1, 2) for b in (8, 32)]
S["DOS head"] = [bytes.fromhex("4d5a90000300000004000000ffff0000b8000000000000004000000000000000")]; S["DOS text"] = [b"This program cannot be run in DOS mode.\r\r\n$\0\0\0\0\0\0\0"]
S["section names"] = [b".text\0\0\0", b".rdata\0\0", b".data\0\0\0", b".rsrc\0\0\0", b".reloc\0\0"][:0]+[b"\0\0\0\0.rdata\0\0", b"\0\0\0\0.reloc\0\0"]; S["sound RIFF"] = [b"WAVEfmt \x10\0\0\0\1\0\1\0", b"WAVEfmt \x10\0\0\0\1\0\2\0"]; S["OLE"] = [bytes.fromhex("d0cf11e0a1b11ae1")+b"\0"*16]
S["DDS"] = [b"DDS "+i4(124)]; S["ZIP"] = [b"PK\x03\x04\x14\0\0\0\x08\0", b"PK\x01\x02\x14\0\x14\0\0\0\x08\0"]; S["XML head"] = [b'<?xml version="1.0" encoding="utf-8"?>', b'<?xml version="1.0" encoding="UTF-8"?>']; S["JPEG"] = [b"\xff\xd8\xff\xe0\0\x10JFIF\0\1"]; S["uasset"] = [bytes.fromhex("c1832a9e")+i4(-4), bytes.fromhex("c1832a9e")+i4(-5), bytes.fromhex("c1832a9e")+i4(-6)]
S["blend"] = [b"BLENDER-v2", b"BLENDER_v2", b"DNA1", b"SDNANAME"][:2]+[b"SDNANAME"]; S["SQLite"] = [b"SQLite format 3\0"]; S["Ogg"] = [b"OggS\0\2\0\0\0\0\0\0\0\0"]; S["PE head"] = [b"PE\0\0\x4c\1", b"PE\0\0\x64\x86"][:0]+[b"\0\0PE\0\0\x4c\1\5\0", b"\0\0PE\0\0\x64\x86\6\0"]; S["manifest (known to be there)"] = [b"<requestedPrivileges>"]; S["FriendlyName, UE4 pin"] = [b"\7\0\0\0K2Node\0\7\0\0\0Target\0\7\0\0\0Target\0"]
def model(b, g):
    T = torch.tensor(np.frombuffer(b, "u1").astype("f4"), device=dev); n = len(b); pos = torch.arange(1, n-1, 1/per, device=dev); return torch.clamp((kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60)@T-128)*g+128, 0, 255)
for name, R, a0, a1 in (("broad", 4419.19, .01, 3198.9),):
    x = np.load(D+"/%s.npy" % name, mmap_mode="r"); O = {k: [[bytes(rng.permutation(list(b)).astype("u1")) for b in v] for _ in range(5)] for k, v in S.items()}; J = [(k, o, g, model(b, g)) for k, v in S.items() for o, w in enumerate([v]+O[k]) for b in w for g in (1., 1.5)]; G = {}
    for j in J: G.setdefault(len(j[3]), []).append(j)
    M = {L: torch.stack([j[3] for j in v]) for L, v in G.items()}; P = {}
    for a in np.arange(a0, a1, 40.):
        N = int(min(40., a1-a)*R)
        for q in range(6):
            z = cuts(x, [a+q/6/R], R, N+34, per)[0].clamp(0, 255)
            for L, m in M.items():
                F = z.unfold(0, L, per); f2 = (F**2).sum(1); var = F.var(1); lim = torch.minimum(var/9, torch.full_like(var, 64.))
                for i in range(0, len(m), 256):
                    e = (f2[None]-2*m[i:i+256]@F.T+(m[i:i+256]**2).sum(1)[:, None])/L; w = torch.nonzero(e < lim[None])
                    for k, p in w.tolist()[:4000]: j = G[L][i+k]; P.setdefault((j[0], j[1]), {}); t = round(a+p/R, 1); P[j[0], j[1]][t] = min(P[j[0], j[1]].get(t, 99), e[k, p].clamp(min=0).sqrt().item())
    print(name)
    for k in S: c = [len(P.get((k, o), {})) for o in range(6)]; h = P.get((k, 0), {}); print("  %-30s %5d places; 5 other orders %s %s  best %s" % (k, c[0], c[1:], "MORE THAN ALL" if c[0] >= 3 and c[0] > max(c[1:]) else "", ["%.1f at %.1f s" % (e, t) for t, e in sorted(h.items(), key=lambda r: r[1])[:4]]), flush=True)
