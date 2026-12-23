import json,glob,datetime as D
from q import Q
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
N={}
for i in('01PQep8W','0121Fz8K','015iiW3c','01NBqojj','01VmN8Gh'):
    for e in json.load(open(glob.glob(R+f'*{i}*')[0]))[0]['edges']:N[e['node']['id']]=e['node']
old={r['id']:r for c in Q for r in Q[c]};F=json.load(open('final.json'));bad=0
loc=lambda n:D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
for k,v in F.items():
    n=N.get(k)
    if not n or loc(n).isoformat()!=v[1] or n['text']!=old[k]['x'] or len(n['assets'])<1: bad+=1;print('BAD',k,v)
print('moved',len(F),'bad',bad)
print('NEW since pull:',[(CH.get(n['channelId'],n['channelService']),loc(n).strftime('%m%d %H%M'),(n['assets'][0]['image']['altText'] if n['assets'] and n['assets'][0]['image'] else '')[:60] or n['text'][:60]) for k,n in N.items() if k not in old and n['channelId'] in CH])
print('GONE:',[(k,r['t'],r['a'][:50]) for k,r in old.items() if k not in N and r['t']>D.datetime(2026,12,25)])
for c in('TW','RJ','IG'):
    L=sorted((loc(n),k) for k,n in N.items() if CH.get(n['channelId'])==c);d={}
    for x in L:d[x[0].strftime('%m-%d')]=d.get(x[0].strftime('%m-%d'),0)+1
    print(c,d)
    for x,y in zip(L,L[1:]):
        if (y[0]-x[0]).total_seconds()<1200: print('COLL',c,x,y,N[x[1]]['text'][:50],'|',N[y[1]]['text'][:50])
