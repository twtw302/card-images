import json,glob,datetime as D,sys
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
F=['01SPsq6p','012T9nYA','01NuKvgv','01JVc5dJ','01L8cfZh']
N={}
for i in F:
    d=json.load(open(glob.glob(R+f'*{i}*')[0]))[0]
    print(i,len(d['edges']),d['pageInfo']['hasNextPage']) if __name__=='__main__' else 0
    for e in d['edges']: N[e['node']['id']]=e['node']
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
SL={'TW':'03:31 04:15 05:00 05:53 06:46 07:39 09:25 11:11 12:04 12:57 13:50 14:43 15:36 16:29 17:22 18:15 19:08 20:01 20:54 21:47'.split(),'RJ':'06:19 07:12 08:05 08:58 12:30 13:23 14:16 16:55 17:48 18:41 19:34 21:20'.split()}
O={};m=lambda s:int(s[:2])*60+int(s[3:])
for n in N.values():
    if n['status']=='draft': continue
    t=D.datetime.fromisoformat((n['sentAt'] or n['dueAt'])[:19])-D.timedelta(hours=6)
    a=((n['assets'] or [{}])[0].get('image') or {}).get('altText') or n['text']
    O.setdefault((CH[n['channelId']],str(t.date())),[]).append((t.strftime('%H:%M'),a.replace('\n',' '),n['id'],n['text']))
def op(c,d): return [s for s in SL[c] if all(abs(m(s)-m(x[0]))>20 for x in O.get((c,d),[]))]
if __name__=='__main__':
    for c in('TW','RJ'):
        for i in range(0,11):
            d=str(D.date(2026,12,23)+D.timedelta(i));o=sorted(O.get((c,d),[]))
            print('==',c,d,len(o),'OPEN',len(op(c,d)),*op(c,d))
            if len(sys.argv)>1: print('   '+' | '.join(x[0]+' '+x[1][:60] for x in o))
