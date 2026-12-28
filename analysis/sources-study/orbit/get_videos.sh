# get.sh group ids...   first 10 minutes, small picture, one at a time
g=$1; shift; mkdir -p vid/$g; for i; do ls vid/$g/ | grep -q -- "^$i" && continue
timeout 120 yt-dlp -q --no-warnings -f 'bv*[height<=360][vcodec^=avc1]/bv*[height<=480]/b' --max-filesize 45M -o "vid/$g/%(id)s.%(ext)s" --print after_move:"$g|%(id)s|%(upload_date)s|%(resolution)s|%(title).80s" -- "$i" >> vidlist.txt 2>>viderr.txt; sleep 3; done
