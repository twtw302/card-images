import json,glob,csv,datetime as D
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
rd=lambda i:[e['node'] for e in json.load(open(glob.glob(R+f'*{i}*')[0]))[0]['edges']]
L=rd('01Ag8hRDDjja');N={n['id']:n for i in('012f46TB','01SvhdzK','01PVc6iM','01M8fqwn','01Ag8hRD') for n in rd(i)}
C=json.load(open('caps.json'));P=json.load(open('plan.json'));bad=0;W=[]
key=dict(HEALTHAGES='medicare-birthdays-health-insurance-changes',UTMAAGE='family-custodial-account-age-by-state',MEDCOUPLE='medicare-couple-yearly-cost-2027',CARTAX='cars-property-tax-30000-by-state',LTCYEARS='ltc-years-of-care-men-vs-women',DOCQ4='medicare-questions-new-doctor',TRUMPDIV='family-trump-account-divorced-parents',JOINT='home-two-joint-accounts-list',MEDIGAP='medicare-what-is-medigap',WILLTRUST='estate-will-vs-trust-vs-forms-which-controls',STAYHOME='estate-draft-rule-could-pay',JEWELRY='home-insure-new-jewelry',SPOUSECREDIT='offcore-spouse-bad-credit-affect-score',PAYAPPS='sec-payment-apps-purchase-protection',APPRAISAL='home-low-appraisal-options',IRSINTEREST='tax-irs-interest-late-refund',WEDDING='offcore-pressure-spend-more-wedding',STATEREFUND='tax-state-refund-taxable-federal',HOBBYLOSS='tax-deduct-hobby-collection-loss',CLOSING='home-negotiate-mortgage-at-closing')
old=dict(JOINT='6ad668b97e11d3ac329db38f',MEDIGAP='6aad97ae748b5adcff50a717',WILLTRUST='69bdad1db1433313990ca759',STAYHOME='6ad67eb04c3eb5b1a6698888',WEDDING='6ab6778b242d41cf78d0e706')
for k,p in P.items():
    ids=[];s=k.split('-')[-1]
    for ch,t,x in [(C[k]['page'],p['t'],C[k]['cap'])]+([('IG',p['ig'],C[k]['ig'])] if p['ig'] else []):
        w=(D.datetime.fromisoformat(p['d']+'T'+t)+D.timedelta(hours=6)).strftime('%Y-%m-%dT%H:%M')
        m=[n for n in L if CH[n['channelId']]==ch and n['text'].strip()==x.strip() and n['dueAt'][:16]==w and n['assets'][0]['image']['altText']==C[k]['alt']]
        if len(m)!=1: bad+=1; print('BAD',k,ch,len(m)); ids.append('?')
        else: ids.append(m[0]['id'])
    tag=('REFRESH FULL'+('; RETITLE' if s!='WILLTRUST' else '')+f'; original {old[s]}') if s in old else 'CHAT'+('; BROAD' if s=='CARTAX' else '')
    if s=='LTCYEARS': tag+='; RESTRICTED CATEGORY'
    W.append([k,k,key[s],C[k]['page'],'chat20','2026-12-23','refresh' if s in old else 'chat','BOXED',C[k]['file']+'.html',C[k]['head'],C[k]['cap'][:100].replace('\n',' '),ids[0],'SCHEDULED','2026-12-23',f"{tag}; {p['d']}T{p['t']}; image {p['hex']}; fact-checked in chat Dec 23"+(f"; IG {ids[1]} {p['ig']}" if len(ids)>1 else '')])
print('bad',bad,'read',len(L))
f=csv.writer(open('2026-12-23-chat20.csv','w'));f.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','));f.writerows(W)
bf='../../grok/brief.md';b=open(bf).read().rstrip()
if 'chat batch of 20' not in b:
    for pg,nm in(('TW','The Ways To Wealth'),('RJ','R.J. Weiss page')): b+=f'\n\n### Added December 23, chat batch of 20, {nm}\n'+'\n'.join(f"- {P[k]['d'][5:]} {C[k]['head']}" for k in P if C[k]['page']==pg)
    open(bf,'w').write(b+'\n')
m=lambda s:int(s[:2])*60+int(s[3:])
SL={'TW':'03:31 04:15 05:00 05:53 06:46 07:39 09:25 11:11 12:04 12:57 13:50 14:43 15:36 16:29 17:22 18:15 19:08 20:01 20:54 21:47'.split(),'RJ':'06:19 07:12 08:05 08:58 12:30 13:23 14:16 16:55 17:48 18:41 19:34 21:20'.split()}
O={}
for n in N.values():
    t=D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6);O.setdefault((CH[n['channelId']],str(t.date())),[]).append(t.strftime('%H:%M'))
for c in('TW','RJ','IG'):
    tot=0
    for i in range(9):
        d=str(D.date(2026,12,25)+D.timedelta(i));t=sorted(O.get((c,d),[]))
        for x,y in zip(t,t[1:]):
            if m(y)-m(x)<20: print('COLLISION',c,d,x,y)
        if c!='IG': o=[s for s in SL[c] if all(abs(m(s)-m(x))>20 for x in t)];tot+=len(o);print(c,d,len(t),*o)
    print(c,'open',tot)
