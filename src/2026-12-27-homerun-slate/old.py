import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from elig import *
for pg,lo in(('TW',480000),('RJ',250000)):
    seen=set();n=0
    for i in sorted([i for i,r in enumerate(A) if r['pg']==pg and r['imp']>=lo and r['x']>=9],key=lambda i:-A[i]['imp']):
        if i in seen:continue
        F=fam(i,.38);seen|={j for j,_ in F}
        if max(A[j]['t'] for j,_ in F).strftime('%Y-%m-%d')>='2026-11-14':continue
        q=near(i,2)
        r=A[i];runs=sorted([A[j] for j,_ in F if A[j]['imp']],key=lambda q:q['t'])
        t=(r.get('h') or r['text'])[:75].replace('\n',' ')
        print('*%s %s|%s || %s'%(pg,t,' '.join('%s:%dk/%.0fx'%(z['t'].strftime('%m%d'),z['imp']/1000,z['x']) for z in runs[-4:]),' ; '.join('%.2f %s%s %s'%(s,'Q' if z['srcg']=='Q' else '',z['t'].strftime('%m-%d'),(z['hl'] or z['text'])[:60].replace('\n',' ')) for s,z in q)))
