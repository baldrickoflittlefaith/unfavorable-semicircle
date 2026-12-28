from lib import *
for S in ('3','9','10'):
    x=colours(S)
    for k in range(4 if S!='10' else 2):
        y,t=known(S,k); W=WIDTH[S]; i=np.arange(len(t)); print(S,k,len(y),'lost',t.max()-t.min()+1-len(t),'order: median displacement %.1f'%np.median(abs(np.argsort(np.argsort(t))-i)),'true places score %.3f'%straight(y,np.argsort(np.argsort(t,kind='stable')),W,np.ones(len(y),bool)) if 0 else '')
        inv=np.argsort(t); print('   score of the true layout, true order: %.3f'%straight(y[inv],t[inv]-t.min(),W,np.ones(len(y),bool)),'; as posted %.3f'%straight(y,i,W,np.ones(len(y),bool)))
