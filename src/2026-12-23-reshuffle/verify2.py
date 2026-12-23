import json,glob,os,datetime as D
from q import Q
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
N={}
for f in sorted(glob.glob(R+'*'),key=os.path.getmtime)[-25:]:
    d=json.load(open(f))[0]
    if 'edges' not in d: continue
    print(os.path.basename(f)[:16],len(d['edges']),d['pageInfo']['hasNextPage'])
    for e in d['edges']:N[e['node']['id']]=e['node']
old={r['id']:r for c in Q for r in Q[c]};F=json.load(open('final.json'));bad=0
loc=lambda n:D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
for k,v in F.items():
    n=N.get(k)
    if not n or loc(n).isoformat()!=v[1] or n['text']!=old[k]['x']: bad+=1;print('BAD',k,v,n and loc(n))
print('moved',len(F),'bad',bad)
print('queue-mode:',[(CH.get(n['channelId']),str(loc(n))[5:16],k) for k,n in N.items() if n['shareMode']=='addToQueue'])
for k,n in N.items():
    if k in old and k not in F and loc(n)!=old[k]['t']: print('shift',CH[n['channelId']],old[k]['t'],loc(n),k,n['text'][:50])
    if k not in old and n['channelId'] in CH: print('new',CH[n['channelId']],loc(n),k,(n['assets'][0]['image']['altText'] if n['assets'] else n['text'])[:60])
for c in('TW','RJ','IG'):
    L=sorted((loc(n),k) for k,n in N.items() if CH.get(n['channelId'])==c);d={}
    for x in L:d[x[0].strftime('%m-%d')]=d.get(x[0].strftime('%m-%d'),0)+1
    print(c,d)
    for x,y in zip(L,L[1:]):
        if (y[0]-x[0]).total_seconds()<1200: print('COLL',c,x,y)
