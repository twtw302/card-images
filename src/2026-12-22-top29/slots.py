import json,glob,datetime as D,sys
N={}
for f in glob.glob('/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/*.txt'):
    try: d=json.load(open(f))[0]
    except Exception: continue
    for e in d.get('edges',[]):
        n=e['node']; N[n['id']]=n
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
SL={'TW':'03:31 04:15 05:00 05:53 06:46 07:39 09:25 11:11 12:04 12:57 13:50 14:43 15:36 16:29 17:22 18:15 19:08 20:01 20:54 21:47'.split(),'RJ':'06:19 07:12 08:05 08:58 12:30 13:23 14:16 16:55 17:48 18:41 19:34 21:20'.split()}
O={}
for n in N.values():
    c=CH.get(n['channelId'])
    if not c or n['status']!='scheduled': continue
    t=D.datetime.fromisoformat(n['dueAt'].replace('Z','+00:00')).replace(tzinfo=None)-D.timedelta(hours=6)
    a=((n['assets'] or [{}])[0].get('image') or {}).get('altText') or n['text']
    O.setdefault((c,str(t.date())),[]).append((t.strftime('%H:%M'),a[:58].replace('\n',' '),n['id']))
if __name__=='__main__':
    print(len(N),max(k[1] for k in O))
    for c in('TW','RJ'):
        for i in range(0,24):
            d=str(D.date(2026,12,23)+D.timedelta(i)); o=sorted(O.get((c,d),[])); m=lambda s:int(s[:2])*60+int(s[3:])
            op=[s for s in SL[c] if all(abs(m(s)-m(x[0]))>20 for x in o)]
            print(f'== {c} {d} n={len(o)} OPEN {" ".join(op)}')
            if len(sys.argv)>1 and i<14: print('   '+' | '.join(f'{x[0]} {x[1][:44]}' for x in o))
