# Draws the small seasons, one square per video, in upload order. Needs Pillow.
# Run from the project folder: python3 -I analysis/original-series/draw.py
import csv,glob
from PIL import Image,ImageDraw,ImageFont
db={r["youtube_id"]:r["upload_time_as_listed"] for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
S={}
for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")):
    if r["series"]=="unnamed": S.setdefault(int(r["season"]),[]).append((db[r["youtube_id"]],int(r["time_utc_epoch"]),tuple(int(r[k]) for k in "rgb"),r["char"]))
im=Image.new("RGB",(1000,430),"white"); d=ImageDraw.Draw(im); f=ImageFont.load_default(18)
def put(s,w,x,y,z,text,letters=False):
    d.text((x,y),text,"black",font=f)
    for i,(_,_,c,ch) in enumerate(sorted(S[s])):
        a,b=x+i%w*z,y+28+i//w*z; d.rectangle((a,b,a+z-1,b+z-1),fill=c)
        if letters: d.text((a+z/2,b+z/2),ch,"white" if sum(c)<380 else "black",font=f,anchor="mm")
put(24,3,10,10,60,"24: six videos",True); put(25,3,250,10,60,"25: nine videos",True); put(23,10,500,10,22,"23: 100 videos, 10 wide")
put(2,30,10,280,20,"2: 150 videos, 30 wide")
im.save("analysis/original-series/small-seasons.png")
