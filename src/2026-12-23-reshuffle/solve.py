import re,json,random,datetime as D
from q import Q
random.seed(5)
SL={'TW':'03:31 04:15 05:00 05:53 06:46 07:39 09:25 11:11 12:04 12:57 13:50 14:43 15:36 16:29 17:22 18:15 19:08 20:01 20:54 21:47'.split(),'RJ':'06:19 07:12 08:05 08:58 12:30 13:23 14:16 16:55 17:48 18:41 19:34 21:20'.split()}
d=lambda s:D.datetime.strptime(('2026-' if s[0]=='1' and s[1]=='2' else '2027-')+s,'%Y-%m-%d')
# id tail: (cluster list, earliest day, latest day)
TWM=dict(p.split('|')[0:1]+[p.split('|')[1:]] for p in '''03162|ss,ssdoc|12-28|12-31
6d918|estate,wt|12-26|12-28
a09da|ltc|12-26|12-29
af8de|rmd|12-26|12-31
fd2d5|ss,pia|12-29|01-02
97540|home|12-31|01-02
3fb1f|estate,inh|12-26|01-02
2fdda|estate|12-26|01-02
318f9|tax,cal|01-02|01-02
1f68d|family|12-26|01-02
47079|home|12-26|01-02
375d9|estate,widow|12-26|01-02
3ee53|home,mort|12-26|01-02
de768|plan,ages|12-26|01-02
0d52f|medicare,irmaa|12-29|12-31
776f2|estate|12-26|01-02
432a9|medicare,t65|12-29|01-02
c3037|ss,spouse|01-01|01-02
69764|family,ctc|12-31|01-02
17d97|tax,roth|12-30|01-02
a43cc|ss,pia|12-26|01-02
3fb21|plan,wd|12-26|01-02
5dd96|ltc|12-26|01-02
67f6c|plan,life|01-01|01-02
12430|ss,claim|01-02|01-02
4f339|consumer|12-26|01-02
3d384|plan|12-26|01-02
15f92|plan,ages|12-26|01-02
0dfda|ss,claim|12-28|12-28
1b5f4|medbill|12-26|12-29
f4c3c|ss|12-26|01-02
393a8|estate,wt|12-26|01-02
a4e0e|home,mort,widow|12-26|01-02
1e2f1|ltc|12-26|01-02
ce8b8|tax,brk|12-28|12-31
b149c|ltc|12-26|01-02
bd82f|own|12-29|01-02
8c3fd|own|12-29|01-02
a4e0f|estate,wt|12-26|01-02
a5dc6|tax,roth|12-26|01-02
54a72|medicare,irmaa,widow|12-29|12-31
230bc|home,mort|12-26|01-02
470f9|plan,ages|12-26|01-02
78581|ss,claim|12-26|12-26
aa81f|ltc|12-26|01-02
57c5f|home,rentbuy|12-26|12-26
e7535|home,ptax|12-28|01-01
97b05|plan,cal|12-29|12-31
00b2f|tax,wd|12-26|12-29
e1ecf|tax,state|12-26|01-02'''.split('\n'))
RJM=dict(p.split('|')[0:1]+[p.split('|')[1:]] for p in '''dee76|sec|12-31|01-02
e453e|work,own|12-31|01-02
4fe5d|money|12-31|01-02
8a934|travel|12-31|01-01
78621|home|12-31|01-03
114dc|car|12-31|01-03
05918|invest|12-31|12-31
c6ca2|health|12-31|01-02
8bb07|home,ins|12-31|01-02
23b12|food|01-01|01-02
e73f9|subs|12-31|01-02
11ab8|senior|01-03|01-03
7b757|money,own|12-31|01-03
5359e|money,own|01-03|01-03
52a03|car,own|12-31|01-03
4644a|costco|12-31|01-06
4ada3|costco|12-31|01-06
47086|costco|12-31|01-06
4f33b|costco|12-31|01-06
11514|costco|12-31|01-06
470fc|costco|12-31|01-06
6e107|costco|12-31|01-06'''.split('\n'))
RX=[('ltc',r'nursing|medicaid|long-term care|need care|skilled nurs|facility'),('irmaa',r'surcharge|premium at 65|count toward your medicare'),('medicare',r'medicare|medigap|hearing aid|denture'),('claim',r'62 vs|claiming age|waiting until|at 62 for'),('ss',r'social security'),('widow',r'spouse dies|surviving spouse|widow|parent dies'),('spouse',r'two social security checks'),('wt',r'\bwill\b.*trust|living trust|trust, a will|your will\b|estate plan'),('estate',r'estate|trust|probate|will\b|heir|inherit|TOD|jtwros|leave your kids|affairs'),('ages',r'birthday|retirement dates|milestone'),('ctc',r'child tax credit'),('family',r'trump|529|child|kids|parent'),('rentbuy',r'buyer and a renter'),('ptax',r'property tax'),('mort',r'mortgage|down on'),('home',r'home|house|mortgage|property tax|rent |landlord'),('roth',r'roth|which retirement account'),('wd',r'withdrawal|afford to retire|\$1,000-a-month|8 years of retirement'),('tax',r'tax|irs|bracket|roth|ira\b'),('life',r'life expectancy'),('cal',r'checklist'),('plan',r'retire|401\(k\)'),('medbill',r'hospital bill'),
 ('costco',r'costco|kirkland'),('car',r'\bcar\b|vehicle|dealer|rental car'),('sec',r'password|scam|breach|security settings|phone settings|ssn|fraud|lock down your money|zelle|phone numbers'),('travel',r'flight|airline|airport|disney|sapphire|travel|rental'),('senior',r'senior'),('subs',r'subscription|cancel'),('work',r'employer|job|work'),('ins',r'insurance'),('health',r'hospital|vet bill|prescription')]
