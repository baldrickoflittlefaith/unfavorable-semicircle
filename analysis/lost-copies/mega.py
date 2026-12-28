"""Lists a public MEGA link without opening an account: names and sizes only, nothing is downloaded. --folders names folders too.
python3 -I mega.py LINK...   Uses the openssl program for AES."""
import sys,re,json,base64,subprocess,urllib.request,time
def b64(s): s=s.replace('-','+').replace('_','/').replace(',',''); return base64.b64decode(s+'='*(-len(s)%4))
def aes(mode,key,data,iv=None):
    c=['openssl','enc','-d','-aes-128-'+mode,'-K',key.hex(),'-nopad']
    if iv is not None: c+=['-iv',iv.hex()]
    return subprocess.run(c,input=data,capture_output=True,check=True).stdout
xor=lambda a,b:bytes(x^y for x,y in zip(a,b))
def attr(a,k):
    d=b64(a); d=d[:len(d)//16*16]; t=aes('cbc',k,d,bytes(16)).split(b'\0')[0].decode('utf-8','replace')
    return json.loads(t[4:])['n'] if t.startswith('MEGA{') else '?'
def api(q,n=''):
    r=urllib.request.Request('https://g.api.mega.co.nz/cs?id=1'+n,json.dumps([q]).encode(),{'Content-Type':'application/json','User-Agent':'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(r,timeout=120))
for u in [a for a in sys.argv[1:] if a[0]!='-']:
    m=re.search(r'#(F?)!([^!]+)!(.+)$',u) or re.search(r'/(folder|file)/([^#]+)#(.+)$',u)
    kind,h,key=m.groups(); fold=kind in('F','folder'); key=b64(key)
    print('##',u.split('#')[0],h)
    try:
        if not fold:
            r=api({'a':'g','p':h}); 
            if isinstance(r[0],int): print('answer',r[0]); continue
            print(r[0]['s'],attr(r[0]['at'],xor(key[:16],key[16:])),sep='\t')
        else:
            r=api({'a':'f','c':1,'r':1},'&n='+h)
            if isinstance(r,int) or isinstance(r[0],int): print('answer',r); continue
            ns={}
            for n in r[0]['f']:
                name='?'
                for part in n['k'].split('/'):
                    try:
                        k=aes('ecb',key,b64(part.split(':')[1])); name=attr(n['a'],xor(k[:16],k[16:32]) if n['t']==0 else k[:16])
                    except Exception: pass
                    if name!='?': break
                ns[n['h']]=(n['p'],name,n)
            def path(h):
                p=[]
                while h in ns: p.append(ns[h][1]); h=ns[h][0]
                return '/'.join(reversed(p))
            for h,(p,name,n) in ns.items():
                if n['t']==0 or '--folders' in sys.argv: print(n.get('s','folder'),time.strftime('%Y-%m-%d',time.gmtime(n['ts'])),path(h),sep='\t')
    except Exception as e: print('error',type(e).__name__,e)
    time.sleep(1.5)
