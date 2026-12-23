import json,re,csv,glob,datetime as D
from q import Q
H=json.load(open('/home/claude/yr/all.json'));H=H if isinstance(H,list) else list(H.values())
print('hist max',max(h['t'] for h in H))
led={}
for f in glob.glob('/home/claude/card-images/src/**/*.csv',recursive=True)+glob.glob('/home/claude/**/ledger*.csv',recursive=True):
    try:
        for r in csv.DictReader(open(f)):
            if r.get('buffer_post_id'): led[r['buffer_post_id']]=r
    except Exception as e: pass
print('ledger rows',len(led))
W=lambda s:set(re.findall(r"[a-z]{4,}|\d[\d,.]+",s.lower().split('#thewaystowealth')[0]))
cut='2026-11-20'
P={'TW':'TWTW','RJ':None}
print(set(h['page'] for h in H))
HH=[(h['page'],h['t'],W(h['text']),h['text'][:80].replace('\n',' ')) for h in H if h['t']>cut and len(h['text'])>200]
T=re.compile(r"[^.\n]*\b(this (?:year|week|month|morning|weekend)|last (?:year|week|month)|next (?:year|month|week)|today|yesterday|tomorrow|new year|christmas|holiday|january|december|starting now|just (?:took|started)|already|right now|now in effect|days? left|this version|days ago)\b[^.\n]*",re.I)
for c in('TW','RJ'):
    pg=[p for p in set(h[0] for h in HH) if (p=='TWTW')==(c=='TW')]
    for r in Q[c]:
        if not(r['t']>=D.datetime(2027,1,3) or r['id'][-5:] in ('6d918','a09da','af8de','03162','dee76','e453e','4fe5d')): continue
        L=led.get(r['id'],{});w=W(r['x'])
        s=sorted(((len(w&h[2])/max(1,min(len(w),len(h[2]))),h[1][:10],h[3]) for h in HH if h[0] in pg),reverse=True)[:2]
        print('\n##',c,r['t'].strftime('%m-%d %H:%M'),r['id'][-5:],r['a'][:70],'| KEY',L.get('promise_key','-'),'|',(L.get('note') or '')[:170])
        for a in s:
            if a[0]>.42: print('    past %.2f %s %s'%a)
        b=r['x'].split('#thewaystowealth')[0]
        for m in T.finditer(b): print('    >',m.group(0).strip()[:210])
