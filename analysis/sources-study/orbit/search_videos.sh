i=0; while read -r q; do yt-dlp --flat-playlist --print '%(id)s|%(duration)s|%(channel)s|%(title)s' "ytsearch25:$q" 2>/dev/null | sed "s/^/$q|/"; sleep 3; done
