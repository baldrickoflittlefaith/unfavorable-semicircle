import sys,pickle,numpy as np
exec(open('unres2.py').read().split('for ph in(1601')[0])
b0=np.zeros(2250);ok=np.zeros(2250,bool)
for p,L,w in pickle.load(open('final_ab.pkl','rb')):
    if p+5+L>2250:continue
    b0[p]=L+1
    if w and w[2]<9:b0[p+4:p+4+L]=list(w[0].encode());ok[p:p+5+L]=1
best=[]
for r in np.arange(8.81,8.83,.001):
    for ph in np.arange(1602,1610,.25):
        y=samp(ph,r).reshape(-1)[:2250]+128;best.append((((y-b0)[ok]**2).mean()**.5,round(r,4),round(ph,2)))
best.sort();print(best[:4]);_,r,ph=best[0]
y=samp(ph,r).reshape(-1)+128;g=np.polyfit(y[:2250][ok],b0[ok],1);y=y*g[0]+g[1];e=(y[:2250]-b0)[ok];print(g,'sd %.2f'%e.std(),[(round(e[i:i+300].std(),1)) for i in range(0,len(e)-200,300)])
np.save('0ab3.npy',y)
z=y[2230:2230+28*36]
for s in range(2245,2245+28*34,28):print(s,y[s:s+28].round().astype(int))
