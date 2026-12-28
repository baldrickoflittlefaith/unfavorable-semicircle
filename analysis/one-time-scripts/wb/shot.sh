S=/tmp/work/wb; o=$1; shift; fs=
for x in "$@"; do n=${x%:*}; h=${x#*:}; timeout 60 google-chrome-stable --headless=new --user-data-dir=$S/chrome --no-first-run --hide-scrollbars --window-size=1100,$h --virtual-time-budget=9000 --screenshot=$S/s_$n.png http://127.0.0.1:18977/wiki/$n >/dev/null 2>&1; fs="$fs $S/s_$n.png"; done
python3 - $S/$o.png $fs <<'P'
import sys
from PIL import Image
o,*f=sys.argv[1:]
s=Image.new('RGB',(700*len(f),1900))
for i,n in enumerate(f):
    a=Image.open(n).convert('RGB');a=a.crop((250,0,1100,a.height));a.thumbnail((690,1900));s.paste(a,(i*700,0))
s.save(o)
P
