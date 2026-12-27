from fam import *
import sys
rec=[i for i,r in enumerate(A) if r['t'].strftime('%Y-%m-%d')>='2026-12-05' and (r.get('st')!='draft')]
def near(i,k=2):
    s=np.asarray((V[rec]@V[i].T).todense()).ravel()
    o=[j for j in np.argsort(-s)[:12] if rec[j]!=i and A[rec[j]]['pg']==A[i]['pg']][:k]
    return [(s[j],A[rec[j]]) for j in o]
def pr(i):
    r=A[i];F=fam(i,.38);runs=sorted([A[j] for j,_ in F if A[j]['imp']],key=lambda q:q['t'])
    print('* %s %s | %s'%(r['pg'],(r.get('h') or r['hl'] or r['text'])[:80].replace('\n',' '),' '.join('%s:%dk/%.0fx'%(q['t'].strftime('%m%d'),q['imp']/1000,q['x']) for q in runs[-6:])))
    for s,q in near(i):print('      %.2f %s%s %s'%(s,'Q' if q['srcg']=='Q' else '',q['t'].strftime('%m-%d'),(q['hl'] or q['text'])[:95].replace('\n',' ')))
print('### hot window: sent 11-18..12-09, x>=6')
for pg in('TW','RJ'):
    for i in sorted([i for i,r in enumerate(A) if r['pg']==pg and '2026-11-14'<=r['t'].strftime('%Y-%m-%d')<='2026-12-09' and r['x']>=(7 if pg=='TW' else 9)],key=lambda i:-A[i]['x']):pr(i)
