# isolated nonzero bytes in the zero-filled head regions. usage: peaks.py noise.pkl prefix enc end thr
import sys,numpy as np
exec(open(__file__.replace('peaks','dump')).read().split("if __name__")[0])
pkl,k,enc,en,thr=sys.argv[1:6]
x=get(pkl,k)[1590:1600+int(en),0]-ENC[enc][0]
L=[i for i in range(1,len(x)-1) if abs(x[i])>float(thr) and abs(x[i])>=abs(x[i-1]) and abs(x[i])>abs(x[i+1])]
prev=0
for i in L:
    print('%5x +%-4d'%(i-10,i-10-prev),' '.join('%+.2f'%v for v in x[i-2:i+3]));prev=i-10
