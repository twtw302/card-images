import csv,json
P=json.load(open('plan.json'))
old={r['card_id']:r for r in csv.DictReader(open('../2026-12-28-picks/ledger.csv'))}
H=list(next(iter(old.values())).keys())
OUT={};CAP={}
for d,o,c in [('2026-12-29-rev1','out.json','caps.json'),('2026-12-29-rev1','out2.json','caps2.json'),('2026-12-29-rev1','out3.json','caps3.json'),('2026-12-29-picks','out.json','caps.json')]:
    OUT.update(json.load(open(f'../{d}/{o}')));CAP.update(json.load(open(f'../{d}/{c}')))
PK={'SSINC':'ss-benefit-62-67-70','LOAN':'loan-parent-plus-senior-year','ACC9':'retire-roth-ira-vs-roth-401k-early','TAX8':'tax-check-before-filing-2026','SUBS':'price-retention-offer-check','UPG':'home-bedroom-to-office-resale','PW':'security-first-4-accounts','CASH':'money-cash-power-outage','AIR':'travel-airline-refund-after-flying','PRE':'travel-touchless-id-setup','W12':'retire-12-month-checklist','LEND':'family-intrafamily-mortgage-afr','RMD':'rmd-two-withdrawals-2027','MCAID':'medicaid-work-rule-30-day-notice','DIV':'ss-divorced-spousal-vs-survivor','ENER':'home-energy-lower-bill','AMEX':'card-amex-pay-over-time-2027','BUR':'security-innovis-freeze'}
NEW={'BILLS':('bills-going-up-january-2027','bills','CHAT CHANGE BROAD'),'PTAX':('home-property-tax-rise-2019-2025-state','home','CHAT BROAD RANKING'),'PAY':('work-starting-pay-vs-rent-wage','work','CHAT BROAD RANKING'),'HOUSE':('home-income-to-buy-by-year','home','CHAT BROAD'),'SS5':('ss-collect-before-62','social-security','CHAT'),'HOA':('home-hoa-cannot-stop','home','CHAT BROAD'),'AMZ':('price-amazon-wont-take-back','prices','CHAT LIST'),'PHONE':('phone-4-lines-cost-ranked','bills','CHAT RANKING')}
A=[];B=[]
for i,o in P.items():
    k=i.split('-')[-1];pg,f,t=OUT[i][:3];cap=open(f't/{i}.txt').read()
    ig=f"; IG {o['igid']} 2027-{o['ig']}" if o.get('igid') else '; IG NO'
    base=f"image {o['hex']}; due 2027-{o['t']} CT{ig}"
    if k in NEW:
        pk,fam,tag=NEW[k];n=f"{tag}; {base}; fact-checked Dec 29 (some rows SECONDARY, in the report)"
        if k in('PAY','PHONE'): n+='; count in title changed from what R.J. sent'
        B.append([i,i,pk,{'TW':'TWTW','RJ':'RJ'}[pg],'chat','2026-12-29',fam,'BOXED',f+'.html',t,cap[:100].replace('\n',' '),o['fbid'],'SCHEDULED','2026-12-29',n])
    else:
        r=dict(old[i]);tt=r['headline']
        r['promise_key']=PK.get(k,r['promise_key'])
        r['filename']=f+'.html';r['headline']=t;r['caption_open']=cap[:100].replace('\n',' ')
        r['buffer_post_id']=o['fbid'];r['status']='SCHEDULED';r['status_date']='2026-12-29'
        tag=r['note'].split(';')[0]
        r['note']=f"{tag}; REVISED from R.J.'s review Dec 29, the Dec 28 version is replaced and is never placed; {base}"+(f'; title was "{tt}"' if tt!=t else '')
        A.append([r[h] for h in H])
for n,R in (('2026-12-28-cht-picks.csv',A),('2026-12-29-cht-picks.csv',B)):
    w=csv.writer(open(n,'w'));w.writerow(H);w.writerows(R)
print(len(A),len(B),len({r[2] for r in A+B}))
for r in A+B: print(r[0][12:],'|',r[2],'|',r[9])
