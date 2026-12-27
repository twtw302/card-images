import json,glob,datetime as D,statistics as S,re,os,pickle,bisect
from zoneinfo import ZoneInfo
Z=ZoneInfo("America/Chicago")
N={"60e330b5564ea7071b34235e":"TW","69987939d6f8d304f9343c13":"RJ"}
A={}
for p in json.load(open('/home/claude/yr/posts.json')):
    if p['channelId'] in N:A[p['id']]=p
for f in glob.glob("/tmp/claude-tool-results/*/*.txt"):
    try:d=json.load(open(f))
    except Exception:continue
    for x in (d if isinstance(d,list) else [d]):
        if isinstance(x,dict) and "edges" in x:
            for e in x["edges"]:
                p=e["node"]
                if p["status"]=="sent" and p["channelId"] in N and p.get("metrics"):
                    o=A.get(p["id"])
                    if o is None or (p.get("metricsUpdatedAt")or"")>=(o.get("metricsUpdatedAt")or""):A[p["id"]]=p
M=lambda n,k:next((m['value'] for m in n['metrics'] if m['type']==k),0) or 0
R=[]
O={k:v['h'] for k,v in json.load(open('/home/claude/hs/ocr.json')).items() if v}
def hd(L):
    if not L:return ''
    big=[l for l in L[:9] if l[1]>=38]
    return ' '.join(l[3] for l in big[:4])
for f in('/home/claude/yr/ocr.json','/home/claude/yr/ocr_recent.json'):
    for k,v in json.load(open(f)).items():
        if k not in O and v:O[k]=hd(v)
for n in A.values():
    t=D.datetime.fromisoformat((n.get('sentAt') or n['dueAt']).replace('Z','+00:00')).astimezone(Z)
    a=(n['assets'] or [{}])[0]
    R.append(dict(id=n['id'],pg=N[n['channelId']],t=t,imp=M(n,'impressions'),sh=M(n,'shares'),re=M(n,'reactions'),co=M(n,'comments'),text=n['text'],src=a.get('source',''),alt=(a.get('image')or{}).get('altText') or '',h=O.get(n['id'],'')))
for pg in('TW','RJ'):
    L=sorted([r for r in R if r['pg']==pg],key=lambda r:r['t']);T=[r['t'].timestamp() for r in L]
    for r in L:
        x=r['t'].timestamp();a=bisect.bisect(T,x-3*86400);b=bisect.bisect(T,x+3*86400)
        m=S.median([q['imp'] for q in L[a:b] if q['imp']>0] or [1]);r['x']=r['imp']/m;r['m']=m
pickle.dump(R,open('R.pkl','wb'))
if __name__=='__main__':
    print(len(R),max(r['t'] for r in R));C={}
    for r in R:C.setdefault((r['pg'],r['t'].strftime('%m')),[]).append(r)
    for k in sorted(C):
        L=C[k];v=[r['imp'] for r in L];print(k,len(L),'med',int(S.median(v)),'>250k %.1f%%'%(100*sum(i>=250000 for i in v)/len(v)),'>1M',sum(i>=1e6 for i in v),'hl',sum(bool(r['h']) for r in L))
