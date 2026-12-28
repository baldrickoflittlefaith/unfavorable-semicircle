"""python3 -B bands.py SAMPLE.npz REAL-AVERAGES.npz SIM.npz ... : how many pixels a video has at each distance from its background, by quality step"""
import sys,numpy as np; from dots import *
q=np.load(sys.argv[1])['qp'][:,0]
for f in sys.argv[2:]:
    Y=load(f)[0]; a=abs(Y-np.median(Y.reshape(len(Y),-1),1)[:,None,None]); print(f.split('/')[-1],'  bands 1 2 3 5 8 12 16 20 30 60 255')
    for lo,hi in ((0,17),(17,18),(18,26),(26,40)): k=(q>=lo)&(q<hi); print('  steps %d-%d, %d videos:'%(lo,hi-1,k.sum()),' '.join('%.2f'%x for x in np.histogram(a[k],[1,2,3,5,8,12,16,20,30,60,255])[0]/k.sum()))
