"GOLDEN's strip: all rows, even rows, odd rows.   PY -B analysis/moved-rows/figure.py   -> strip-even-odd.png"
import numpy as np; from PIL import Image, ImageDraw, ImageFont; import matplotlib
F = ImageFont.truetype(matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf", 30)
G = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8)[:769 * 769 * 3].reshape(769, 769, 3)[676:768, :540]
P = [("As it is: rows 676 to 767, columns 0 to 539", G), ("Even rows only, each drawn twice", np.repeat(G[::2], 2, 0)), ("Odd rows only, each drawn twice", np.repeat(G[1::2], 2, 0))]
C = Image.new("RGB", (1080 + 20, 3 * (4 * 92 + 60) + 10), (12, 12, 12)); d = ImageDraw.Draw(C); y = 8
for t, a in P:
    d.text((10, y), t, font=F, fill=(230, 230, 230)); C.paste(Image.fromarray(a).resize((1080, 368), 0), (10, y + 44)); y += 428
C.save("analysis/moved-rows/strip-even-odd.png")
