"""Checks 4 and 5 of CHECKS.txt: is the post of 14 March 2016 copied page code, and is its page number a time?
Run from the project folder: nice python3 -I analysis/google-plus-page/webcode.py"""
import re, html, glob, base64, datetime, difflib
W = "sources/web-finds/"
import os, sys; all(map(os.path.exists, (W + "reddit-wayback/4ae3kh.md", W + "reddit-wayback/old-layout-html/4bpzpl.html"))) or sys.exit("Reddit threads are missing. To fetch them: python3 tools/get_threads.py 4ae3kh 4bpzpl")
t = open(W + "reddit-wayback/4ae3kh.md", encoding="utf-8").read()
t = t[t.index("here is the text fixed"):t.index("EDIT: fixed other")]
norm = lambda s: re.sub(r"\s+", " ", html.unescape(s).replace("”", '"').replace("“", '"').replace("＂", '"')).strip()
pieces = [p for p in re.findall(r"<[^<>]{10,}>", norm(t)) if len(p) >= 12]
print("decoded text:", len(t), "characters;", len(pieces), "tags of 12 characters or more")
def same(a, b): return sum(m.size for m in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks()) / max(len(a), len(b))
P = {"Twitter profile, 28 Mar 2016": "twitter-wayback/20160328060001_unfavorablesemi.html", "Twitter profile, 11 Apr 2016": "twitter-wayback/20160411083711_unfavorablesemi.html",
     "YouTube video page, 3 Jul 2015": "youtube-wayback-watch/20150703133007_wSYAZnQmffg.html", "YouTube video page, 4 Jan 2014": "youtube-wayback-watch/20140104221805_sd7b2v9T1Dw.html",
     "control: YouTube channel page, 19 Feb 2016": "youtube-wayback/20160219184452_www.youtube.com_channel_UClZgZSNNQkhncRVj6lmNpWw.html",
     "control: Google+ page, May 2016": "google-plus-wayback/20160518030105_plus.google.com_100522957117354193465.html", "control: Reddit page": "reddit-wayback/old-layout-html/4bpzpl.html"}
hit = {}
for name, f in P.items():
    raw = re.sub(r"(?s)<script.*?</script>", "", open(W + f, encoding="utf-8", errors="replace").read())
    tags = {norm(x) for x in re.findall(r"<[^<>]{8,600}>", raw)}
    got = {}
    for i, p in enumerate(pieces):
        c = [x for x in tags if abs(len(x) - len(p)) <= .18 * max(len(x), len(p))]
        best = max(((same(p, x), x) for x in c), default=(0, ""))
        if best[0] >= .85: got[i] = best
    hit[name] = got; print(f"  {len(got):3} of {len(pieces)}  {name}")
tw = set(hit["Twitter profile, 28 Mar 2016"]) | set(hit["Twitter profile, 11 Apr 2016"]); yt = set(hit["YouTube video page, 3 Jul 2015"]) | set(hit["YouTube video page, 4 Jan 2014"])
print("  found in a Twitter profile:", len(tw), "| in a video page:", len(yt), "| in both:", len(tw & yt), "| in either:", len(tw | yt))
print("  not found in either:"); [print("     ", pieces[i][:150]) for i in range(len(pieces)) if i not in tw | yt]
print("  examples:"); [print("     post:", pieces[i][:110], "\n     page:", hit["Twitter profile, 28 Mar 2016"][i][1][:110]) for i in sorted(hit["Twitter profile, 28 Mar 2016"])[:4]]
s = norm(open(W + P["Twitter profile, 28 Mar 2016"], encoding="utf-8", errors="replace").read())
for k in ("unfavorable semicirc followed", "Viewing Tweets won"): print("  text on the saved Twitter profile:", repr(k), k in s)

print("\nTHE PAGE NUMBER AS A TIME")
def ei(x): return datetime.datetime.fromtimestamp(int.from_bytes(base64.urlsafe_b64decode(x + "==")[:4], "little"), datetime.timezone.utc)
n = ok = 0
for f in sorted(glob.glob(W + "youtube-wayback/*.html") + glob.glob(W + "youtube-wayback-watch/*.html")):
    nums = re.findall(r"\bei=([\w-]{22})", open(f, encoding="utf-8", errors="replace").read())
    if not nums: continue
    name = f.split("/")[-1]; at = datetime.datetime.strptime(name[:14], "%Y%m%d%H%M%S").replace(tzinfo=datetime.timezone.utc)
    d = (ei(nums[0]) - at).total_seconds(); n += 1; ok += abs(d) <= 5
    if abs(d) > 5: print("  differs:", name[:60], "saved", at, "number says", ei(nums[0]))
print(f"  {ok} of {n} saved YouTube pages: the number gives the time of saving to within 5 seconds")
q = "etblVoPnOo6B-QWe-J64CA"; T = ei(q); post = datetime.datetime(2016, 3, 14, 1, 11, 50, tzinfo=datetime.timezone.utc)
print("  the post:", q, "->", T, "| before the post by", post - T)
lo, hi = datetime.datetime(2016, 2, 26, 1, 46, tzinfo=datetime.timezone.utc), post
print(f"  share of random numbers of this kind that fall between RELOCK and the post: {(hi - lo).total_seconds() / 2**32:.6f}")
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
for i in range(6):
    v = [ei(q[:i] + c + q[i+1:]) for c in A if c != q[i]]; g = [x for x in v if lo <= x <= hi]
    print(f"  if sign {i+1} ({q[i]}) is a disturbance: {len(g)} of 63 others fall between RELOCK and the post", (f"{min(g)} to {max(g)}" if g else ""))
