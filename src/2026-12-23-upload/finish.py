import json,glob,csv,re,datetime as D
L=[e['node'] for e in json.load(open(glob.glob('/tmp/claude-tool-results/*/*01TsFskQ*')[0]))[0]['edges']]
C=json.load(open('caps.json'));P=json.load(open('plan.json'));CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
bad=0;W=[]
key={'TW-20261223-RER-08':'insurance-auto-liability-protect-savings','TW-20261222-RER-20':'home-mortgage-interest-by-loan-term','TW-20261223-RER-01':'rmd-roth-401k-no-lifetime-rmds','TW-20261223-RER-05':'family-ctc-who-qualifies-2026-return','RJ-20261222-CHT-POINTS12':'consumer-points-miles-changes-2027-before-dec31','RJ-20261223-RER-02':'sec-do-not-call-registry-what-it-stops','RJ-20261222-RER-04':'amazon-commingling-ends-what-buyers-get','TW-20261222-RER-21':'ss-my-social-security-account-what-it-shows','TW-20261223-RER-04':'medicare-original-what-you-pay-2027','RJ-20261223-CHT-INVOP13':'voice-investing-opinions-13','TW-20261222-RER-23':'estate-money-deadlines-after-death','TW-20261223-RER-02':'ss-spousal-vs-survivor-switch','TW-20261222-RER-22':'estate-revocable-trust-funding-by-asset'}
for k,p in P.items():
    ids=[]
    for ch,t,x in [(C[k]['page'],p['t'],C[k]['cap'])]+([('IG',p['ig'],C[k]['ig'])] if p['ig'] else []):
        w=(D.datetime.fromisoformat(p['d']+'T'+t)+D.timedelta(hours=6)).strftime('%Y-%m-%dT%H:%M')
        m=[n for n in L if CH[n['channelId']]==ch and n['text'].strip()==x.strip() and n['dueAt'][:16]==w and n['assets'][0]['image']['altText']==C[k]['alt']]
        if len(m)!=1: bad+=1; print('BAD',k,ch)
        else: ids.append(m[0]['id'])
    W.append([k,k,key[k],C[k]['page'],'upload-1330','2026-12-23','chat' if 'CHT' in k else 'refresh','BOXED',C[k]['file']+'.html',C[k]['head'],C[k]['cap'][:100].replace('\n',' '),ids[0],'SCHEDULED','2026-12-23',f"{'CHAT' if 'CHT' in k else 'REFRESH'}; {p['d']}T{p['t']}; image {p['hex']}"+(f"; IG {ids[1]} {p['ig']}" if len(ids)>1 else '')])
print('bad',bad,len(L)); f=csv.writer(open('2026-12-23-upload-1330.csv','w')); f.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(',')); f.writerows(W)
b=open('../../grok/brief.md').read().rstrip()
for pg,nm in(('TW','The Ways To Wealth'),('RJ','R.J. Weiss page')): b+=f'\n\n### Added December 23, {nm}\n'+'\n'.join(f"- {P[k]['d'][5:]} {C[k]['head']}" for k in P if C[k]['page']==pg)
open('../../grok/brief.md','w').write(b+'\n')
import slots
for k,p in P.items(): slots.O.setdefault((C[k]['page'],p['d']),[]).append((p['t'],'',k,''))
for c in('TW','RJ'):
    n=0
    for i in range(11):
        d=str(D.date(2026,12,23)+D.timedelta(i)); o=slots.op(c,d); n+=len(o); print(c,d,len(slots.O[(c,d)]),len(o),*o)
        for a in range(1):
            t=sorted(x[0] for x in slots.O[(c,d)]); m=slots.m
            for x,y in zip(t,t[1:]):
                if m(y)-m(x)<20: print('  COLLISION',x,y)
    print(c,'open',n)
