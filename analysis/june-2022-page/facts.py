"""Figures and small counts for the page on the tweets of June 2022.   nice python3 -I facts.py PROJECT GOLDEN.npy DUAL.npy LOCK.npy"""
import sys, contextlib, io, os, re, html, numpy as np
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont
src = open(os.path.join(sys.argv[1], "analysis/june-2022-page/measure.py")).read()
with contextlib.redirect_stdout(io.StringIO()): exec(src)
print("TIMES, from the numbers of the tweets (milliseconds since 4 November 2010, number divided by 2^22)")
ids = [1532203243207548928, 1532203425806565379, 1532203882113388544, 1532207813925011456, 1532221038372786177, 1532255698205155329, 1532318036203642882, 1534873756119736321]
W_ = R + "/sources/web-finds/twitter-wayback/"; tm = lambda i, z=1288834974657: datetime.fromtimestamp(((i >> 22) + z) / 1000, timezone.utc)
for i in ids:
    f = sorted(x for x in os.listdir(W_) if f"status_{i}" in x)[0]; s = datetime.strptime(f[:14], "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc); print("  ", i, tm(i).strftime("%d %B %Y %H:%M:%S"), "| first saved copy", f[:14], "%.0f seconds later" % (s - tm(i)).total_seconds())
print("   first to seventh", tm(ids[6]) - tm(ids[0]), "| seventh to the answers", tm(ids[7]) - tm(ids[6]), "| account made", tm(1110911430835032064), "| silent", tm(ids[0]) - tm(1110911430835032064)); print("   Discord message that tweet 1 quotes:", tm(918303627532185650, 1420070400000))
print("COUNTS OF TWEETS BY THE ACCOUNT IN SAVED PAGES")
for f in ("20210701002748_unfavorablesem.html", "20210724161620_unfavorablesem.html"): print("  ", f, "statuses_count", re.findall(r'statuses_count&quot;:(\d+)', open(W_ + f, errors="replace").read()))
for f in ("20220602170534_unfavorablesem_with_replies.html", "20220630231422_unfavorablesem.html", "20230308174221_unfavorablesem.html"): s = open(W_ + f, errors="replace").read(); print("  ", f, "tweets", len({x for x in re.findall(r"/unfavorablesem/status/(\d+)", s)}))
print("GOLDEN, posted against the video, largest channel")
a = np.abs(P.astype(int) - g.reshape(N, N, 3)).max(2); y, x = np.nonzero(a > 16); print("   more than 16 levels:", len(y), "rows", y.min(), "to", y.max(), "columns", x.min(), "to", x.max(), "| elsewhere largest", a[~text].max(), "| different colours posted", len(np.unique(P.reshape(-1, 3), axis=0)), "video", len(np.unique(g, axis=0)))
print("EXAMPLES in the rectangle: first, middle and last pixel. Y, U, V")
for m in ((0, 0), (26, 31), (51, 62)): print("   row %d column %d | DUAL %s | GOLDEN's video %s | posted %s = %s" % (m[0] * 2, 643 + m[1] * 2, T[m].astype(int), G[m].astype(int), q[m], A[m].round(2)))
e1, e2 = np.abs(A - T).mean(2), np.abs(G - T).mean(2); print("pixels at which the posted picture is nearer to DUAL than GOLDEN's video is: %.3f, equal %.3f" % ((e1 < e2).mean(), (e1 == e2).mean()))
F_ = lambda s: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", s); bg = (12, 12, 12); fg_ = (225, 225, 225); O = R + "/analysis/june-2022-page/"
# 1. where the rectangle is: the corner of the posted picture, 7 times, colours unchanged
c = P[0:112, 627:769]; z = 7; I = Image.new("RGB", (1000, 112 * z), bg); I.paste(Image.fromarray(c).resize((142 * z, 112 * z), 0), (3, 0)); d_ = ImageDraw.Draw(I); d_.rectangle([3 + (643 - 627) * z - 3, 0, 3 + (768 - 627) * z + 2, 103 * z + 2], outline=(255, 160, 40), width=4); I.save(O + "rectangle.png")
# 2. how far each is from DUAL
bins = np.array([0, .5, 1, 1.5, 2, 2.5, 3, 99]); h1, h2 = (np.histogram(e, bins)[0] / e.size for e in (e1, e2)); print("share of pixels by mean difference, bins", bins[:-1].tolist(), "| posted", h1.round(3).tolist(), "| GOLDEN's video", h2.round(3).tolist())
I = Image.new("RGB", (1000, 760), bg); d_ = ImageDraw.Draw(I); x0, y0, w, top = 40, 610, 132, 190
d_.rectangle([40, 30, 74, 64], fill=(255, 160, 40)); d_.text((90, 26), "Picture posted in 2022, % of pixels", font=F_(36), fill=fg_); d_.rectangle([40, 90, 74, 124], fill=(90, 160, 230)); d_.text((90, 86), "Public video of GOLDEN, % of pixels", font=F_(36), fill=fg_)
for j in range(7):
    for k_, (hh, col) in enumerate(((h1, (255, 160, 40)), (h2, (90, 160, 230)))):
        X0 = x0 + j * w + k_ * 56; t_ = y0 - hh[j] * (y0 - top); d_.rectangle([X0, t_, X0 + 52, y0], fill=col); d_.text((X0 + 26, t_ - 40), "%.0f" % (hh[j] * 100), font=F_(34), fill=col, anchor="ma")
    d_.text((x0 + j * w - 10, y0 + 14), ("0", "0.5", "1", "1.5", "2", "2.5", "3")[j], font=F_(34), fill=fg_, anchor="ma" if j else "la")
d_.line([20, y0, 980, y0], fill=(120, 120, 120), width=2); d_.text((500, 690), "Mean difference from DUAL, in levels", font=F_(36), fill=fg_, anchor="ma"); I.save(O + "distance.png")
