cd "$1/tr"; W=https://www.unfavorablesemicircle.com
gg(){ echo "$1 -> $(curl -sL -m 45 -o "$2" -w '%{http_code} %{content_type} %{size_download}B' "$1")"; }
gg $W/og_manifest.csv og.csv & gg $W/POINT_transcription point.html & gg http://tomasf.se/projects/semi/POINT_transcription.txt point.txt & gg http://tomasf.se/projects/semi/transcription.html brill.html & gg http://tomasf.se/projects/semi/nil/ nil.html & gg 'https://docs.google.com/spreadsheets/d/1FllOeyy1GVwHB6AXcAHcHV5RTWfzRmc9wmlYG0BEa5E/export?format=csv' cab.csv & gg 'https://docs.google.com/spreadsheets/d/1ybo7GoWaon-CBw5lc54KZdvnplkk22WStMeeRolJx4Y/export?format=csv' el.csv & wait
for u in tomasf.se/projects/semi/transcription.html tomasf.se/projects/semi/nil/ tomasf.se/projects/semi/POINT_transcription.txt; do (echo "wb $u: $(curl -s -m 40 "https://web.archive.org/cdx/search/cdx?url=$u&filter=statuscode:200&fl=timestamp,length&limit=-2" | head -c 300 | tr '\n' ' ')") & done; wait
for f in og.csv cab.csv el.csv point.txt; do echo "== $f"; wc -l $f; head -c 900 $f; echo; done
for f in point.html brill.html nil.html; do echo "== $f"; sed 's/<[^>]*>/ /g' $f | tr -s ' \n' ' ' | wc -c;  sed 's/<[^>]*>/ /g' $f | tr -s ' \n' ' ' | cut -c1-700; done
grep -oE 'href="[^"]*"' nil.html | head -20
