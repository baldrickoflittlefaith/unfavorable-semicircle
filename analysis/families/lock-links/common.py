"""Shared by the picture and sound tests here. numpy, Pillow and ffmpeg only."""
import glob, os, re, subprocess
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); P = HERE.rsplit("/analysis/", 1)[0]
find = lambda s: sorted(glob.glob(f"{P}/one-offs/*/{s}"))[0]


def size(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
    return tuple(int(x) for x in re.findall(r"\d+", r)[:2])


def frames(f, secs=None):
    """Every stored frame, brightness only."""
    w, h = size(f); t = ["-t", str(secs)] if secs else []
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, *t, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b) // (w * h) * w * h], np.uint8).reshape(-1, h, w)


def sources():
    """The single videos, and the first of each series, one file per name."""
    out = {}
    for f in sorted(glob.glob(f"{P}/one-offs/*/*")) + sorted(glob.glob(f"{P}/archive-org/unfavorablesemicircle_201912/youtube2/**/*.*", recursive=True), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", os.path.basename(f))]):
        n = os.path.basename(f).replace("♐", "").strip(); n = re.sub(r"(-[\w-]{11})?\.\w+$", "", n); n = "NUMBERED" if n.isdigit() else re.sub(r"[ _]\d+$", "", n)
        if f.endswith((".mp4", ".webm", ".mkv")): out.setdefault(n, f)
    return out


def shrink(a, n=50):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize((n, n), Image.BOX), float)


def other_pictures(n0=50):
    """name -> n0 x n0 picture. Kept in work/ after the first run."""
    f = HERE + f"/work/others{n0}.npz"
    if not os.path.exists(f):
        os.makedirs(HERE + "/work", exist_ok=True); o = {}
        for n, s in sources().items():
            if n in ("DELOCK", "CRIMP", "UPRIGHT") or max(size(s)) > 128: continue
            v = frames(s, 120)
            for k, a in (("brightest", v.max(0)), ("average", v.mean(0))):
                if a.std() > 3: o[f"{n} {k}"] = shrink(a, n0)
        for g in sorted(glob.glob(P + "/analysis/pictures-study/gallery/*.png")):
            if "crimp" not in g: o["composite " + os.path.basename(g)[:-4]] = shrink(np.asarray(Image.open(g).convert("L"), float), n0)
        np.savez(f, **o)
    return dict(np.load(f))


ways = {f"{'mirrored, ' if m else ''}turned {90 * k}": (lambda a, k=k, m=m: np.rot90(a[:, ::-1] if m else a, k)) for m in (0, 1) for k in range(4)}
