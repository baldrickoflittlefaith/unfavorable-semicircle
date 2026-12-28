# As prep.py, but in the better posting order of st.season() (both upload clocks).  Run from the project folder with ST_TMP set.
# Writes real_best.txt (season letter title, as real.txt), order_key.txt (season title file_time listed_time best_key youtube_id)
# and ids_old.txt (season youtube_id in the old order of prep.py).
import csv,sys,os
sys.path.insert(0,'analysis/straighten'); import st
O='analysis/original-series-random/'
A="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ"
ch={r['youtube_id']:r['char'] for r in csv.DictReader(open('analysis/videos.csv',encoding='utf-8')) if r['series']=='unnamed'}
def code(c): c='*' if c.startswith('ABCDEF') else c; return A.index(c) if len(c)==1 and c in A else 99
with open(O+'real_best.txt','w') as f, open(O+'order_key.txt','w') as g:
    for s in range(1,26):
        _,t,ids=st.season(s)
        for (num,yt),(tf,tl) in zip(ids,t):
            f.write(f"{s} {code(ch[yt])} {num}\n")
            g.write(f"{s} {num} {tf} {tl} {min(tf,tl-st.back(s))} {yt}\n")
R=sorted((r for r in csv.DictReader(open('analysis/videos.csv',encoding='utf-8')) if r['series']=='unnamed'),key=lambda r:int(r['order']))
open(O+'ids_old.txt','w').writelines(f"{r['season']} {r['youtube_id']}\n" for r in R)
