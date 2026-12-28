cd /path/to/work; S=/tmp/work/wf; a=t3_ndwl3p; 
for i in $(seq 1 45); do u="https://www.reddit.com/r/UnfavorableSemicircle/new/?after=$a"; h=$(.venv/bin/python3 fetch.py "$u" 2>/dev/null | grep -oE '[0-9a-f]{16}$' | tail -1); [ -z "$h" ] && { echo nohash $a; sleep 20; continue; }
.venv/bin/python3 cache.py show $h page.html > $S/r.html
grep -oE '/r/UnfavorableSemicircle/comments/[a-z0-9]+/[a-z0-9_]*' $S/r.html | awk '!s[$0]++' >> $S/threads.txt
# next cursor: id of last post on page
b=t3_$(grep -oE '/r/UnfavorableSemicircle/comments/[a-z0-9]+/' $S/r.html | tail -1 | cut -d/ -f5); echo "$i $h $b $(sort -u $S/threads.txt | wc -l)"; [ "$a" = "$b" ] && break; a=$b; done
