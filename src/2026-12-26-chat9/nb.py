import json,glob,os,datetime as D
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
SL={'TW':'03:31 04:15 05:00 05:53 06:46 07:39 09:25 11:11 12:04 12:57 13:50 14:43 15:36 16:29 17:22 18:15 19:08 20:01 20:54 21:47'.split(),'RJ':'06:19 07:12 08:05 08:58 12:30 13:23 14:16 16:55 17:48 18:41 19:34 21:20'.split()}
import time
N={};PG=[]
for f in sorted(glob.glob(R+'*'),key=os.path.getmtime):
    if time.time()-os.path.getmtime(f)>6000: continue
    try:d=json.load(open(f))[0]
    except Exception: continue
    if 'edges' in d:
        PG.append((d['edges'][-1]['node']['dueAt'],d['pageInfo']['hasNextPage'],d['pageInfo']['endCursor']))
        for e in d['edges']:N[e['node']['id']]=e['node']
Q=[]
for n in N.values():
    if n['status']!='scheduled':continue
    t=D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
    Q.append((CH[n['channelId']],t,((n['assets'] or [{}])[0].get('image') or {}).get('altText') or n['text'],n['id']))
m=lambda s:int(s[:2])*60+int(s[3:])
if __name__=='__main__':
    for p in PG:print(p)
    for c in('TW','RJ'):
        for i in range(14):
            d=D.date(2026,12,24)+D.timedelta(i);t=sorted(x[1].strftime('%H:%M') for x in Q if x[0]==c and x[1].date()==d)
            print(c,d,len(t),'open:',*[s for s in SL[c] if all(abs(m(s)-m(x))>20 for x in t)])
    for c in('TW','RJ'):
        for x in sorted(Q):
            if x[0]==c and x[1]>D.datetime(2026,12,24,12): print(c,x[1].strftime('%d %H:%M'),x[2][:75].replace('\n',' '))
    print([x[1].strftime('%d %H:%M') for x in sorted(Q) if x[0]=='IG'])
