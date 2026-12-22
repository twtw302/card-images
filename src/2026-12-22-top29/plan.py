import json,subprocess,secrets,shutil,hashlib,os
from slots import O,SL
P='''twtw-rer-lost-your-home-tomorrow 2026-12-25 17:22
twtw-rer-20-worst-states-retire 2026-12-26 19:08
twtw-rer-best-day-to-retire-2027 2026-12-27 06:46
twtw-rer-va-aid-attendance-assisted-living 2026-12-28 12:57
twtw-rer-4-retirement-rules-update 2026-12-29 19:08
twtw-rer-ship-counselor-every-state 2026-12-30 12:57
twtw-rer-85000-retirement-income-2015-2027 2026-12-30 20:01
twtw-rer-debit-vs-credit-card-fraud 2026-12-31 18:15
twtw-rer-nursing-home-day-1-21-101 2027-01-01 05:53
twtw-rer-10000-ira-withdrawal-costs-2700 2027-01-01 19:08
twtw-rer-renting-vs-buying-400k-home 2027-01-02 18:15
twtw-rer-mortgage-when-homeowner-dies 2027-01-08 18:15
twtw-rer-5-things-will-not-protect 2027-01-10 12:04
twtw-rer-mortgage-rate-year-you-bought 2027-01-13 07:39
twtw-rer-when-americans-claim-social-security 2027-01-15 05:53
twtw-rer-medicaid-long-term-care-plan-6 2027-01-16 12:04
rj-rer-12-jobs-burnout-runs-high 2026-12-28 19:34
rj-rer-61-vehicles-iihs-top-award 2026-12-29 13:23
rj-rer-how-long-your-password-lasts 2026-12-29 16:55
rj-rer-10-employee-rights 2026-12-30 06:19
rj-rer-29-car-brands-upkeep-cost 2026-12-30 19:34
rj-rer-30-car-brands-consumer-reports-2027 2026-12-31 17:48
rj-rer-8-ways-student-loan-forgiven 2026-12-31 19:34
rj-rer-6-ways-pay-less-rental-car 2027-01-01 18:41
rj-rer-sales-tax-all-50-states 2027-01-02 18:41
rj-rer-18-checks-contractor-quote 2027-01-03 13:23
rj-rer-dealer-doc-fees-50-states 2027-01-05 17:48
rj-rer-16-store-brands-name-brand-makers 2027-01-06 17:48
rj-rer-costco-price-tags-codes 2027-01-21 12:30'''
IG={'rj-rer-61-vehicles-iihs-top-award':'13:53','rj-rer-how-long-your-password-lasts':'17:25','rj-rer-29-car-brands-upkeep-cost':'20:04','rj-rer-30-car-brands-consumer-reports-2027':'18:18','rj-rer-sales-tax-all-50-states':'19:11','rj-rer-16-store-brands-name-brand-makers':'18:18'}
m=lambda s:int(s[:2])*60+int(s[3:])
C=json.load(open('caps.json')); R='/home/claude/card-images/c/'; out=[]; os.makedirs('t',exist_ok=True)
for l in P.split('\n'):
    k,d,t=l.split(); c='TW' if k[0]=='t' else 'RJ'; assert t in SL[c]
    for x in O.get((c,d),[]): assert abs(m(x[0])-m(t))>20,(k,x)
    o=dict(k=k,ch=c,d=d,t=t); h=secrets.token_hex(8); shutil.copy(f'o/{k}-2026-12-22.jpg',R+h+'.jpg'); o['img']=h
    for f,s in (('text',''),('igtext','.ig')):
        if s and k not in IG: continue
        p=os.path.abspath(f't/{k}{s}.txt'); b=C[k][f].encode(); open(p,'wb').write(b); o[f]=f'sha256:{hashlib.sha256(b).hexdigest()}:{p}'
    if k in IG:
        o['ig']=IG[k]
        for x in O.get(('IG',d),[]): assert abs(m(x[0])-m(IG[k]))>20,(k,x)
    out.append(o)
assert len(out)==29 and len({(o['ch'],o['d'],o['t']) for o in out})==29
json.dump(out,open('plan.json','w'),indent=1)
for o in out: print(o['k'],o['ch'],o['d'],o['t'],o['img'],o['text'].split(':')[1],o.get('ig',''),o.get('igtext','::').split(':')[1])
