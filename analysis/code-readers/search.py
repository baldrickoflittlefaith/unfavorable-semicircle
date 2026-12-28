"""Looks for QR codes and other two-dimensional printed codes in the pictures of the videos. CHECKS.txt says how and why.

    python3 -B analysis/code-readers/search.py control|pictures|tables|widths TEMPORARY-FOLDER

Run from the project folder. Needs numpy, Pillow, PyYAML and the programs ZXingReader, zbarimg and, for the control, qrencode."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, yaml
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
part, tmp = sys.argv[1], Path(sys.argv[2]); tmp.mkdir(parents=True, exist_ok=True)

def read(names):
    """What the two readers find in the files. An empty list if there is nothing."""
    z = subprocess.run(["ZXingReader", "-1", "-formats", "QRCode,DataMatrix,Aztec,PDF417", *names], capture_output=True, text=True, errors="replace").stdout
    b = subprocess.run(["zbarimg", "-q", "-Sdisable", "-Sqrcode.enable", *names], capture_output=True, text=True, errors="replace").stdout
    return [l for l in z.splitlines() if l.strip() and not re.search(r"\.png (None|No barcode found)\s*$", l) and not l.rstrip().endswith(".png")] + ["ZBar " + l for l in b.splitlines() if l.strip()]

def prepare(a, name):
    """Four gray pictures: brightness, red, green, blue."""
    out = []
    for i, g in enumerate([a.mean(2), a[..., 0], a[..., 1], a[..., 2]]):
        lo, hi = np.percentile(g, [.5, 99.5]); im = Image.fromarray(((g - lo) * 255 / max(1, hi - lo)).clip(0, 255).astype(np.uint8))
        if im.width < 700: im = im.resize((im.width * 4, im.height * 4), Image.NEAREST)
        f = tmp / f"{name}-{'agrb'[i] if i else 'gray'}.png"; im.save(f, compress_level=1); out.append(str(f))
    return out

def look(a, name):
    files = prepare(a, name); hits = read(files)
    for f in files: Path(f).unlink()
    return hits

def lay(raw, width):
    w = max(2, round(width)); return raw[:len(raw) // w * w].reshape(-1, w, 3).astype(float)

videos = json.loads(Path("viewer/web/manifest.json").read_text())["videos"]
shown = {k: float(w) for p in Path("wiki/pages").rglob("*.md") for k, w in re.findall(r"^::composite[ \t]+([^\s@|]+)@([\d.]+)", p.read_text(), re.M)}
tables = []
for f in sorted(Path("viewer/composites").rglob("*.rgb")):
    key = str(f.relative_to("viewer/composites"))[:-4]
    if "spoken" in key: continue
    raw = np.fromfile(f, np.uint8); raw = raw[:len(raw) // 3 * 3].reshape(-1, 3)
    if not 100 <= len(raw) <= 1_200_000: continue
    known = [w for v in videos if v.get("pixels", {}).get("src", "").split("?")[0] == f"/c/{key}.rgb" for w in v["pixels"]["widths"]]
    tables.append((key, raw, sorted({*known, *([shown[key]] if key in shown else [])})))

if part == "control":
    subprocess.run(["qrencode", "-v", "3", "-l", "M", "-s", "2", "-m", "2", "-o", str(tmp / "code.png"), "semicircle control"], check=True)
    code = np.array(Image.open(tmp / "code.png").convert("L")).astype(float); print("code:", code.shape)
    wide = lambda t: max(80, (t[2] or [len(t[1]) ** .5])[0])
    room = [t for t in tables if len(t[1]) >= 80 * wide(t)]; chosen = room[:: max(1, len(room) // 40)][:40]
    for strength in (1, .5):
        n = 0
        for key, raw, w in chosen:
            a = lay(raw, wide((key, raw, w))); h, k = code.shape
            a[5:5 + h, 5:5 + k] = strength * code[..., None] + (1 - strength) * a[5:5 + h, 5:5 + k]
            n += any("semicircle control" in x for x in look(a, "control"))
        print(f"strength {strength}: {n} of {len(chosen)} planted codes read", flush=True)
elif part == "pictures":
    listing = yaml.safe_load(Path("wiki/gallery.yaml").read_text()); names = []
    for k, rows in listing.items():
        if str(k).startswith("_"): continue
        for r in rows:
            kind, who, ref = [x.strip() for x in r.split("|")][:3]
            p = next((c for c in (Path(ref), Path("sources/community-wiki/docs") / ref) if c.is_file()), None)
            if p and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"): names.append(p.with_name(p.stem + ".full.png") if p.with_name(p.stem + ".full.png").is_file() else p)
    n = 0
    for p in names:
        im = Image.open(p).convert("RGB")
        if im.width * im.height > 16_000_000: im.thumbnail((4000, 4000))
        n += 1
        for h in look(np.array(im).astype(float), "picture"): print("HIT", p, h[:200], flush=True)
    print(n, "pictures read")
elif part == "tables":
    n = 0
    for key, raw, w in tables:
        for x in w or [len(raw) ** .5]:
            n += 1
            for h in look(lay(raw, x), "table"): print("HIT", key, x, h[:200], flush=True)
    print(n, "layouts of", len(tables), "tables read;", sum(1 for t in tables if t[2]), "tables with a known row length")
elif part == "widths":
    n = k = 0
    for key, raw, w in tables:
        if w or len(raw) < 400 or key.startswith("clips/"): continue
        k += 1
        for x in range(16, min(400, len(raw) // 16) + 1):
            n += 1; g = lay(raw, x).mean(2, keepdims=True).repeat(3, 2)
            f = prepare(g, "width")[:1]
            for h in read(f): print("HIT", key, x, h[:200], flush=True)
    print(n, "layouts of", k, "tables read, brightness only")
