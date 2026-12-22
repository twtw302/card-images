import json,glob,csv,datetime as D
f=max(glob.glob('/tmp/claude-tool-results/*/toolu_01C7EzDr*.txt'));N=[e['node'] for e in json.load(open(f))[0]['edges'] if e['node']['status']=='scheduled']
C=json.load(open('caps.json'));P=json.load(open('plan.json'));CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
for p in P:
    if 'doc-fees' in p['k']: p['d'],p['t']='2026-12-30','08:05'
bad=0
for p in P:
    for ch,t,fld in [(p['ch'],p['t'],'text')]+([('IG',p['ig'],'igtext')] if p.get('ig') else []):
        m=[n for n in N if CH.get(n['channelId'])==ch and n['text']==C[p['k']][fld]]
        want=(D.datetime.fromisoformat(p['d']+'T'+t)+D.timedelta(hours=6)).strftime('%Y-%m-%dT%H:%M')
        ok=len(m)==1 and m[0]['dueAt'][:16]==want and m[0]['assets'][0]['image']['altText']==C[p['k']]['alt']
        if not ok: bad+=1; print('BAD',p['k'],ch,len(m),want,m and m[0]['dueAt'])
        else: p['id' if ch!='IG' else 'igid']=m[0]['id']
print('scheduled',len(N),'bad',bad); json.dump(P,open('plan.json','w'),indent=1)
