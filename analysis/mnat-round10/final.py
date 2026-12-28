"""final.py WORK OUTDIR : the sheets of all frames looked at, with the 20 test cases framed in red, one table of all frames, and frames.png, the figure for the log."""
import sys; W_, O_ = sys.argv[1], sys.argv[2]; sys.argv = [sys.argv[0], W_, W_]; from sheets import *; from PIL import ImageFont; O = pathlib.Path(O_); (O/"sheets").mkdir(parents=True, exist_ok=True)
F = lambda n: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", n)
t = open(O/"frames.tsv", "w"); t.write("sheet\ttile\tvideo\tframe\tsecond\tkey frame\tunits\tmeasure that stands out most\n"); names = {}
for part, d in (("long-a", "try"), ("long-b", "left"), ("clips", "clipsheets")):
    test = {int(l.split("\t")[0]) for l in open(D/d/"blind.tsv")} if (D/d/"blind.tsv").exists() else set()
    for l in open(D/d/"index.tsv"):
        v = l.rstrip("\n").split("\t"); k = int(v[0]); t.write("%s-%03d\t%d\t%s\t%s\n" % (part, k//80, k, pathlib.Path(v[1]).name, "TEST CASE MADE BY THIS PROJECT" if k in test else "\t".join(v[2:])))
    for p in sorted((D/d).glob("sheet-*.png")):
        s = int(p.stem[-3:]); im = Image.open(p).convert("RGB"); g = ImageDraw.Draw(im)
        for k in test:
            if k//80 == s: X, Y = k%80%8*212, k%80//8*116; g.rectangle((X, Y+12, X+203, Y+115), outline=(255, 0, 0), width=2); g.rectangle((X, Y, X+205, Y+12), fill=(255, 255, 255)); g.text((X, Y+1), "%d MADE BY THIS PROJECT" % k, fill=(200, 0, 0))
        im.save(O/"sheets"/("%s-%03d.webp" % (part, s)), quality=70, method=6)
def tile(k, d="left"): im = Image.open(D/d/("sheet-%03d.png" % (k//80))).convert("RGB"); X, Y = k%80%8*212, k%80//8*116; return im.crop((X, Y+14, X+100, Y+114)).resize((200, 200), Image.NEAREST)
rows = [("Made by this project: a word or a ring laid into one frame, 20 or 40 levels strong, then compressed again", [(1837, "word, 40 levels"), (1009, "word, 20 levels"), (166, "ring, 40 levels"), (801, "ring, 20 levels"), (2868, "word, 20 levels, lost")]),
        ("From the videos: the kinds of frames that stand out most", [(484, "MOTH 20, faint bar"), (1804, "LOCUS 12, rough frame"), (2001, "NODE, squares of 16"), (466, "MOTH 18, steps of bars"), (1682, "FEND 13, outlines")])]
im = Image.new("RGB", (5*212+8, 2*262+4), (255, 255, 255)); g = ImageDraw.Draw(im)
for r, (h, L) in enumerate(rows):
    g.text((8, r*262+6), h, fill=(0, 0, 0), font=F(16))
    for c, (k, n) in enumerate(L): im.paste(tile(k), (8+c*212, r*262+32)); g.text((8+c*212, r*262+235), n, fill=(60, 60, 60), font=F(14))
im.save(O/"frames.png", optimize=True)
