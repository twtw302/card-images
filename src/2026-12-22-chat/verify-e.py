import json,glob,csv
from datetime import datetime,timedelta
C=json.load(open('/home/claude/up1222/e/caps.json'));H=dict(l.split() for l in open('/home/claude/up1222/e/hex.txt'))
by={}
for f in glob.glob('*.txt'):
    if len(open(f).read())>9000: continue
    try:d=json.load(open(f))
    except Exception: continue
    for x in d if isinstance(d,list) else [d]:
        if not(isinstance(x,dict) and x.get('dueAt') and 'text' in x):continue
        ig=x['channelService']=='instagram'
        for k,v in C.items():
            if x['text'][:60]==v['cap'][:60]:
                w=v['ig_text'] if ig else v['cap']
                ok=x['text']==w and x['assets'][0]['image']['altText']==v['alt'] and (ig or x['metadata']['firstComment']==v['fc'])
                t=(datetime.fromisoformat(x['dueAt'].replace('Z','+00:00'))-timedelta(hours=6)).strftime('%m-%d %H:%M')
                by.setdefault(k,{})['IG' if ig else 'FB']=(x['id'],t);print(k,'IG' if ig else 'FB',t,x['status'],'OK' if ok else 'DIFF')
T=dict(EYES=('When Your State Tests Your Eyes to Renew Your License, by Age','psa-license-vision-test-age-by-state'),PAIDOFF=('How Many Homes in Your State Are Paid Off, All 50 States Ranked','home-paid-off-share-by-state-2025'),EXTRAPAY=('What an Extra $100, $250, or $500 a Month Does to Your Mortgage','home-mortgage-extra-payment-by-loan'),TAXFORMS=('12 Tax Forms Coming Your Way in 2027, and When Each Is Due to You','tax-forms-arrival-dates-2027'),PENSION=('What Retired Teachers, Police, and State Workers Collect in Your State','ret-public-pension-average-by-state-2025'),PTFILE=('When to File for Your Property Tax Break in All 50 States','home-property-tax-break-filing-deadline-by-state'))
R='/home/claude/card-images/';w=csv.writer(open(R+'src/2026-12-22-chat/ledger-e.csv','w'))
w.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','))
for k,(t,key) in T.items():
    v=by[k];i='TW-20261222-CHT-'+k
    w.writerow([i,i,key,'TWTW','chat','2026-12-22',key.split('-')[0],'BOXED',f'src/2026-12-22-chat/{i}.html',t,C[k]['cap'][:100].replace('\n',' '),v['FB'][0],'SCHEDULED','2026-12-22',f"CHAT; BROAD; fact-check {'PASS' if k in('EXTRAPAY','TAXFORMS') else 'PASS WITH FIX'}; {v['FB'][1]}; image {H[k]}; IG {' '.join(v.get('IG',('none',)))}"])
b=R+'grok/brief.md';s=open(b).read();m='The Ways To Wealth, added Dec 22:\n';assert m in s
open(b,'w').write(s.replace(m,m+''.join(f"- {T[k][0]} ({by[k]['FB'][1]})\n" for k in T),1))
