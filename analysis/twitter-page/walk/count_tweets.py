"""Were the missing clips of MUL and NIL online on 11 April 2016?  Needs only Python 3.
python3 count_tweets.py 20160328060001_unfavorablesemi.html 20160411083711_unfavorablesemi.html mul-values.csv nil.txt"""
import csv, datetime, re, sys

counts = []
for name in sys.argv[1:3]:
    page = open(name, encoding="utf-8", errors="replace").read()
    # 1. The account's own count of its tweets, and the newest tweet on the page with the time in its number.
    counts.append(int(re.search(r"statuses_count&quot;:(\d+)", page)[1]))
    number = int(re.search(r'data-tweet-id="(\d+)"', page)[1])
    title = re.search(r"(MUL|NIL) \d+", page)[0]
    time = datetime.datetime.fromtimestamp((number // 4194304 + 1288834974657) / 1000, datetime.timezone.utc)
    print(f"{counts[-1]} tweets; newest {title}, {time:%d %B, %H:%M:%S}")

# 2. The clips known from the time between: saved clips of MUL after 1187, the 932 of 10 April, NIL 0 to 1412 with a known letter.
mul = sum(int(row["number"]) > 1187 for row in csv.DictReader(open(sys.argv[3], encoding="utf-8")))
nil = sum(letter != "-" for letter in "".join(open(sys.argv[4], encoding="utf-8").read().split())[:1413])
missing = (4096 - 1188 - mul) + (1413 - nil)
rise, known = counts[1] - counts[0], mul + 932 + nil
print(f"known clips: {mul} + 932 + {nil} = {known}")
print(f"missing numbers: {missing}")
print(f"the count rose by {rise}")
print(f"at most {rise - known} of the {missing} were online")
