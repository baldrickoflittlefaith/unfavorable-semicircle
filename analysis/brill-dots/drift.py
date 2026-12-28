"""python3 -B drift.py REAL.npz ROWS.npz LIST.txt : why does the shade drift along the series? By thousand: shade of strong dots, smudges, colour left, and the date the file was finished. Added after links.py"""
import sys,os,numpy as np; from dots import *
Y,U,V=load(sys.argv[1]); num=np.load(sys.argv[2])['num']; F=open(sys.argv[3]).read().split('\n')[:-1]; v,q,d,b=find(Y); y=d+b[v]; s=(b[v]<=90)&(y>=110)
size=np.array([os.path.getsize(f) for f in F]); a=abs(Y-b[:,None,None]); sm=((a>=2)&(a<8)).sum((1,2)); mu=np.median(U.reshape(len(U),-1),1); mv=np.median(V.reshape(len(V),-1),1); cu=abs(U[v,q//100,q%50//2]-mu[v]); cv=abs(V[v,q//100,q%50//2]-mv[v]); non=(cu<1.5)&(cv<1.5)
print('thousand  strong dots  mean shade  5/50/95/99%  pixels 2 to 8 off  no colour left %  mean file size')
for t in range(30):
    k=num//1000==t; w=s&k[v]; print('%5d %7d %8.1f   %s %8.1f %8.0f %9.0f'%(t,w.sum(),y[w].mean(),' '.join('%.0f'%x for x in np.percentile(y[w],[5,50,95,99])),sm[k&(b<=90)].mean(),100*non[w].mean(),size[k].mean()))
