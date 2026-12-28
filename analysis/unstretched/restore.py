"""restore.py WORK : follow the stretcher's reader through NEO (both sides) and FORM 0-2. Raw moves between neighbours, no band yet. -> WORK/raw_*.npz"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../stretching'); sys.dont_write_bytecode=True
import numpy as np; from real import read,A; from undo import follow
W=sys.argv[1]; J=[('neo-left',A+'♐NEO.mp4',0),('neo-right',A+'♐NEO.mp4',1)]+[(f'form{i}',A+f'FORM series/♐FORM {i}.mp4',0) for i in range(3)]
if __name__=='__main__':
    for n,f,s in J:
        if len(sys.argv)>2 and n not in sys.argv[2:]: continue
        x=read(f,0,449.6 if 'neo' in n else 4000,s); p,R,w,b=follow(x,5160); np.savez(f'{W}/raw_{n}.npz',x=x.astype('f4'),p=p,R=R); print(n,len(x),'samples, joins at',p,'match %.3f, worst place %.3f'%(b,w),'good %.3f'%(R[:,1]>.8).mean(),flush=True)
