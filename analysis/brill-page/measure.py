"""Numbers for the BRILL page. Run from the project folder:
nice python3 -B analysis/brill-page/measure.py > analysis/brill-page/measure.txt
Reads analysis/videos.csv, analysis/layout/tab.npz (colour of each saved video), the picture posted in June 2022, the long BRILL 49999,
the second channel's videos, and every picture we have of a lost video: two screenshots and one re-upload. Needs ffmpeg."""
import csv, re, subprocess, collections as C, datetime as D, pathlib, numpy as np
from PIL import Image
W = pathlib.Path("sources/web-finds"); rng = np.random.default_rng(1); utc = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc).strftime("%d %b %H:%M:%S")
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).astype(float).reshape(-1, 3); G = P.mean(1)
cor = lambda a, b: float(np.corrcoef(a, b)[0, 1])

def frame(f, at="1"):
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split(",")[:2])
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", at, "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(h, w, 3)
mid = lambda a: np.median(a.reshape(-1, 3).astype(float), 0)

if __name__ == "__main__":
    rows = sorted((int(r["number"]), int(r["time_utc_epoch"]), r["char"]) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill")
    n = [r[0] for r in rows]; gone = sorted(set(range(n[-1] + 1)) - set(n))
    print(f"1. SAVED: {len(rows)} videos, {n[0]} to {n[-1]}; {len(gone)} numbers missing, {sum(g < 5000 for g in gone)} of them under 5000. {utc(rows[0][1])} to {utc(rows[-1][1])} UTC (file times)")
    T = sorted((t, k) for k, t, _ in rows); w = [(b[0] - a[0], a, b) for a, b in zip(T, T[1:])]; d = np.array([x[0] for x in w])
    print(f"   seconds from one to the next: middle {np.median(d):.0f}, middle half {np.percentile(d, 25):.0f} to {np.percentile(d, 75):.0f}")
    one = [x[0] for x in w if x[2][1] - x[1][1] == 2 and x[1][1] + 1 in gone]; print(f"   across a single missing number: middle {np.median(one):.0f} s ({len(one)} places)")
    for s, a, b in sorted(w, reverse=True)[:8]: print(f"   pause of {s/60:.0f} min: {a[1]} at {utc(a[0])}, {b[1]} at {utc(b[0])}")
    c = C.Counter(r[2] for r in rows); print("   sounds:", len(c), c.most_common())

    z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99; num, rgb = z["num"][s], z["rgb"][s].astype(float); x = rgb.mean(1)
    print("\n2. NUMBER = PLACE. Brightness of each saved video against the picture posted in 2022, read as pixel number = video number. 1 is identical")
    print(f"   {len(num)} videos: {cor(x, G[num]):.3f}. Moved along by 1 pixel {cor(x, G[num+1]):.3f}, by 5 {cor(x, G[num+5]):.3f}, by 20 {cor(x, G[num+20]):.3f}, by 500 {cor(x, G[num+500]):.3f}")

    print("   red, green, blue apart:", *("%.2f" % cor(rgb[:, c], P[num, c]) for c in range(3)))
    fs = {re.sub(r"(\.f\d+)?\.\w+$", "", f.name)[-11:]: str(f) for f in pathlib.Path("archive-org/unfavorablesemicircle_201912/youtube2").iterdir() if f.suffix in (".mp4", ".webm")}
    L = [(int(r["title"].split()[1]), mid(frame(fs[r["youtube_id"]]))) for r in csv.DictReader(open("transcripts/brill-second-channel.csv", encoding="utf-8")) if r["youtube_id"] in fs]
    k = np.array([a for a, _ in L]); y = np.array([b for _, b in L]); np.savez("analysis/brill-page/last-hundred.npz", number=k, rgb=y); y = y.mean(1); k0 = k - 50000
    best = sorted(((cor(y, G[r * 1000 + o + k0]), r, o) for r in range(1000) for o in range(901)), reverse=True)
    print(f"\n3. THE LAST HUNDRED: {len(k)} videos, {k.min()} to {k.max()}, tried at all {len(best)} places in the picture (row, column counted from 0)")
    for b in best[:4]: print(f"   {b[0]:.3f} at row {b[1]}, column {b[2]}")
    away = next(b for b in best if abs(b[1] - 50) > 10); print(f"   best more than 10 rows away: {away[0]:.3f} at row {away[1]}, column {away[2]}")
    print("   the short BRILL 49999:", mid(frame("one-offs/second-channel/BRILL 49999-T52oX_Onz2A.webm")), "the picture there:", P[49999])

    q = np.fromfile("viewer/composites/one-offs/brill-49999-long.rgb", np.uint8).reshape(-1, 3).astype(float)
    i = np.floor(np.arange(len(q)) * 19 / 15 + 1 / 3 + 1e-6).astype(int); long = {int(p): q[j].mean() for j, p in enumerate(i) if p < 50000}   # which pixel each frame shows, from analysis/forgery-test/brill.py
    m = np.array([p for p in num if p in long]); at = dict(zip(num.tolist(), x)); print(f"\n4. THE LONG BRILL 49999 against the saved videos, pixel by pixel: {cor([at[p] for p in m], [long[p] for p in m]):.3f} over {len(m)}")
    a = np.arange(29274, 40221); has = [p for p in a if p in long]; print(f"   it shows {len(has)} of the {len(a)} pixels from 29274 to 40220 ({len(has)/len(a):.0%}); against the 2022 picture there: {cor([long[p] for p in has], G[has]):.3f}")

    seen = {}
    for f, ys in (("N2AraFz", ((40210, 37), (40182, 385), (40208, 733))), ("Rlmh9gG", ((40183, 47), (40181, 395)))):   # top edge of each small picture in the screenshot
        pic = np.asarray(Image.open(W / f"imgur/{f}.png").convert("RGB"))
        for v, top in ys: seen[v] = mid(pic[top + 5:top + 150, 140:410])
    f = frame(str(W / "youtube-reuploads/nTceMc5r1Jw.mkv")); h, wd = f.shape[:2]; seen[37067] = mid(f[20:h // 2, wd // 4:wd // 2])
    v = np.array(sorted(seen)); s = np.array([seen[u].mean() for u in v]); e = np.abs(s - G[v]).mean()
    print("\n5. LOST VIDEOS WE HAVE A PICTURE OF: brightness, 0 to 255"); [print(f"   {u}: seen {seen[u].mean():.0f}, 2022 picture {G[u]:.0f}, long BRILL 49999 {'%.0f' % long[u] if u in long else 'skips it'}") for u in v]
    r = np.abs(G[rng.integers(29274, 40221, (100000, len(v)))] - s).mean(1); print(f"   mean difference {e:.1f}. Six random places among the lost ones: middle {np.median(r):.0f}, as close in {np.mean(r <= e):.5f} of 100,000 tries")
    sh = [o for o in range(-2000, 2001) if o]; t = np.array([np.abs(G[v + o] - s).mean() for o in sh]); print(f"   all six moved together by 1 to 2,000 places: middle {np.median(t):.0f}, best {t.min():.1f} (moved by {sh[int(t.argmin())]}), as close in {np.sum(t <= e)} of {len(t)}")
    dark = np.arange(29274, 40221); dark = dark[G[dark] <= 60]; r = np.abs(G[rng.choice(dark, (100000, len(v)))] - s).mean(1); print(f"   six random dark places (60 or less, {len(dark)} of the lost ones): middle {np.median(r):.0f}, as close in {np.mean(r <= e):.4f} of 100,000 tries")
