import csv,math,json,collections
def L(t,cols):
    d={}
    with open(f'acsdt5y2024-{t}.dat') as f:
        h=f.readline().strip().split('|');ix=[h.index(c) for c in cols]
        for l in f:
            p=l.rstrip('\n').split('|')
            if p[0][:3] in('160','060','040','010'):d[p[0]]=[float(p[i]) if p[i] not in('','.') else None for i in ix]
    return d
A=L('b19025',['B19025_E001','B19025_M001']);H=L('b11001',['B11001_E001','B11001_M001']);M=L('b19013',['B19013_E001','B19013_M001'])
S={'09','23','25','33','44','50','34','36','42','26','27','55'}
G=[]
for l in open('Geos20245YR.txt',encoding='latin-1'):
    p=l.rstrip('\n').split('|')
    if p[2] in('160','060') and p[3]=='00':
        if p[2]=='060' and p[7] not in S:continue
        G.append((p[1],p[2],p[-4] if not p[-1] else p[-4],[x for x in p if x.startswith(p[2]+'0000US')][0]))
R=collections.defaultdict(list)
import re
names={}
for l in open('Geos20245YR.txt',encoding='latin-1'):
    p=l.rstrip('\n').split('|')
    if p[2] in('160','060') and p[3]=='00' and (p[2]=='160' or p[7] in S):
        gid=[x for x in p if x.startswith(p[2]+'0000US')][0];nm=[x for x in p if ', ' in x][-1]
        a,h=A.get(gid),H.get(gid)
        if not a or not h or not a[0] or not h[0] or a[0]<0:continue
        mean=a[0]/h[0]
        q=(a[1] or 0)**2-(mean*(h[1] or 0))**2;moe=math.sqrt(q if q>0 else (a[1] or 0)**2+(mean*(h[1] or 0))**2)/h[0] if a[1] and a[1]>0 and h[1] and h[1]>0 else None
        R[p[1]].append((mean,nm,h[0],moe,M.get(gid,[None])[0],p[2]))
u=A['0100000US'][0]/H['0100000US'][0];print('US',u)
if __name__=='__main__':
  for T in(2000,1000):
    print('=== min hh',T)
    for s in sorted(R):
        v=sorted([x for x in R[s] if x[2]>=T],reverse=True)[:3]
        print(s,' || '.join('%s %d hh%d ±%s med%s'%(x[1].split(',')[0],x[0],x[2],int(x[3]) if x[3] else '?',int(x[4]) if x[4] else '?') for x in v))
