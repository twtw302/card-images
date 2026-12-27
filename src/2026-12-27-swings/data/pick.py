from rich import R
import json
AB={}
FIX={'The Village of Indian Hill city':'Indian Hill'}
out={}
for s in sorted(R):
    if s in('PR','DC','US'):continue
    v=sorted([x for x in R[s] if x[2]>=1000 and x[3] and x[3]/x[0]<1/3],reverse=True)
    m=v[0];n=m[1].split(',')[0]
    n=FIX.get(n,n)
    for w in(' city',' town',' village',' borough',' CDP',' township',' (Montgomery County)'):
        if n.endswith(w):n=n[:-len(w)]
    out[s]=(n,round(m[0]),int(m[2]),round(m[3]),m[1]);
    top=sorted(((round(x[0]),x[1].split(',')[0],round(x[3])) for x in v[1:3]),reverse=True)
    print(s,out[s],'next',top)
ky=[x for x in R['KY'] if 'Indian Hills' in x[1]];print(ky)
json.dump(out,open('rich50.json','w'))
