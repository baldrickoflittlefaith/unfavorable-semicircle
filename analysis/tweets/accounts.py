#!/usr/bin/env python3
"""When each Unfavorable Semicircle Twitter account was made, from the account numbers in pages saved by the Internet Archive.

    python3 -I analysis/tweets/accounts.py sources/web-finds/twitter-wayback

Account numbers of this period, like tweet numbers, hold the moment they were issued: (number >> 22) + 1288834974657 milliseconds.
"""
import datetime, json, re, sys
from pathlib import Path
when = lambda i: (datetime.datetime(1970, 1, 1) + datetime.timedelta(milliseconds=(int(i) >> 22) + 1288834974657)).isoformat(" ", "milliseconds")
seen = {}
for f in sorted(Path(sys.argv[1]).iterdir()):
    s = f.read_text(encoding="utf-8", errors="replace")
    ids = {json.loads(s)["user"]["id_str"]} if f.suffix == ".json" and '"user"' in s else set(re.findall(r'ProfileNav[^>]*data-user-id="(\d+)"|profile_id&quot;:(\d+)', s))
    for i in {x if isinstance(x, str) else x[0] or x[1] for x in ids}:
        seen.setdefault((f.name.split("_")[1].split(".")[0], i), []).append(f.name[:8])
for (name, i), days in sorted(seen.items(), key=lambda x: int(x[0][1])):
    print(f"@{name}  {i}  made {when(i)} UTC  seen in {len(days)} saved pages, {min(days)} to {max(days)}")
for label, i in [("EL 0", 707060725135646721), ("POINT 5818", 831074953835454464), ("first tweet of the second account", 934524815863701504)]:
    print(f"{label}: {when(i)} UTC")
