[ -s stock/$1 ] && exit; curl -s --max-time 90 --max-filesize 3000000 -o stock/$1 "$2"
