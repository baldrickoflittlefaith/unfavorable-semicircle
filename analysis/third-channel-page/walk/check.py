"""Main figures of the page measured again. From the project folder: nice python3 -B analysis/third-channel-page/walk/check.py
Repeats: viewer/composites/one-offs (one colour a frame). Dates and lengths: the channel's own data, read on 23 December 2026. Dots table: analysis/dots-survey/compare.txt."""
import base64, datetime as D, json, re, numpy as np
print("1. Tweet and address")
t = (947613244260343808 >> 22) + 1288834974657; print("   last tweet", D.datetime.fromtimestamp(t / 1000, D.timezone.utc)); print("  ", base64.b64decode("VUNzZ1JUUkpOeTA1TXVCN2cyWDV1ZXFn").decode())
print("2. The videos online"); V = sorted(json.load(open("sources/web-finds/third-channel-live/channel.json"))["videos"], key=lambda v: v["timestamp"])
for v in V: print("  ", v["title"], v["posted_utc"][:16], str(D.timedelta(seconds=int(v["duration"]))), "description empty" if v.get("description") == "" else "description not saved" if "description" not in v else "HAS DESCRIPTION")
print("  ", len(V), "videos;", "first video", round((V[0]["timestamp"] - t / 1000) / 60, 1), "minutes after the tweet")
print("3. Of six frames in a row, the place that changes least, and its change against the middle of the others")
n = 0
for w in "port run node coef neo azo-0 azo-1 azo-2 azo-3 azo-4 diff cfo gen root form-0 form-1 form-2 ddr-done revi 574016".split():
    c = np.fromfile(f"viewer/composites/one-offs/{w}.rgb", np.uint8).reshape(-1, 3).astype(np.int16); d = np.abs(np.diff(c, axis=0)).max(1); p = np.arange(1, len(c)) % 6; m = np.array([d[p == k].mean() for k in range(6)]); r = m.min() / np.median(m); n += r < .1; print(f"   {w:9} place {m.argmin()}  {r:.3f}  {'made at 25, saved at 30' if r < .1 else ''}")
print("   with a repeat:", n)
print("4. Dots on dark frames, by group"); G = {}
for l in open("analysis/dots-survey/compare.txt"):
    q = re.match(r"(\S+) (.+?)\s{2,}.*pictures|(\S+) (.{28})", l); s = re.search(r"\|\s+(\d+) mean\s+([\d.]+).*shades \[\s*([\d.]+)\s+([\d.]+)", l); k = l.split()[0] if l.split() else ""
    if s and k in ("second", "twitter1", "OT", "twitter2", "third") and "ROOT" not in l: G.setdefault({"second": "accepted", "twitter1": "accepted", "OT": "OT"}.get(k, "disputed"), []).append((float(s[2]), float(s[4])))
for k, v in G.items(): a = np.array(v); print(f"   {k}: {len(a)} works, dots {a[:,0].min()} to {a[:,0].max()}, middle shade {a[:,1].min():.0f} to {a[:,1].max():.0f}")
