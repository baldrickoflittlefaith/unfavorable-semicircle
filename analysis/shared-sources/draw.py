"""Side by side: the known pairs as found, and every unknown pair that passes the second test.
nice PY -B analysis/shared-sources/draw.py PHOTOFOLDERS...   Writes leads.png. Colours as they are; dark pictures are not brightened."""
import sys; sys.path.insert(0, "analysis/shared-sources")
from third import *
from PIL import ImageDraw, ImageFont
import textwrap
L = [s for s in rows("second.tsv") if (s["group"] == "known" and int(s["rank"]) <= 3) or (s["group"] == "real" and s["passed"] == "PASS")]; W, HH, n = 330, 215, 5
C = Image.new("RGB", (n * W + 10, -(-len(L) // n) * HH + 10), (12, 12, 12)); d = ImageDraw.Draw(C); ft = ImageFont.load_default(13)
for i, s in enumerate(L):
    x, y = i % n * W + 10, i // n * HH + 10; g, v, P, Q = pieces(line_of(s), s["search"]); k = sum(a >= .2 for a in v)
    d.text((x, y), f"{s['group'].replace('real', 'unknown')}: {s['laid']}\non {s['upon']}: {k} of 16", fill=(255, 163, 71) if s["group"] == "known" else (200, 200, 200), font=ft)
    for j, a in enumerate((P, Q)):
        m = Image.fromarray(a[:3].permute(1, 2, 0).clamp(0, 255).byte().cpu().numpy()); f = 150 / max(m.size); C.paste(m.resize((max(1, round(m.width * f)), max(1, round(m.height * f))), 0), (x + j * 158, y + 40))
C.save(H + "leads.png"); print(len(L), "pairs drawn")
