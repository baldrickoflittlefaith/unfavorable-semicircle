"""Draws the start of 7a above the start of 7b, one square per video, with a line joining each uncommon colour found in both in the same order.
Run: python3 -I analysis/original-series/parts/restart_draw.py   (needs Pillow; writes season-7-restart.png beside it)"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from common import *
from PIL import Image,ImageDraw,ImageFont
import re,ast
R,_=load(); J=[k for k,r in enumerate(R) if r["season"]==7]; A,B=J[:270],J[270:]
p=ast.literal_eval(re.search(r"letters\): (\[.*\])",open(H+"/restart.txt").read())[1]); n,z=60,20
im=Image.new("RGB",(n*z+20,190),"white"); d=ImageDraw.Draw(im); f=ImageFont.load_default(18)
d.text((10,4),"7a: the first 60 videos, April 17","black",font=f); d.text((10,164),"7b: the first 60 videos, April 18","black",font=f)
for i in range(n):
    for y,k in ((30,A[i]),(130,B[i])): d.rectangle((10+i*z,y,9+i*z+z,y+29),fill=tuple(R[k]["rgb"]))
m=0
for a,b,*_ in p:
    if a<=n and b<=n: d.line((10+a*z-z/2,60,10+b*z-z/2,130),fill="black",width=2); m+=1
im.save(H+"/season-7-restart.png"); print(m,"lines")
