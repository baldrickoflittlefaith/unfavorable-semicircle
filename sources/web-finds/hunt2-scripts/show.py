import sys,re,glob,os
O='/path/to/unfavorable-semicircle/sources/web-finds/reddit-wayback/'
lo,hi=int(sys.argv[1],36),int(sys.argv[2],36);mx=int(sys.argv[3]) if len(sys.argv)>3 else 600
for f in sorted(glob.glob(O+'*.md'),key=lambda p:int(os.path.basename(p)[:-3],36)):
    i=os.path.basename(f)[:-3]
    if not lo<=int(i,36)<=hi: continue
    t=open(f).read()
    t=re.sub(r'(?m)^\s*(Reply|reply|Report|more replies|more reply|•|Source:.*|r/UnfavorableSemicircle · |Share|Award)\s*$','',t)
    t=re.sub(r'(?m)^(\s*)- (.*?) · u/(\S+) · .*\n\s*\3\s*$',r'\1- \3:',t)
    t=re.sub(r'\n\s*\n+','\n',t)
    print('=== '+i);print('\n'.join(l[:mx] for l in t.split('\n')))