def tags(c,r):
    s=r['id'][-5:]
    M=TWM if c=='TW' else RJM
    if s in M: return set(M[s][0].split(','))
    a=(r['a'] or r['x'])[:170]
    T={k for k,x in RX if re.search(x,a,re.I)}
    return T
MAIN={'TW':['ss','medicare','ltc','estate','home','tax','family','plan'],'RJ':['costco','car','sec','travel','home','money','work','senior','health','subs']}
GAP={'claim':40,'irmaa':44,'wt':40,'ages':44,'pia':44,'widow':20,'rentbuy':160,'ctc':68,'medbill':68,'roth':20,'mort':12,'cal':44,'life':68,'ptax':44,'costco':20,'spouse':68,'wd':12,'ssdoc':1,'t65':1,'own':18,'inh':1,'senior':68,'subs':20,'ltc':5,'ins':20,'rmd':20}
mn=lambda s:int(s[:2])*60+int(s[3:])
def solve(c,M,days,cap,fixedkeep,iters=200000):
    mv=[r for r in Q[c] if r['id'][-5:] in M]; assert len(mv)==len(M),(len(mv),len(M),set(M)-{r['id'][-5:] for r in mv})
    keep=[r for r in Q[c] if r['id'][-5:] not in M and r['id'][-5:] not in DROP]
    free=[]
    for i in days:
        o=[r['t'] for r in keep if r['t'].date()==i.date()]
        sl=[i+D.timedelta(minutes=mn(s)) for s in SL[c]]
        sl=[s for s in sl if all(abs((s-x).total_seconds())>1200 for x in o)]
        free+=sl[:]
    KT=[(r['t'],tags(c,r),r) for r in keep if D.timedelta(-4)<=r['t']-days[0] and r['t']<=days[-1]+D.timedelta(5)]
    TG={r['id']:tags(c,r) for r in mv}
    n0={i.date():sum(1 for r in keep if r['t'].date()==i.date()) for i in days}
    def cost(asg):
        L=sorted(KT+[(t,TG[r['id']],r) for r,t in asg],key=lambda x:x[0]);C=0
        mv_ids={r['id'] for r,_ in asg}
        for a,b in zip(L,L[1:]):
            if a[2]['id'] in mv_ids or b[2]['id'] in mv_ids:
                s=a[1]&b[1]&set(MAIN[c])
                if s and (b[0]-a[0]).total_seconds()<4*3600: C+=12 if ('ss' in s or 'ltc' in s or 'sec' in s) else 6
        for i,a in enumerate(L):
            for b in L[i+1:]:
                h=(b[0]-a[0]).total_seconds()/3600
                if h>168: break
                if a[2]['id'] in mv_ids or b[2]['id'] in mv_ids:
                    for g in a[1]&b[1]:
                        if g in GAP and h<GAP[g]: C+=8*(1-h/GAP[g])+2
        cn=dict(n0);ss={}
        for t,g,r in L:
            if 'ss' in g: ss[t.date()]=ss.get(t.date(),0)+1
        for r,t in asg:
            cn[t.date()]=cn.get(t.date(),0)+1;_,lo,hi=M[r['id'][-5:]]
            if t.date()<d(lo).date(): C+=100
            if t.date()>d(hi).date(): C+=15*(t.date()-d(hi).date()).days
            C+=(t-days[0]).total_seconds()/86400*.02
        for k,v in cn.items():
            if v>cap: C+=50*(v-cap)
        for k,v in ss.items():
            if v>5: C+=20*(v-5)
        return C
    import math
    slots=free[:];random.shuffle(slots)
    assert len(slots)>=len(mv),(len(slots),len(mv))
    st=slots;cur=cost(list(zip(mv,st)));best=(cur,st[:]);T=20
    for k in range(iters):
        i=random.randrange(len(mv));j=random.randrange(len(st));st[i],st[j]=st[j],st[i]
        n=cost(list(zip(mv,st)))
        if n<=cur or random.random()<math.exp((cur-n)/T): cur=n
        else: st[i],st[j]=st[j],st[i]
        if cur<best[0]: best=(cur,st[:])
        T=max(.15,T*(1-6/iters))
    return best[0],list(zip(mv,best[1])),free,KT
DROP={'aa8b4'}
if __name__=='__main__':
    import sys
    out={}
    for c,M,a,b,cap in(('TW',TWM,'12-26','01-02',20),('RJ',RJM,'12-31','01-06',12)):
        days=[d(a)+D.timedelta(i) for i in range((d(b)-d(a)).days+1)]
        co,asg,free,KT=solve(c,M,days,cap,None,int(sys.argv[1]))
        print('#####',c,'cost %.1f'%co,'moves',len(asg),'free',len(free))
        for r,t in asg: out[r['id']]=[c,t.isoformat(),r['t'].isoformat(),(r['a'] or r['x'])[:80]]
        L=sorted(KT+[(t,{'*'}|tags(c,r),r) for r,t in asg],key=lambda x:x[0])
        for t,g,r in L:
            if t>=days[0]: print(t.strftime('%m%d %H%M'),'*' if '*' in g else ' ',r['id'][-5:],(r['a'] or '~'+r['x']).replace('\n',' ')[:62],sorted(g-{'*'}))
    json.dump(out,open('moves.json','w'),indent=1)
