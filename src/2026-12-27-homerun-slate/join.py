import csv,glob,pickle,re
import load
R=pickle.load(open('R.pkl','rb'));L={}
def add(f):
    try:
        for r in csv.DictReader(open(f,newline='')):
            b=r.get('buffer_post_id') or r.get('buffer_id') or ''
            b=b.replace('FB ','').split(';')[0].strip()
            if b and (r.get('headline') or r.get('card_id')):L[b]=(r.get('card_id')or'',r.get('headline')or'',r.get('test_id')or r.get('note')or'',r.get('promise_key')or'')
    except Exception as e:pass
for f in glob.glob('/home/claude/card-images/src/**/*.csv',recursive=True):add(f)
add('/home/claude/hs/ledger.csv')
if glob.glob('ledger-working.csv'):add('ledger-working.csv')
def cls(c,n):
    if not c:return 'OWN/none'
    if re.search(r'RER|RPK|-RF|RF\d|R8',c) or 'REFRESH' in n:return 'REFRESH'
    if re.search(r'ADO',c):return 'OWN/none'
    if re.search(r'EVT|PK-E|PKA',c):return 'EVENT'
    if re.search(r'SL|PK|CHT-S\d|CHAT-|CHT-P\d|-S\d',c):return 'SLATE'
    return 'CHAT'
for r in R:
    c,h,n,k=L.get(r['id'],('','','',''));r['cid']=c;r['key']=k
    r['hl']=h or r['h'] or re.sub(r'^Card titled ','',r['alt'])[:95]
    r['srcg']=cls(c,n)
pickle.dump(R,open('J.pkl','wb'))
if __name__=='__main__':
    import collections,statistics as S,datetime as D
    print(len(L))
    for pg in('TW','RJ'):
        for a,b in(('2026-11-24','2026-12-13'),('2026-12-13','2026-12-26')):
            q=[r for r in R if r['pg']==pg and a<=r['t'].strftime('%Y-%m-%d')<b]
            print(pg,a,b,len(q))
            for g in('REFRESH','CHAT','SLATE','EVENT','OWN/none'):
                v=[r for r in q if r['srcg']==g]
                if v:print('  %-9s n%3d medx %.2f meanx %.2f hits250 %d (%.0f%%) stall %.0f%% med %d'%(g,len(v),S.median(r['x'] for r in v),S.mean(r['x'] for r in v),sum(r['imp']>=250000 for r in v),100*sum(r['imp']>=250000 for r in v)/len(v),100*sum(r['imp']<7000 for r in v)/len(v),S.median(r['imp'] for r in v)))
