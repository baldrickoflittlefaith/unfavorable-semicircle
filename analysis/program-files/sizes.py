"""sizes.py CORPUS : without the sound. (1) Files as long as the season 15 noises say (within 1%). (2) BROAD's end: files that end with the standard manifest and its filler, counted by package and kind of linker. (3) The words of QUOT. Only counts and public file names are printed."""
import sys, struct, re, collections, numpy as np
C = sys.argv[1]; B = np.memmap(C+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(C+".tsv")]
W = {"621998 and 318834": 148000, "781246": 170000, "838362": 34000, "809259": 959000, "150399": 260500, "176309": 98000, "990284": 153000, "719594": 73000, "JPEG 192733": 13000, "JPEG 958540/86016": 13600, "JPEG 183263": 120000, "JPEG 657683": 196000}
for k, z in W.items():
    h = [q for q in I if abs(int(q[1])-z) <= .01*z]; j = [q for q in h if ("JPEG" in k) == q[4].lower().endswith((".jpg", ".jpeg"))]; e = collections.Counter(q[4].rsplit(".", 1)[-1].lower()[:8] for q in h)
    head = collections.Counter("Unreal package" if bytes(B[int(q[0]):int(q[0])+4]) == b"\xc1\x83*\x9e" else "JPEG" if bytes(B[int(q[0]):int(q[0])+2]) == b"\xff\xd8" else "other" for q in h); print(f"{k}: {len(h)} files of about {z:,} bytes; {dict(head)}; endings {dict(e.most_common(5))}")
print("files by head in the whole corpus: Unreal", sum(bytes(B[int(q[0]):int(q[0])+4]) == b"\xc1\x83*\x9e" for q in I), "JPEG", sum(bytes(B[int(q[0]):int(q[0])+2]) == b"\xff\xd8" for q in I), "Windows", sum(bytes(B[int(q[0]):int(q[0])+2]) == b"MZ" for q in I))
M = b'<assembly xmlns="urn:schemas-microsoft-com:asm.v1"'; n = collections.Counter(); pad = []; quot = collections.Counter()
for q in I:
    a = int(q[0]); z = int(q[1]); b = bytes(B[a:a+z])
    for w in (b"Discon", b"Estab Discon"): quot[w.decode()] += w in b
    if b[:2] != b"MZ": continue
    i = b.rfind(M); n["Windows programs"] += 1
    if i < 0: continue
    n["with the manifest's first line"] += 1; t = b[i:i+1200]; e = t.find(b"</assembly>")
    if e > 0 and t[e+11:e+30].startswith(b"PAPADDINGXXPADDING"): n["then the filler PAPADDINGXX at once"] += 1; pad.append((z, z-i, e+11, q[4], q[5]))
print(dict(n)); print("words of QUOT, files with them:", dict(quot))
for z, r, e, nm, p in sorted(pad, key=lambda x: -x[0]): print(f"   {z:>11,} bytes, manifest of {e} letters, {r:,} before the file's end | {nm.split('/')[0]}/.../{nm.split('/')[-1]}")
