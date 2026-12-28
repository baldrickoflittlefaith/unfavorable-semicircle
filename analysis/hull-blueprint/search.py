"""search.py OUT : public projects by GitHub's open search, without login; 12 s between requests. Run: python3 -I search.py OUT"""
import sys, json, time, urllib.request, urllib.parse
R = {}
for q in ("unreal engine 4 created:2015-02-01..2015-06-30", "ue4 created:2015-02-01..2015-06-30", "unreal tutorial created:2015-01-01..2015-08-31", "ue4 blueprint created:2014-10-01..2015-12-31", "ue4 pushed:2015-02-15..2015-07-15", "unreal engine pushed:2015-02-15..2015-07-15", "unreal game pushed:2015-02-15..2015-07-15", "ue4 template created:2014-06-01..2016-06-30"):
    for page in (1, 2):
        u = "https://api.github.com/search/repositories?"+urllib.parse.urlencode({"q": q, "sort": "stars", "per_page": 100, "page": page})
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "file-size-check"}), timeout=60) as r: d = json.load(r)
        except Exception as e: print(q, page, "stopped:", str(e)[:80]); break
        for i in d["items"]: R[i["full_name"]] = (i["size"], (i["license"] or {}).get("spdx_id") or "none named", i["pushed_at"][:10])
        print(q, page, d["total_count"], len(R), flush=True); time.sleep(12)
        if len(d["items"]) < 100: break
json.dump(R, open(sys.argv[1], "w")); print(len(R), "projects")
