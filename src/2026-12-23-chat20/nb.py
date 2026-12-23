import json,glob,datetime as D
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
N={}
import os
for f in sorted(glob.glob(R+'*'),key=os.path.getmtime)[-6:]:
    try:d=json.load(open(f))[0]
    except Exception: continue
    if 'edges' in d:
        print(os.path.basename(f)[:20],len(d['edges']),d['edges'][-1]['node']['dueAt'],d['pageInfo']['hasNextPage'],d['pageInfo']['endCursor'])
        for e in d['edges']:N[e['node']['id']]=e['node']
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
Q=[]
for n in N.values():
    if n['status']!='scheduled':continue
    t=D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
    Q.append((CH[n['channelId']],t,((n['assets'] or [{}])[0].get('image') or {}).get('altText') or n['text']))
PL='''TW-20261223-CHT-HEALTHAGES 2026-12-27 13:50
TW-20261223-CHT-UTMAAGE 2026-12-25 14:43
TW-20261223-CHT-MEDCOUPLE 2026-12-28 13:50
TW-20261223-CHT-CARTAX 2026-12-25 18:15
TW-20261223-CHT-LTCYEARS 2026-12-30 20:54
TW-20261223-CHT-DOCQ4 2026-12-31 06:46
TW-20261223-CHT-TRUMPDIV 2027-01-01 20:01
TW-20261223-RER-JOINT 2026-12-29 14:43
TW-20261223-RER-MEDIGAP 2027-01-02 17:22
TW-20261223-RER-WILLTRUST 2026-12-31 13:50
TW-20261223-RER-STAYHOME 2026-12-29 05:00
RJ-20261223-CHT-JEWELRY 2026-12-29 07:12
RJ-20261223-CHT-SPOUSECREDIT 2026-12-29 08:58
RJ-20261223-CHT-PAYAPPS 2026-12-30 16:55
RJ-20261223-CHT-APPRAISAL 2026-12-30 18:41
RJ-20261223-CHT-IRSINTEREST 2026-12-30 21:20
RJ-20261223-RER-WEDDING 2026-12-31 08:05
RJ-20261223-CHT-STATEREFUND 2026-12-31 16:55
RJ-20261223-CHT-HOBBYLOSS 2027-01-01 13:23
RJ-20261223-CHT-CLOSING 2027-01-02 08:05'''
if __name__=='__main__':
    P=[l.split() for l in PL.split('\n')]
    A=Q+[(k[:2],D.datetime.fromisoformat(d+'T'+t),'** '+k) for k,d,t in P]
    for k,d,t in P:
        w=D.datetime.fromisoformat(d+'T'+t); c=sorted(x for x in A if x[0]==k[:2]); i=[j for j,x in enumerate(c) if x[2]=='** '+k][0]
        print('\n>>',k,w)
        for x in (c[max(0,i-1)],c[min(len(c)-1,i+1)]): print('   ',x[1].strftime('%d %H:%M'),x[2][:110].replace('\n',' '))
    print([x[1].strftime('%d %H:%M') for x in sorted(Q) if x[0]=='IG'])
