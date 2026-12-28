"""Own test videos: plain compression, and a shape and a text planted under black. Writes plant.txt and plant.npz-free figures' data to the scratch folder.
  python3 analysis/under-black/plant.py SCRATCHFOLDER VIDEO_WITH_MOVING_PICTURE"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames, scan
from remake import coder, visible
import measure as M
S = sys.argv[3] if len(sys.argv) > 3 else sys.argv[1]  # other programs import this one and give their scratch folder third
os.makedirs(S, exist_ok=True); R = np.random.default_rng(7); say = lambda *a: print(*a, flush=True)

def drawing(w, h):
    """1 where something is planted: a ring and a bar in the upper half, a short text in the lower."""
    s = w / 50; m = Image.new("L", (w, h)); d = ImageDraw.Draw(m); d.ellipse([4 * s, 4 * s, 22 * s, 22 * s], outline=1, width=max(1, round(3 * s))); d.rectangle([30 * s, 6 * s, 44 * s, 12 * s], fill=1)
    d.text((3 * s, 27 * s), "HID27", fill=1, font=ImageFont.load_default(size=int(15 * s))); return (np.array(m) > 0).astype(np.uint8)

def dots(Y, n=10):
    t, h, w = Y.shape
    for i in range(n): Y[np.arange(t), R.integers(0, h, t), R.integers(0, w, t)] = R.integers(40, 236, t)
    return Y

def encode(name, Y, U, V, kbit, codec):
    p = f"{S}/{name}." + ("mp4" if codec == "h264" else "webm"); pipe, end = coder(p, Y.shape[2], Y.shape[1], 30, kbit, codec); n = len(Y)
    for i in range(0, n, 512): pipe.write(np.concatenate([x[i:i + 512].reshape(len(x[i:i + 512]), -1) for x in (Y, U, V)], 1).tobytes())
    end(); return p

def tell(z, side="lo_", L=None):
    a = M.inside(z, side, 300); b = M.composite(z["ground"], side, L) if L else None
    return (f"inside: neighbors z {a['z']:.1f}, halves {a['halves']:.2f}, span {a['span']:.2f}, share {a['share']:.2f}, stands out {a['out']}" if a else "inside: nothing under black") + (f" | composite: rest {b['rest']:.3f}, z {b['rest_z']:.1f}, stands out {b['out']}" if b else "")

gray = lambda n, h=50, w=50: np.full((n, (h + 1) // 2, (w + 1) // 2), 128, np.uint8)
if __name__ == "__main__":
    n = 3000; g = gray(n); say("PLAIN COMPRESSION, 3,000 frames of 50 x 50, 100 kbit/s, nothing under 16 or over 235 before encoding")
    flat = np.full((n, 50, 50), 16, np.uint8); block = np.where(np.kron(R.integers(0, 2, (n // 30, 10, 10)), np.ones((1, 5, 5), int)).repeat(30, 0), 235, 16).astype(np.uint8)
    noise = R.integers(16, 236, (n, 50, 50)).astype(np.uint8); dot = dots(flat.copy()); level = np.broadcast_to(R.choice([16, 16, 100, 235], n)[:, None, None], (n, 50, 50)).astype(np.uint8)
    for name, Y in (("flat black", flat), ("black with ten dots a frame", dot), ("black and white blocks", block), ("noise", noise), ("one level a frame, by chance", level)):
        for c in ("vp8", "vp9", "h264", "chain"):
            z = scan(encode("t", Y, g, g, 100, c)); say(f"  {name}, {c}: under 16 {100 * z['lo_count'].mean():.3f}% (lowest {z['ext'][:, 0].min()}), over 235 {100 * z['hi_count'].mean():.3f}% (highest {z['ext'][:, 1].max()}) |", tell(z))
    say("PLANTED INSIDE THE FRAME: black with ten dots a frame, H.264 then VP8 at 40 kbit/s; d levels under 16"); P = drawing(50, 50); keep = {"P": P}
    for d in (0, 1, 2, 3, 4, 6, 8, 11, 14):
        z = scan(encode("t", dots((16 - d * np.broadcast_to(P, (n, 50, 50))).astype(np.uint8)), g, g, 40, "chain")); a, _, r, _, _, _ = M.maps(z, "lo_")
        say(f"  d {d}:", tell(z), f"| likeness of the remainder with the plant {M.corr(r.ravel(), P.astype(float).ravel()) if d else 0:.2f}"); keep[f"in{d}"] = r
    say("PLANTED IN A MOVING PICTURE: the visible picture of the named video, same way at 100 kbit/s"); Y, U, V = map(np.concatenate, zip(*frames(sys.argv[2]))); Y, U, V = visible(Y, U, V, False); P2 = drawing(Y.shape[2], Y.shape[1])
    for d in (0, 1, 2, 3, 4, 6, 8, 11, 14):
        z = scan(encode("t", np.where((Y <= 16) & (P2 > 0), 16 - d, Y).astype(np.uint8), U, V, 100, "chain")); r = M.maps(z, "lo_")[2]; say(f"  d {d}:", tell(z), f"| likeness with the plant {M.corr(r.ravel(), P2.astype(float).ravel()) if d else 0:.2f}"); keep[f"mv{d}"] = r
    say("PLANTED AS A COMPOSITE, 100 x 150, one level a frame, in the black frames of a visible picture of flat frames with dots; H.264 then VP8 at 40 kbit/s"); W, H = 100, 150; n = W * H
    vis = np.kron(R.choice([16, 16, 16, 60, 130, 220], (H // 10, W // 10)), np.ones((10, 10), int)).ravel(); P3 = drawing(100, 150).ravel(); g = gray(n); keep["P3"] = P3
    for d in (0, 1, 2, 3, 4, 6, 8, 11, 14):
        y = np.where((vis == 16) & (P3 > 0), 16 - d, vis).astype(np.uint8); z = scan(encode("t", dots(np.broadcast_to(y[:, None, None], (n, 50, 50)).copy()), g, g, 40, "chain")); r = M.left(z["ground"], "lo_")[2]; k = vis == 16
        say(f"  d {d}:", tell(z, L=W), f"| likeness with the plant {M.corr(r[k], P3[k].astype(float)) if d else 0:.2f}"); keep[f"co{d}"] = np.where(k, r, np.nan)
    np.savez(S + "/plant.npz", **keep)
