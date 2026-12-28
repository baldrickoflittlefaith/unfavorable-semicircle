"""hidden.py new NET | present | table : hidden scores of all three methods on known cases, beside their right pairs"""
from season import *
def cases():
    from baseline import jobs
    for k,x,t in jobs():
        if k.endswith('-0.1') and (k[:5]=='brill' or k[5:8]<'t10'): yield k,x,t
w=sys.argv[1]; os.makedirs(T2+'/hid',exist_ok=True)
if w=='table':
    T=[]
    for k,x,t in cases():
        a=np.load(f'{T2}/new/{k}.npz')['pos']; b=np.load(f'{T2}/base/{k}.npz'); h=np.arange(len(x))%5==2; u=[np.load(f'{T2}/hid/{k}-{v}.npz') for v in ('new','present')]; hs=[straight(x,p,100,h) for p in (u[0]['p'],u[1]['new'],u[1]['old'],np.sort(t)-t.min())]; ps=[score(p,t,100)[1] for p in (a,b['new'],b['old'])]; T.append(hs+ps); print(k,'hidden: new method %.3f, new program %.3f, old program %.3f, true places %.3f | right pairs %.2f %.2f %.2f'%tuple(T[-1]))
    T=np.array(T); print('means',T.mean(0).round(3)); print('best hidden score has most right pairs: %d of %d'%((T[:,:3].argmax(1)==T[:,4:].argmax(1)).sum(),len(T)))
else:
    if w=='new': net=getnet(sys.argv[2])
    else: import present
    for k,x,t in cases():
        f=f'{T2}/hid/{k}-{w}.npz'; h=np.arange(len(x))%5==2
        if os.path.exists(f): continue
        if w=='new': np.savez(f,p=everything(net,x,100,hid=h)[0])
        else: np.savez(f,new=present.new(x,100,hid=h),old=present.old(x,100,hid=h))
