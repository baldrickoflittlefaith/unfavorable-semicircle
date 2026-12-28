cd "$1/ia"
( for h in "tomasf.se/projects/semi/|prefix|t.txt" "docs.google.com/spreadsheets/d/1FllOeyy1GVwHB6AXcAHcHV5RTWfzRmc9wmlYG0BEa5E|prefix|c.txt" "unfavorablesemicircle.com/|prefix|u.txt"; do IFS='|' read u m o <<<"$h"
 for k in 1 2 3; do curl -s -m 25 -G https://web.archive.org/cdx/search/cdx --data-urlencode "url=$u" -d "matchType=$m&collapse=urlkey&fl=timestamp,original,statuscode,mimetype,length&limit=4000" -o $o; grep -qi '<html' $o || break; sleep 4; done; grep -qi '<html' $o && echo "$u OFFLINE" || echo "$u $(wc -l < $o) captures"; done ) &
( curl -sL -m 60 https://archive.org/download/wiki-ufsc.fandom.com-20261213/ufsc.fandom.com-20261213-history.xml.zst -o n.zst && zstd -dqf n.zst -o wd/new.xml; curl -sL -m 60 https://archive.org/download/wiki-ufscfandomcom/ufscfandomcom-20220213-history.xml.7z -o o.7z && 7z e -y -bd -owd o.7z >/dev/null; ls -la wd ) & wait
for f in t.txt c.txt; do grep -qi '<html' $f || { echo "== $f"; grep -viE '\.(png|jpe?g|gif) ' $f | cut -c1-190 | head -60; }; done
grep -qi '<html' u.txt || { echo "== wiki"; grep -iE 'transcri|\.csv|\.txt|\.xls|\.ods|\.json|spreadsheet' u.txt | cut -c1-200 | head -40; }
