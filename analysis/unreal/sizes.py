"""Cheapest test for season 15: does any file in the public projects have the size of a clip's file?
usage: sizes.py SIZES_DIR OUT.tsv     Expected size = clip samples x bytes per sample + the 448 missing samples (analysis/season15/files/README.txt).
Tolerance 40 bytes: the clip ends are known to a few bytes at best, so the script also counts files in wide side bands to say how many hits chance would give."""
import sys, os, json
CL = {"caf5ccfe JPEG": 12504+448, "d7eb3980 JPEG": 13199+448, "06c77a84 JPEG": 13173+448, "425f50ca JPEG?": 195729+448, "a77b5c54 JPEG?": 119974+448,
      "8f9439bb Blueprint": 2*(479209+448), "d66ea459 Blueprint": 97530+448, "fa8ce465 Blueprint": 260093+448, "d23dbbbe Blueprint": 2*(76081+448), "ff765913 Blueprint": 2*(36179+448),
      "0ab8597b fire (check)": 8332, "f47ccf3f GSM": 147939, "5e1085c4 GSM": 169686, "6c5ca3fd GSM": 34254}
PIC = (".jpg", ".jpeg", ".uasset"); seen = {}; nrepo = 0
for f in sorted(os.listdir(sys.argv[1])):
    t = json.load(open(f"{sys.argv[1]}/{f}")); nrepo += 1; repo = f[:-5].replace("__", "/", 1)
    if t.get("truncated"): print("listing cut short:", repo)
    for e in t.get("tree", []):
        if e["type"] == "blob": seen.setdefault(e["sha"], (e["size"], repo, e["path"]))
print(nrepo, "projects,", len(seen), "different files,", sum(p.lower().endswith(".uasset") for _, _, p in seen.values()), "uasset,", sum(p.lower().endswith((".jpg", ".jpeg")) for _, _, p in seen.values()), "jpeg")
out = open(sys.argv[2], "w"); out.write("clip\texpected_bytes\tfile_bytes\tdifference\tgit_blob\taddress\n")
for k, s in CL.items():
    tol = 40 if "GSM" not in k else 66
    F = [(abs(z-s), z, b, r, p) for b, (z, r, p) in seen.items()]
    if "Blue" in k or "fire" in k: F = [x for x in F if x[4].lower().endswith(".uasset")]
    elif "JPEG" in k: F = [x for x in F if x[4].lower().endswith((".jpg", ".jpeg", ".png", ".uasset", ".tga", ".bmp"))]
    band = sum(tol < x[0] <= 11*tol for x in F)/10; H = sorted(x for x in F if x[0] <= tol)
    print(f"{k:24s} {s:8d} bytes: {len(H)} files within {tol}, chance about {band:.1f}")
    for d, z, b, r, p in H: out.write(f"{k}\t{s}\t{z}\t{z-s}\t{b}\thttps://raw.githubusercontent.com/{r}/HEAD/{p}\n")
