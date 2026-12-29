import json,glob,csv,hashlib,subprocess,datetime as dt
from zoneinfo import ZoneInfo
from collections import Counter
P=json.load(open('plan.json'))
G=lambda s:glob.glob(f'/tmp/claude-tool-results/*/{s}*.txt')[0]
Q={}
for s in ('toolu_016fF35','toolu_01N39BW','toolu_01JQvQc','toolu_01FVwjV'):
    d=json.load(open(G(s)))[0]; assert not d['pageInfo']['hasNextPage']
    for e in d['edges']: Q[e['node']['id']]=e['node']
R=[]
for f in glob.glob('/tmp/claude-tool-results/*/toolu_*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    if isinstance(d,list) and d and isinstance(d[0],dict) and d[0].get('createdAt','')>='2026-12-29T19:30' and d[0].get('dueAt'):R.append(d[0])
ct=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(ZoneInfo('America/Chicago')).strftime('%m-%d %H:%M')
CH={'TW':'60e330b5564ea7071b34235e','RJ':'69987939d6f8d304f9343c13'};bad=0
for i,p in P.items():
    for ig in ([0,1] if p['ig'] else [0]):
        t=(p['igcap'] if ig else p['cap']).strip()
        m=[r for r in R if r['text'].strip()==t and (r['channelService']=='instagram')==bool(ig)]
        if len(m)!=1: print('N',i,ig,len(m));bad+=1;continue
        r=m[0];q=Q.get(r['id'])
        chk=[bool(q) and q['status']=='scheduled' and q['text'].strip()==t and ct(q['dueAt'])==(p['ig'] if ig else p['t']),r['assets'][0]['image']['altText']==p['alt'],ig or r['metadata']['firstComment']==p['fc'],ig or r['channelId']==CH[i[:2]]]
        b=subprocess.run(['curl','-sS',r['assets'][0]['source']],capture_output=True).stdout
        chk.append(hashlib.md5(b).digest()==hashlib.md5(open(f'../../c/{p["hex"]}.jpg','rb').read()).digest())
        if not all(chk): print('BAD',i,ig,chk);bad+=1
        p['igid' if ig else 'fbid']=r['id']
print('responses',len(R),'bad',bad)
json.dump(P,open('plan.json','w'),indent=1,ensure_ascii=False)
json.dump(P,open('caps.json','w'),indent=1,ensure_ascii=False)
C2={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
print(sorted(Counter((C2[n['channelId']],ct(n['dueAt'])[:5]) for n in Q.values() if n['status']!='draft' and n['channelId'] in CH.values()).items()))
for c in C2:
    ts=sorted((dt.datetime.strptime('2027-'+ct(n['dueAt']),'%Y-%m-%d %H:%M'),n['id']) for n in Q.values() if n['status']!='draft' and n['channelId']==c and ct(n['dueAt'])<'12')
    for a,b in zip(ts,ts[1:]):
        if (b[0]-a[0]).seconds<1200 and (b[0]-a[0]).days==0: print('CLOSE',C2[c],a,b)
M={'TW-20261228-RER-03':('699cc567d36f8513360332c2','ss-couple-higher-earner-claim-age-survivor','social-security','FULL RETITLE','twtw-rer-which-spouse-delay-social-security-70-2026-12-28'),
'TW-20261228-RER-04':('6952ff27ab4f7fb6c8013644','tax-marginal-rates-how-layers-work','taxes','FULL SMALL-TWEAK RETITLE','twtw-rer-how-marginal-tax-rates-work-2027-2026-12-28'),
'TW-20261228-RER-05':('697dfce6d88eac15b904f3c5','tax-new-deductions-2026-what-changed','taxes','FULL RETITLE THIN-COMPLETED','twtw-rer-7-tax-deductions-changed-2026-return-2026-12-28'),
'TW-20261228-RER-08':('6977e4a77da2165c160e1c13','tax-cliffs-income-lines-2027','taxes','FULL RETITLE','twtw-rer-tax-cliffs-2027-2026-12-28'),
'TW-20261228-RER-09':('6aad969b6a0aa80077099efd','ss-before-you-apply-checklist','social-security','FULL RETITLE THIN-COMPLETED','twtw-rer-before-applying-social-security-2027-2026-12-28'),
'RJ-20261228-RER-02':('69c2bd79a97f0a47870ef20a','travel-national-parks-least-visited','travel','FULL RETITLE','rj-rer-least-visited-national-parks-2025-2026-12-28'),
'RJ-20261228-RER-03':('69dd11300ebeb14c9708d136','rights-debt-collectors-cannot','rights','FULL THIN-COMPLETED','rj-rer-debt-collectors-cannot-2026-12-28'),
'RJ-20261228-RER-04':('69c148dacf770970f700d473','travel-airline-credit-card-revenue','travel','FULL','rj-rer-why-airlines-push-credit-cards-2026-12-28'),
'TW-20261229-RER-01':('6994da552d46c88038074991','estate-pod-tod-same-idea','estate','LIGHT SMALL-TWEAK RETITLE','twtw-rer-pod-vs-tod-which-accounts-2026-12-29'),
'TW-20261229-RER-02':('6a43b68d341ba6d896062f38','estate-executor-passwords-what-needed','estate','LIGHT SMALL-TWEAK RETITLE THIN-COMPLETED','twtw-rer-executor-needs-5-and-4-2026-12-29')}
w=csv.writer(open('2026-12-29-cht-upload.csv','w'));w.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','))
for i,p in P.items():
    l,k,f,g,h=M[i]
    n=f"REFRESH {g}; image {p['hex']}; due 2027-{p['t']} CT; "+(f"IG {p['igid']} 2027-{p['ig']}" if p['ig'] else 'IG NO')+'; fact-check passed; headline approved Dec 29'
    if i=='RJ-20261228-RER-02': n+='; note added at upload that Chiricahua became the 64th national park Oct 20 2026'
    if i=='TW-20261229-RER-02': n+='; caption corrected at upload: death certificate is item 4 on the card, not 5'
    w.writerow([i,l,k,{'TW':'TWTW','RJ':'RJ'}[i[:2]],'upload',f'{i[3:7]}-{i[7:9]}-{i[9:11]}',f,'BOXED',h+'.html',p['head'],p['cap'][:100].replace('\n',' '),p['fbid'],'SCHEDULED','2026-12-29',n])
b=open('../../grok/brief.md').read()
if 'December 29 (10 refreshed' not in b:
    open('../../grok/brief.md','a').write("\n## Already scheduled, added December 29 (10 refreshed cards)\n\n"+''.join(f"- {i[:2]}: {p['head']} (2027-{p['t'].replace(' ','T')})\n" for i,p in P.items()))
