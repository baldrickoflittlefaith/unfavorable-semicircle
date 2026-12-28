"""whole.py OUT.png : BELT's 20 lengths between repeats (slowed_check.txt), as posted and times 0.92: distance from a whole number of samples."""
import re, sys
from PIL import Image, ImageDraw, ImageFont
v = [float(m[1]) for m in re.finditer(r"mp4\s+([\d.]+) x 0\.92", open("analysis/belt-page/slowed_check.txt").read())]; f = lambda n, b="": ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans%s.ttf" % b, n)
im = Image.new("RGB", (1000, 620), "#0c0c0c"); d = ImageDraw.Draw(im); X = lambda a: 60 + (a + .5) * 880
for y, s, c, t in ((130, 1, "#ff9d4d", "As posted"), (370, .92, "#5cc8ff", "Multiplied by 0.92")):
    d.text((20, y - 110), t, fill=c, font=f(36, "-Bold")); d.line((X(-.5), y + 30, X(.5), y + 30), fill="#777777", width=3); d.line((X(0), y - 50, X(0), y + 60), fill="#ffffff", width=3)
    for i, a in enumerate(v): m = a * s - round(a * s); d.ellipse((X(m) - 9, y - 40 + i % 5 * 15 - 9, X(m) + 9, y - 40 + i % 5 * 15 + 9), outline=c, width=4)
for a, t in ((-.5, "−½"), (0, "whole number"), (.5, "+½")): d.text((X(a), 470), t, fill="#d0d0d0", font=f(34), anchor="ma")
d.text((20, 550), "Each ring: one length in samples (%d lengths)" % len(v), fill="#d0d0d0", font=f(34)); im.save(sys.argv[1])
