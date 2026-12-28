"""All flat pictures at their true size.   nice PY -B analysis/edges-join/pictures.py OUT_FOLDER   (project folder)   Writes OUT_FOLDER/set.npz (the shared set) and pictures.npz (-1 = never shown).
Most come from analysis/shared-sources/build.py, run unchanged except for its output folder; BROTHER, CLEAN, RAPID and LOYAL are laid out again as analysis/leaning/ found."""
import sys, subprocess, glob, numpy as np
from pathlib import Path
OUT = Path(sys.argv[1]); src = Path("analysis/shared-sources/build.py").read_text().replace('H + "set.npz"', repr(str(OUT / "set.npz"))).replace('H + "set.tsv"', repr(str(OUT / "set.tsv")))
Y = Path("analysis/widths-and-delock/data")
if not (Y / "port.yuv.npy").exists(): src = src.replace('yuv = lambda n: rgb(np.load(W + n + ".yuv.npy"))', 'yuv = lambda n: r(O + n + ".rgb")'); print("the stored brightness and color files are not here: the frame colors of viewer/composites are used for the third channel")
g = {"__name__": "build"}; exec(compile(src, "build.py", "exec"), g); P, r, first, place, O, S = (g[k] for k in "P r first place O S".split()); Q = {}
def put(n, a, w, h): a = np.asarray(a, float).reshape(-1, 3)[:w * h]; Q[n] = np.where(np.isnan(a), -1, a).reshape(h, w, 3).astype(np.float32)
b = [first(r(S + f"brother-{i}.rgb"), 23, None) for i in range(32)]; put("BROTHER", np.concatenate([v[1:] if i > 15 else v for i, v in enumerate(b)]), 512, 512)
put("CLEAN", np.concatenate([place(r(S + f"clean-{i}.rgb"), 31, .35, 32768) for i in range(8)]), 512, 512); put("RAPID", r(O + "rapid.rgb")[1:], 500, 500); put("LOYAL", r(O + "loyal.rgb")[1:], 256, 256)
for k, (y, x) in enumerate(((0, 0), (0, 128), (128, 0), (128, 128))): Q[f"LOYAL quarter {k + 1}"] = Q["LOYAL"][y:y + 128, x:x + 128]
put("JALVINSACH", r(O + "jalvinsach.rgb"), 1000, 250); put("FOND", np.concatenate([first(r(S + f"fond-{i}.rgb"), 4, 5700) for i in range(8)]), 200, 228)
G = r(O + "golden.rgb")[:769 ** 2].reshape(769, 769, 3); H7 = r(O + "harvest.rgb").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; Q["GOLDEN"], Q["HARVEST"] = G, H7
d = r(*[S + f"dual-{i}.rgb" for i in range(10)]); put("DUAL", d[np.minimum(np.arange(769 ** 2) * 2 + 1, len(d) - 1)], 769, 769)
def frames(p, w): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", glob.glob(p)[0], "-pix_fmt", "rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout, np.uint8).reshape(-1, w, w, 3)
Q["REDLOC"] = frames("one-offs/second-channel/REDLOC*", 100).max(0).astype(np.float32); Q["DELOCK opening"] = frames("one-offs/first-channel/*DELOCK*", 100)[:91].mean(0)
for n in ("SQEN", "RESQEN"): Q[n] = frames(f"one-offs/second-channel/{n}[.-]*", 32).mean(0)
TAKE = [k for k in P if k not in Q and k not in ("RELOCK", "STRAND", "SECOND", "DELOCK still", "FOND bands", "FOND lines") and not k.startswith(("Season", "JALVINSACH"))]
for k in TAKE: Q[k] = P[k].astype(np.float32)
Q["FORM, columns 0 to 415"] = Q["FORM"][:, :416]
from PIL import Image; Q["SECOND"] = np.asarray(Image.open("analysis/mnat-repo/first/second-2999.webp").convert("RGB"), np.float32)
np.savez_compressed(OUT / "pictures.npz", **{k: np.round(v, 2).astype(np.float32) for k, v in Q.items()}); print(len(Q), "pictures\n" + "\n".join(f"{k}\t{v.shape[1]} x {v.shape[0]}\t{(v[..., 0] >= 0).mean():.2f} shown" for k, v in Q.items()))
