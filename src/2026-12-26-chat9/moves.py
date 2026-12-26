from nb import Q
import json,datetime as D,sys
M="""TW 91e2f1 4 05:53
TW e1e3fc 4 12:04
TW b230b0 4 17:22
TW a7e6ef 5 15:36
TW e54a72 5 05:53
TW 146c3b 6 05:53
TW 9aa81f 6 17:22
TW 2f400f 6 20:54
TW 10efa4 7 05:53
TW 8375d9 7 18:15
TW 5f4c3c 8 18:15
TW e69764 8 05:53
TW c783db 8 20:54
TW 093872 9 12:04
TW 6386aa 9 17:22
TW 24f321 10 18:15
TW f393a8 11 12:04
TW d17d97 11 17:22
TW 61107c 12 12:04
TW caf2ff 12 17:22
TW ab149c 13 12:57
TW 65da7b 13 05:53
TW e9735f 18 20:01
TW 7c61e6 30 12:57
RJ 23e9ce 13 17:48
RJ 411514 9 17:48
RJ e470fc 18 17:48
RJ COSTCO_EXEC 6 12:30
RJ STAPLES 11 17:48
RJ GAS 15 17:48
RJ 1dee76 13 12:30
RJ 33fab4 6 08:05
RJ 98a934 8 17:48
RJ ea4f06 12 17:48
RJ 98bb07 10 17:48
RJ 5e73f9 7 12:30"""
W={'COSTCO_EXEC':'The Costco Executive Break','STAPLES':"List of a registered dietitian's 10",'GAS':'Explainer on why Costco gas'}
R=[]
for l in M.split('\n'):
    p,i,d,t=l.split()
    h=[x for x in Q if x[0]==p and (x[3].endswith(i) or (i in W and x[2].startswith(W[i])))]
    assert len(h)==1,(l,len(h))
    R.append(dict(p=p,id=h[0][3],old=h[0][1].isoformat(),new=f'2027-01-{int(d):02d}T{t}:00-06:00',t=h[0][2][:70].replace('\n',' ')))
json.dump(R,open('moves.json','w'),indent=1)
mv={r['id']:r for r in R}
new=[('TW','2026-12-30T20:54','LTC odds NEW'),('TW','2027-01-04T18:15','photos NEW'),('TW','2027-01-06T12:04','paid home NEW'),('TW','2027-01-10T12:04','medicare NEW'),('RJ','2027-01-01T16:55','receipt NEW'),('RJ','2027-01-01T21:20','expire NEW'),('RJ','2027-01-02T19:34','pay3 NEW'),('RJ','2027-01-04T12:30','insurers NEW'),('RJ','2027-01-05T17:48','cars NEW')]
F=[(x[0],mv[x[3]]['new'][:16] if x[3] in mv else x[1].isoformat()[:16],x[2][:70].replace('\n',' ')) for x in Q if x[0]!='IG']+new
F.sort()
for p in('TW','RJ'):
    c={}
    for a in F:
        if a[0]==p:c.setdefault(a[1][:10],[]).append(a)
    print(p,{k[5:]:len(v) for k,v in c.items()})
    L=[a for a in F if a[0]==p]
    for a,b in zip(L,L[1:]):
        if (D.datetime.fromisoformat(b[1])-D.datetime.fromisoformat(a[1])).seconds<1500 and a[1][:10]==b[1][:10]: print('CLOSE',a,b)
for r in R: print(r['p'],r['id'],r['old'][5:16],'->',r['new'][5:16],r['t'][:60])
