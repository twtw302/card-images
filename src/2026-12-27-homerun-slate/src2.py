import pickle,re,glob,os,collections,statistics as S
R=pickle.load(open('J.pkl','rb'))
T=[]
for f in glob.glob('/home/claude/card-images/src/**/*',recursive=True)+glob.glob('/home/claude/card-images/archive/**/*',recursive=True)+glob.glob('/home/claude/*/**/*',recursive=True):
    if os.path.isfile(f) and f.endswith(('.md','.json','.py','.csv','.txt')) and os.path.getsize(f)<3e6 and 'posts.json' not in f and 'all.json' not in f and '/yr/' not in f and '/hs/' not in f and '/mb/' not in f and 'sent' not in f and 'tw.json' not in f:
        try:T.append((f,open(f).read()))
        except Exception:pass
print(len(T))
n=0
for r in R:
    if r['srcg']!='OWN/none' or r['t'].strftime('%Y-%m-%d')<'2026-11-24':continue
    t=re.sub(r'^[^A-Za-z0-9$"]+','',r['text']);t=t.split('\n')[0][:55]
    if len(t)<25:continue
    t2=t.encode('ascii','backslashreplace').decode()
    ids=[];paths=[]
    for f,b in T:
        i=b.find(t)
        if i<0 and t2!=t:i=b.find(t2)
        if i>=0:
            paths.append(f);m=re.findall(r'(?:TW|RJ|TWTW)-2026\d{4}-[A-Z]+-?[A-Z0-9]*',b[max(0,i-1500):i]);
            if m:ids.append(m[-1])
    if ids or paths:
        n+=1;c=collections.Counter(ids).most_common(1)[0][0] if ids else ''
        p=' '.join(paths)
        r['cid']=c or '?';
        import join
        g=join.cls(c,'') if c else ('REFRESH' if re.search(r'-b/|-c/|top29|clear37|r8|listicles',p) else 'CHAT')
        r['srcg']=g;r['path']=paths[0]
pickle.dump(R,open('J2.pkl','wb'));print('found',n)
for pg in('TW','RJ'):
    for a,b in(('2026-11-24','2026-12-13'),('2026-12-13','2026-12-26')):
        q=[r for r in R if r['pg']==pg and a<=r['t'].strftime('%Y-%m-%d')<b];print(pg,a,b,len(q))
        for g in('REFRESH','CHAT','SLATE','EVENT','OWN/none'):
            v=[r for r in q if r['srcg']==g]
            if v:print('  %-9s n%3d medx %.2f hits %d (%.0f%%) >=8x %.0f%% stall %.0f%% med %d'%(g,len(v),S.median(r['x'] for r in v),sum(r['imp']>=250000 for r in v),100*sum(r['imp']>=250000 for r in v)/len(v),100*sum(r['x']>=8 for r in v)/len(v),100*sum(r['imp']<7000 for r in v)/len(v),S.median(r['imp'] for r in v)))
