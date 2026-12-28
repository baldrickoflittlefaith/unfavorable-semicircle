"""figure.py OUTDIR : draws last-ten-seconds.png beside itself: loudness of CREM from 31 to 41.5 s, with the words where the program places them when line 13 follows, cut at its best place. Run from the project folder"""
import sys,json,numpy as np
sys.path.insert(0,"analysis/shorter-pages"); from kit import *
D=sys.argv[1]; T=json.load(open(D+"/times.json")); k=json.load(open(D+"/crem.json"))["harvest"]["cut"]; st=T["line 13 follows"][str(k)]
v=np.genfromtxt("analysis/crem-end/voice.tsv",names=True,delimiter="\t"); t,db=v["seconds"],v["dB_above_the_pause_level"]; A,B=31.,41.5; X=lambda s:30+(s-A)/(B-A)*1340
im,d=sheet(800,1400); y0=400; h=lambda q:max(0.,q)*15
words(d,30,50,"CREM, the last ten seconds: how loud it is",n=44)
E=float(np.median(T["other verse follows"]))
for s,q in zip(t,db):
    if A<=s<=B and s<40.95: d.rectangle([X(s-.01),y0-h(q),X(s+.01),y0],fill=INK if q>6 else "#6a6a68")
d.line([30,y0-h(6),1370,y0-h(6)],fill=DIM,width=2); words(d,1300,y0-h(6)-12,"loud",DIM,30)
for s in range(31,42): d.line([X(s),y0,X(s),y0+14],fill=DIM,width=3); words(d,X(s)-14 if s<41 else X(s)-20,y0+48,str(s),DIM,32)
words(d,1190,y0+88,"seconds",DIM,32)
L12,L13="a source of lost ancient wishes".split(),"the time of tomorrow is the bed of tracks".split()[:k]; row=[0]
def put_words(W,S,c):
    todo=[]
    last=[-99,-99,-99,-99]
    for w,s in zip(W,S):
        r=next((i for i in range(4) if X(s)>last[i]+14),3); y=y0+140+r*48; d.line([X(s),y0+4,X(s),y-30],fill=c,width=2); todo.append((X(s),y,w)); last[r]=X(s)+font(38).getlength(w)
    return todo,c
R=[put_words(L12,st[:6],BLUE),put_words(L13,st[6:],ORANGE)]
for todo,c in R:
    for x,y,w in todo: d.rectangle([x-3,y-32,x+font(38).getlength(w)+3,y+10],fill=BG); words(d,x,y,w,c,38)
words(d,30,725,"Line 12",BLUE,40); words(d,220,725,"Line 13, as far as it fits best",ORANGE,40)
words(d,30,778,"The words stand where the speech program places them; the places are rough",DIM,32); im.save("analysis/crem-end/last-ten-seconds.png",optimize=True)
