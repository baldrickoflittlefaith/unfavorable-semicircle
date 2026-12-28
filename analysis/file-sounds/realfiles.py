"""realfiles.py WORK : real files from this computer played as sound (8-bit unsigned and 16-bit), through AAC -> WORK/real/*.m4a, WORK/real.tsv. File names are not saved in the project, only their kind."""
import sys, pathlib, subprocess, sqlite3, random, numpy as np
W = pathlib.Path(sys.argv[1]); R = W/"real"; R.mkdir(exist_ok=True); random.seed(3); o = open(W/"real.tsv", "w")
def pick(root, pats, lo=300_000, n=5):
    v = sorted({p.resolve() for q in pats for p in pathlib.Path(root).rglob(q) if p.is_file() and p.stat().st_size >= lo}); random.shuffle(v); return v[:n]
def raw(p, w):                                                         # a picture without compression: our own page pictures turned into BMP
    q = W/"real"/(p.stem.replace(" ", "")[:12]+".bmp"); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(p),"-pix_fmt","bgr24","-vf",f"scale={w}:-2",str(q)]); return q
P = pathlib.Path(__file__).resolve().parents[2]; pics = pick(P/"sources", ["*.png"], 200_000, 5)
K = {"programs": pick("/usr/bin", ["*"]), "libraries": pick("/usr/lib", ["*.so*"]), "fonts": pick("/usr/share/fonts", ["*.ttf", "*.otf"]) , "uncompressed pictures": [raw(p, w) for p, w in zip(pics, (640, 800, 1024, 500, 1280))],
     "databases": pick("/usr/share", ["*.db", "*.sqlite", "*.mo", "*.cache"]), "compiled Python": pick("/usr/lib", ["*.pyc"], 100_000), "compressed pictures": pick(P/"sources", ["*.jpg", "*.png", "*.webp"], 200_000), "zip-like archives": pick("/usr/share", ["*.gz", "*.zip", "*.jar", "*.xz", "*.zst"], 200_000)}
for k, v in K.items():
    for j, p in enumerate(v):
        for b in (8, 16):
            d = open(p, "rb").read(44100*60*b//8); a = R/f"{k.replace(' ', '_')}{j}_{b}.m4a"
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","u8" if b == 8 else "s16le","-ar","44100","-ac","1","-i","-","-c:a","aac","-b:a","128k",str(a)], input=d); o.write(f"{a.stem}\t{len(d)/44100/b*8:.1f}\t1\t{k}\t{a}\n")
