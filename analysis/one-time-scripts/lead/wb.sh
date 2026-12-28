cd "$1/wb"; B=https://web.archive.org/web
f(){ for k in 1 2 3; do c=$(curl -sL -m 40 -o "$3" -w '%{http_code}' "$B/${1}id_/$2"); [ "$c" = 200 ] && ! grep -qi 'Temporarily Offline' "$3" && break; sleep 3; done; echo "$3 $c $(wc -c < "$3")"; }
T=http://tomasf.se/projects/semi; W=http://www.unfavorablesemicircle.com
( f 20191030163200 $T/transcription.csv tr.csv; f 20191030163155 $T/nil.html nil.html; f 20250816133244 $T/depth_tweets.json depth.json; f 20171122025108 $T/depth.html depth.html ) &
( f 20170629202013 $T/counts.txt counts.txt; f 20170629202453 $T/counts_brill.txt cb.txt; f 20160610124602 $T/delock.html delock.html; f 20160226234108 $W/transcribe transcribe.html ) &
( f 20250711214450 $W/videolog.txt videolog.txt; f 20250816093814 $W/files/cornell_output.txt cornell.txt; f 20240801152519 $W/og_manifest.csv ogold.csv; f 2020 'https://docs.google.com/spreadsheets/d/1FllOeyy1GVwHB6AXcAHcHV5RTWfzRmc9wmlYG0BEa5E/edit' cab.html ) & wait
