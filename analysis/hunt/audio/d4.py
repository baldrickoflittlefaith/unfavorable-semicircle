exec(open('d1.py').read().split('its=[]')[0])
np.set_printoptions(linewidth=220,precision=3,suppress=True)
# levels & active spans
for m,o in d.items():
    if 15 not in o['seasons'] :continue
    a=o['a'];
    for c in range(a.shape[1]):
        x=a[:,c]; e=np.nonzero(np.abs(x)>0.012)[0]
        h,ed=np.histogram(x[e[0]:e[-1]],bins=400,range=(-1.2,1.2));t=np.argsort(-h)[:3]
        print(m[:8],c,o['label'][:12],'start',e[0],'end',e[-1],'active',e[-1]-e[0]+1,'/160=%.2f'%((e[-1]-e[0]+1)/160),'modes',[(round((ed[i]+ed[i+1])/2,3),round(h[i]/h.sum(),2)) for i in t],'filelen',len(x))
