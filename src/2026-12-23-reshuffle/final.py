import json,re,csv,glob,datetime as D
from q import Q
M=json.load(open('moves.json'));by={r['id'][-5:]:r for c in Q for r in Q[c]}
t={k:D.datetime.fromisoformat(v[1]) for k,v in M.items()}
a,b=by['bd82f']['id'],by['0d52f']['id'];t[a],t[b]=t[b],t[a]
t[by['a5c6d']['id']]=D.datetime(2027,1,3,12,4)
W=lambda s:set(re.findall(r"[a-z]{4,}|\d[\d,.]+",s.lower().split('#thewaystowealth')[0]))
FB={r['id']:r for c in('TW','RJ') for r in Q[c]}
IG=Q['IG'];used=[]
pairs=[]
for k in t:
    w=W(FB[k]['x'])
    if len(FB[k]['x'])<250: continue
    s=max(((len(w&W(i['x']))/max(1,len(w|W(i['x']))),i) for i in IG),key=lambda z:z[0])
    if s[0]>.6: pairs.append((k,s[1]));print('IG pair %.2f'%s[0],FB[k]['a'][:45],'|',s[1]['t'],'->',t[k])
mvd={i['id'] for _,i in pairs};occ=[i['t'] for i in IG if i['id'] not in mvd]
for k,i in sorted(pairs,key=lambda p:t[p[0]]):
    for dl in (30,40,50,60,70,80,25,90,100,110,120,150,180):
        x=t[k]+D.timedelta(minutes=dl)
        if 5*60<=x.hour*60+x.minute<=22*60+15 and all(abs((x-o).total_seconds())>=1500 for o in occ): break
    else:
        x=(t[k]+D.timedelta(hours=8)).replace(minute=5)
        while any(abs((x-o).total_seconds())<1500 for o in occ): x+=D.timedelta(minutes=30)
    occ.append(x);t[i['id']]=x
A={r['id']:(c,r) for c in Q for r in Q[c]}
json.dump({k:[A[k][0],v.isoformat(),A[k][1]['t'].isoformat(),(A[k][1]['a'] or A[k][1]['x'])[:80]] for k,v in t.items()},open('final.json','w'),indent=1)
print(len(t))
# checks
for c in Q:
    L=sorted((t.get(r['id'],r['t']),r) for r in Q[c] if r['id'][-5:]!='aa8b4') if False else sorted([(t.get(r['id'],r['t']),r['id']) for r in Q[c] if r['id'][-5:]!='aa8b4'])
    n={}
    for x,y in zip(L,L[1:]):
        if (y[0]-x[0]).total_seconds()<1200: print('COLL',c,x,y)
    for x in L: n[str(x[0].date())[5:]]=n.get(str(x[0].date())[5:],0)+1
    print(c,n)
led={}
for f in glob.glob('/home/claude/card-images/src/**/*.csv',recursive=True):
    try:
        for r in csv.DictReader(open(f)):
            if r.get('buffer_post_id'): led[r['buffer_post_id']]=r
    except Exception: pass
rf={}
for r in Q['TW']:
    x=t.get(r['id'],r['t']);l=led.get(r['id'],{});s=str(x.date())[5:]
    k='R' if 'REFRESH' in (l.get('note') or '') or l.get('family')=='refresh' or 'RER' in (l.get('card_id') or '') else ('n' if l else '?')
    rf.setdefault(s,{}).setdefault(k,0);rf[s][k]+=1
print(rf)
print('IG'); 
for k,i in pairs: print(t[k].strftime('%m%d %H%M'),t[i['id']].strftime('%m%d %H%M'),i['a'][:50])
print('\n'.join(f"{A[k][0]} {k} {v:%Y-%m-%dT%H:%M}:00-06:00" for k,v in sorted(t.items(),key=lambda z:(A[z[0]][0],z[1]))))
