from fam import *
import statistics as S
P={'TW':[],'RJ':[]}
idx={}
for i,r in enumerate(A):
    if r['imp']<=0 or r['t'].strftime('%Y-%m-%d')<'2026-08-01' or r['t'].strftime('%Y-%m-%d')>'2026-12-24':continue
    F=[(j,s) for j,s in fam(i,.4) if j!=i and A[j]['imp']>0 and A[j]['t']<r['t']]
    if not F:continue
    prev=max((A[j] for j,_ in F),key=lambda q:q['t']);best=max(A[j]['x'] for j,_ in F);n=len(F)
    P[r['pg']].append((r['x'],prev['x'],best,(r['t']-prev['t']).days,n,r['imp'],r['t'].month))
pickle.dump(P,open('rr.pkl','wb'))
for pg in P:
    print('==',pg,len(P[pg]))
    def show(n,f,late=False):
        v=[p for p in P[pg] if f(p) and (not late or p[6]>=11)]
        if len(v)>=6:print('  %-42s n%4d med %.2f >=8x %.0f%% 250k %.0f%% <0.5x %.0f%%'%(n+(' Nov-Dec' if late else ''),len(v),S.median(p[0] for p in v),100*sum(p[0]>=8 for p in v)/len(v),100*sum(p[5]>=250000 for p in v)/len(v),100*sum(p[0]<.5 for p in v)/len(v)))
    for late in(False,True):
        for lo,hi in((0,1),(1,3),(3,8),(8,15),(15,30),(30,999)):show('best prior x %d-%d, gap>=28'%(lo,hi),lambda p:lo<=p[2]<hi and p[3]>=28,late)
        for lo,hi in((0,1),(1,3),(3,8),(8,999)):show('prior best>=8, LAST run x %d-%d gap>=28'%(lo,hi),lambda p:p[2]>=8 and lo<=p[1]<hi and p[3]>=28,late)
        for lo,hi in((0,14),(14,28),(28,45),(45,75),(75,120),(120,999)):show('best>=8 gap %d-%d'%(lo,hi),lambda p:p[2]>=8 and lo<=p[3]<hi,late)
