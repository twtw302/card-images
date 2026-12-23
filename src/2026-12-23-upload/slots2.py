import json,glob,datetime as D
f=glob.glob('/tmp/claude-tool-results/*/*018562jink*')[0]
L=[e['node'] for e in json.load(open(f))[0]['edges']]
for n in L:
    t=D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
    if t.date()<=D.date(2027,1,12): print({'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}.get(n['channelId']),t.strftime('%m-%d %H:%M'),(n['assets'][0]['image'].get('altText') if n['assets'] else n['text'])[:75].replace('\n',' '))
