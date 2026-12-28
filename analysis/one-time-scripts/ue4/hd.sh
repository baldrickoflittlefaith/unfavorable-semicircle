s=$1;u=$2; [ -s heads/$s ] && exit
curl -s --max-time 40 -r 0-90000 -D heads/$s.h -o heads/$s "$u"; grep -i '^content-range' heads/$s.h | tr -d '\r' | sed 's#.*/##' > heads/$s.n; rm -f heads/$s.h
