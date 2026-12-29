import json,datetime as dt
S=json.load(open('/home/claude/b1229/sch/sch.json'))
C={}
for d,f in (('2026-12-29-rev1','caps.json'),('2026-12-29-rev1','caps2.json'),('2026-12-29-rev1','caps3.json'),('2026-12-29-picks','caps.json')):
    for k,v in json.load(open(f'../{d}/{f}')).items(): v['img']=f'../{d}/o/'+v['file']+'.jpg';C[k]=v
T=lambda s:dt.datetime.strptime('2027-'+s,'%Y-%m-%d %H:%M')
R=[]
for l in open('plan.txt'):
    k,d,t=l.split();R.append((k,k[:2],d+' '+t))
    if C[k]['ig']: x=(T(d+' '+t)+dt.timedelta(minutes=30)).strftime('%m-%d %H:%M');R.append((k,'IG',x))
if __name__=='__main__':
    print(len(C),len(R),set(C)-{r[0] for r in R})
    for k,ch,t in R:
        near=[p for p in S if p['ch']==ch and p['y']==2027 and abs((T(p['t'])-T(t)).total_seconds())<1500]
        if near: print('COLLIDE',k,ch,t,near[0]['t'],near[0]['alt'][:60])
    al=sorted([(p['t'],p['ch'],'   '+(p['alt'] or p['text'])[:70].replace('\n',' ')) for p in S if p['y']==2027 and p['t']>='01-03']+[(t,ch,'>> '+C[k]['head'][:70]) for k,ch,t in R])
    for ch in('TW','RJ'):
        print('==',ch)
        for a in al:
            if a[1]==ch and a[0]<'01-12': print(a[0],a[2])
