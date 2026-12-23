import json,glob,datetime as D
R='/tmp/claude-tool-results/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e/'
N={}
for i in('01Cij7Hu','01Tdqt8J','01Ca4UNS','01RT8wXV','01QD5eYu','01P8SCoN','017CPsPU'):
    for e in json.load(open(glob.glob(R+f'*{i}*')[0]))[0]['edges']: N[e['node']['id']]=e['node']
CH={'60e330b5564ea7071b34235e':'TW','69987939d6f8d304f9343c13':'RJ','60e33076d4de18f892f93055':'IG'}
Q={'TW':[],'RJ':[],'IG':[]}
for n in N.values():
    t=D.datetime.fromisoformat(n['dueAt'][:19])-D.timedelta(hours=6)
    a=((n['assets'] or [{}])[0].get('image') or {}).get('altText') or ''
    Q[CH[n['channelId']]].append(dict(id=n['id'],t=t,a=a.replace('\n',' '),x=n['text'],m=n['shareMode'],c=n['createdAt']))
for v in Q.values(): v.sort(key=lambda r:r['t'])
if __name__=='__main__':
    import collections
    for c in Q:
        print(c,len(Q[c]),Q[c][0]['t'],Q[c][-1]['t']);print(sorted((k,v) for k,v in collections.Counter(str(r['t'].date())[5:] for r in Q[c]).items()))
    for i in('01Cij7Hu','01Tdqt8J','01Ca4UNS','01RT8wXV','01QD5eYu','01P8SCoN','017CPsPU'):
        d=json.load(open(glob.glob(R+f'*{i}*')[0]))[0];print(i,d['pageInfo']['hasNextPage'],d['edges'][0]['node']['dueAt'],d['edges'][-1]['node']['dueAt'])
