"""T5: the times of EL 75, 76 and 77 from the tweet numbers in two threads of 2017. python3 -B analysis/reddit-reading/el_tweets.py > analysis/reddit-reading/el_tweets.txt"""
import datetime
W = {0: 707060725135646721, 75: 707073994734903296, 76: 707074172078440448, 77: 707074349551976448, 311: 707115890362490880}
ms = lambda i: (i >> 22) + 1288834974657
for n, i in W.items(): print("EL", n, i, datetime.datetime.fromtimestamp(ms(i) / 1000, datetime.timezone.utc).strftime("%F %T.%f")[:-3], "UTC")
k = sorted(W); print("seconds for each number:", ", ".join(f"{a} to {b}: {(ms(W[b]) - ms(W[a])) / 1000 / (b - a):.3f}" for a, b in zip(k, k[1:])))
s = "".join(l.strip() for l in open("transcripts/generated/el.txt", encoding="utf-8") if not l.startswith("#")); print("calculated characters 70 to 80:", s[70:81], "| 75, 76, 77:", s[75:78], "| length", len(s))
q = [n for n in range(312) if s[n] == "?"]; print("37th sound at", q)
for a, b in ((0, 75), (77, 311)): print(f"{a} to {b}: {b - a} steps, 37th sound in {sum(a < n <= b for n in q)} of them")
r = (ms(W[311]) - ms(W[0])) / 311
for n in (75, 76, 77): print(f"EL {n}: expected from the line between 0 and 311 {'%.1f' % ((ms(W[0]) + r * n - ms(W[n])) / 1000)} s away; one step is {r / 1000:.1f} s")
