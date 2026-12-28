"""Figure: how much each model overlaps SLIM, with the planted ones for comparison.   nice PYTHON -B analysis/slim-model/figure.py"""
import sys,os,re; sys.path[:0]=["analysis/shorter-pages"]; import numpy as np, kit; from kit import *
D="analysis/slim-model/"; assert not os.path.exists(D+"overlap.png"); kit.O=D
v=np.loadtxt(D+"scores.tsv",delimiter="\t",skiprows=1,usecols=1,comments=None); r=np.array([[float(x) for x in re.search(r"right ([\d.]+) wrong ([\d.]+)",l).groups()] for l in open(D+"calib.txt") if re.match(r"(right|free ) +scale",l)])
im,d=sheet(1000); X=lambda x:70+x*880; B=np.arange(0,1.01,.02)
def bars(a,y,h,c):
    n=np.histogram(a,B)[0]
    for i,k in enumerate(n):
        if k: d.rectangle([X(B[i])+1,y-max(5,h*k/n.max()),X(B[i+1])-2,y],fill=c)
    d.line([X(0),y,X(1),y],fill="#5a5a58",width=2)
words(d,40,52,f"SLIM against {len(v):,} models"); bars(v,360,260,ORANGE); words(d,int(X(v.max())),300,f"best {v.max():.2f}",INK,34,"ls")
words(d,40,440,"Test: known models, remeshed by this project"); words(d,40,490,"against themselves",GREEN); bars(r[:,0],640,120,GREEN); words(d,40,712,"against the best wrong model",BLUE); bars(r[:,1],860,120,BLUE)
for t in (0,.2,.4,.6,.8,1): words(d,int(X(t)),908,f"{t:g}",DIM,34,"ms")
words(d,40,968,"Overlap: 0 = no shared points, 1 = identical",DIM,34); save(im,"overlap.png")
