import glob,re,sys,urllib.parse
seen={};
for f in sorted(glob.glob('trees/*.txt')):
    for l in open(f,errors='replace'):
        try:r,a,p=l.rstrip('\n').split('\t')
        except:continue
        if not p.endswith(('.uasset',)):continue
        if p.startswith('"'):continue
        sha=a.split()[2]
        b=p.split('/')[-1]
        if re.match(r'(T|M|MI|SM|SK|A|S|P|MF|ML|PT|MM|MIC|Mat|Tex|Tut|FX)_',b,re.I) or re.search(r'/(Textures?|Materials?|Mesh(es)?|Audio|Sounds?|Shapes|Architecture|Props|Particles|HDRI|MaterialLayers|Music)/',p,re.I) or re.search(r'(_D|_N|_M|_Mat|_Physics|_PhysicsAsset|_Skeleton)\.uasset$',b,re.I):continue
        if sha not in seen:seen[sha]=(r,p)
print(len(seen),file=sys.stderr)
for s,(r,p) in seen.items():print(s,'https://raw.githubusercontent.com/%s/HEAD/%s'%(r,urllib.parse.quote(p)))
