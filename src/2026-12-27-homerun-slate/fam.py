import pickle,re,json,glob,datetime as D,numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
R=pickle.load(open('J2.pkl','rb'))
from zoneinfo import ZoneInfo
Z=ZoneInfo("America/Chicago");N={"60e330b5564ea7071b34235e":"TW","69987939d6f8d304f9343c13":"RJ"}
Q=[]
for k in("01U7yFd2","018MpkXa","01EjhUQk"):
    for e in json.load(open(glob.glob(f"/tmp/claude-tool-results/*/*{k}*")[0]))[0]["edges"]:
        p=e["node"]
        if p["status"] in("scheduled","draft"):
            a=(p["assets"]or[{}])[0]
            Q.append(dict(id=p["id"],pg=N[p["channelId"]],t=D.datetime.fromisoformat(p["dueAt"].replace("Z","+00:00")).astimezone(Z),imp=0,x=0,text=p["text"],hl=((a.get("image")or{}).get("altText")or"")[:100],h='',alt=((a.get("image")or{}).get("altText")or""),st=p["status"],srcg='Q',sh=0))
A=R+Q
def cl(t):
    t=re.split(r'\n#the|P\.S\.|R\.J\. Weiss, CFP',t)[0]
    return re.sub(r'\d[\d,\.]*','0',t)
D0=[((r.get('h') or r['hl'] or '')+' ')*3+' '+cl(r['text'])+' '+r['alt'][:200] for r in A]
V=TfidfVectorizer(ngram_range=(1,2),min_df=2,max_df=.05,sublinear_tf=True,stop_words='english').fit_transform(D0)
def fam(i,th=.33):
    s=np.asarray((V@V[i].T).todense()).ravel()
    return [(j,s[j]) for j in np.argsort(-s)[:60] if s[j]>=th and A[j]['pg']==A[i]['pg']]
if __name__=='__main__':
    ref=D.datetime(2027,1,5,tzinfo=Z)
    for pg,lo in(('TW',330000),('RJ',240000)):
        W=[i for i,r in enumerate(A) if r['pg']==pg and r['imp']>=lo and r['x']>=6]
        W.sort(key=lambda i:-A[i]['imp']);seen=set();print('=====',pg,len(W))
        for i in W:
            if i in seen:continue
            F=fam(i);seen|={j for j,_ in F}
            runs=sorted([A[j] for j,_ in F],key=lambda r:r['t']);last=runs[-1]['t']
            if (ref-last).days<30:continue
            big=[r for r in runs if r['imp']]
            print('* %s | %s'%((A[i].get('h') or A[i]['hl'])[:90],' '.join('%s:%dk/%.0fx'%(r['t'].strftime('%m%d'),r['imp']/1000,r['x']) for r in big[-9:])))
