import json,secrets,shutil,glob
P={
'12-phone-numbers':('01-01 08:58',1),'kirkland-10-name-brands':('12-27 18:41',1),'rent-by-salary-debt':('12-29 08:05',1),'hospital-bill-12-ways':('01-05 12:30',0),
'restaurants-publish-senior-discount':('01-08 12:30',0),'stores-senior-discount-2026':('12-31 08:58',0),'dietitian-10-costco-staples':('01-11 12:30',0),
'airlines-ranked-legroom-2026':('12-29 19:34',1),'11-airports-cheaper-than-hub':('12-30 14:16',0),'cannot-afford-vet-bill-8-steps':('12-30 08:58',0),
'car-brands-insure-ranked-2026':('12-28 18:41',1),'kirkland-clothing-5-things':('01-18 12:30',0),'100-groceries-every-state-2026':('12-27 08:58',1),
'why-costco-gas-costs-less':('01-07 12:30',0),'costco-travel-5-reasons-each':('01-14 12:30',0),'7-things-ask-company-chatbot':('12-27 13:23',0),
'10-subscriptions-what-replaces':('12-28 08:58',1),'5-cancel-tricks-5-moves':('12-31 14:16',0),'11-money-apps-tested-paid':('01-02 14:16',0),
'mark-cuban-pharmacy-vs-costco-pharmacy':('01-01 17:48',0),'6-things-never-say-adjuster':('01-03 17:48',0),'15-work-from-home-companies-bbb':('01-01 14:16',0),
'richest-person-every-state-2026':('12-28 13:23',1),
'20-percent-down-or-invest':('12-28 19:08',0),'10-best-worst-majors-midcareer':('12-24 20:54',1),'house-bill-physical-jobs-60':('12-27 18:15',0),
'employer-owes-leave-job':('12-26 20:54',0),'8-money-surprises-60s-2027':('01-13 12:04',0),'average-ss-checks-by-age-2027':('12-29 16:29',0),
'senior-discounts-by-age':('12-24 15:36',0),'state-fortunes-by-industry':('01-06 17:22',0),'inheritance-1-5-million-to-307k':('01-01 17:22',0),
'needed-to-retire-every-decade':('12-25 15:36',0),'why-rich-borrow-buy-homes':('01-04 17:22',0),'7-mistakes-irs-letter-2027':('12-31 15:36',0)}
C=json.load(open('caps.json')); grid=open('/home/claude/c37/grid.txt').read()
occ=set(); k=None
for l in grid.split('\n'):
    if l.startswith('##'): _,a,b,_=l.split()[:4]; k=(a,b)
    elif l and '-----' not in l: occ.add((k[0],k[1],l[:5]))
o={}
for c,v in C.items():
    s=c.split('-rer-')[1]; w,ig=P.pop(s); pg='TW' if c[0]=='t' else 'RJ'; d,t=w.split()
    assert (pg,d,t) not in occ,(c,w)
    occ.add((pg,d,t)); y='2027' if d<'06' else '2026'
    hx=secrets.token_hex(8); shutil.copy(glob.glob(f'/home/claude/c37/r/{c}-2026-12-22.jpg')[0],f'/home/claude/card-images/c/{hx}.jpg')
    h,m=map(int,t.split(':')); m+=30; igt=f'{h+m//60:02d}:{m%60:02d}'
    v['igtext']=v['text'].replace(v['text'][v['text'].index('P.S.'):v['text'].index('R.J. Weiss, CFP®\n\nThe content')],'')
    o[c]=dict(page=pg,due=f'{y}-{d}T{t}:00-06:00',ig=f'{y}-{d}T{igt}:00-06:00' if ig else '',hex=hx)
assert not P
json.dump(o,open('plan.json','w'),indent=1); json.dump(C,open('caps.json','w'),ensure_ascii=False,indent=1)
for c,x in sorted(o.items(),key=lambda z:z[1]['due']): print(x['page'],x['due'][5:16],x['hex'],c,x['ig'][11:16])
