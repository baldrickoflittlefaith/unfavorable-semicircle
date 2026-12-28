from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import os,re,hashlib,csv
W=PROJECT + '/sources/web-finds';S='/tmp/work/wf'; src={}
for l in list(open(S+'/all.list'))+list(open(S+'/all2.list')):
    d,ts,u,n=l.split()[:4]; src[f'{d}/{n}']=f'https://web.archive.org/web/{ts}/{u}'
for l in list(open(S+'/tw.list')): 
    ts,u,n=l.split()[:3]; src['twitter-wayback/'+n]=f'https://web.archive.org/web/{ts}/{u}'
for l in open(S+'/tomasf.list'): ts,u,n=l.split()[:3]; src.setdefault('tomasf.se/'+n,f'https://web.archive.org/web/{ts}/{u}')
for l in open(S+'/site.list'): ts,u,n=l.split()[:3]; src.setdefault('unfavorablesemicircle.com/'+n,f'https://web.archive.org/web/{ts}/{u}')
desc=[('google-sheets/1v8QM','Community database export, 23 Feb 2016: all 48,262 numbered non-BRILL videos with ids and upload times','https://docs.google.com/spreadsheets/d/1v8QMBkjsxCse_YTTr43XZuveiKoI1WFXkir3EXdn5Kk'),
('google-sheets/nonbrill_','Table extracted by us from the sheet above','derived'),
('google-sheets/1ybo','EL tweet ids with millisecond times, datacentre and worker numbers','https://docs.google.com/spreadsheets/d/1ybo7GoWaon-CBw5lc54KZdvnplkk22WStMeeRolJx4Y'),
('github-melezov/gist','Averaged colour of each non-BRILL video, keyed by dot position','https://gist.github.com/melezov/13912f3bb947525b17fc'),('github-melezov/Non','Averaged frame of each of 48,249 non-BRILL videos','https://github.com/melezov/ufsc-lock'),
('youtube-reuploads/play','Playlist listing of UFSC reuploads','https://www.youtube.com/playlist?list=PLlgeX00vh0fiaQhA75L3Q95AUXmKkYsFk'),
('reddit/lost_brill_tr','Letters heard live in 149 lost BRILL videos, collected by us from Reddit comments','derived; r/UnfavorableSemicircle'),('reddit/dropbox','Merged averages image','https://www.dropbox.com/sh/sism3qlzenj36ak/ and /s/5oc56i4tw5zprj0/'),('reddit/all_thread','Addresses of 709 subreddit threads','r/UnfavorableSemicircle via redlib'),
('lost_brill_ids','Ids of videos absent from our first-channel set, collected by us','derived'),('blogspot/','Feed of an interpretation blog, 8 posts','https://unfavorable-semicircle.blogspot.com'),
('unfavorablesemicircle.com/extracted','Table extracted by us from the saved database pages','derived')]
seen={};rm=0;out=[]
for r,_,fs in os.walk(W):
    for f in sorted(fs):
        p=os.path.join(r,f);k=os.path.relpath(p,W)
        if k=='INDEX.tsv': continue
        h=hashlib.md5(open(p,'rb').read()).hexdigest()
        if h in seen and r.split('/')[-1] in('tomasf.se','unfavorablesemicircle.com'): os.remove(p); rm+=1; continue
        seen[h]=1; a=src.get(k,'');t=''
        for pre,d,ad in desc:
            if k.startswith(pre): t,a=d,ad
        if not t:
            if k.startswith('reddit/threads/'): i=f[:-3]; a='https://www.reddit.com/r/UnfavorableSemicircle/comments/'+i; t='Thread text: '+open(p).readline().strip('# \n')
            elif k.startswith('imgur/'): a='https://i.imgur.com/'+f; t='Image linked from the subreddit'
            elif k.startswith('pastebin/'): a='https://pastebin.com/'+f[:-4]; t='Community script (never run)'
            elif k.startswith('youtube-reuploads/'): a='https://www.youtube.com/watch?v='+f[:11]; t='Reupload by a third party, see its info.json'
            elif k.startswith('twitter-wayback/'): t='Saved tweet JSON from December 2017' if f.endswith('json') else 'Saved Twitter page'
            elif k.startswith('youtube-wayback'): t='Saved YouTube channel page'
            elif k.startswith('google-plus'): t='Saved Google+ page'
            elif k.startswith('tomasf.se'): t='File from the vanished tomasf.se site'
            else: t='Saved page of the old community database or wiki'
        out.append((k,a,'2026-12-23',t))
with open(W+'/INDEX.tsv','w') as f:
    f.write('file\toriginal_address\tdate_found\twhat\n'); [f.write('\t'.join(x)+'\n') for x in sorted(out)]
print(len(out),rm,[x[0] for x in out if not x[1]][:10])
