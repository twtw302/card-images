import json,glob,re,os
os.makedirs('h',exist_ok=True)
T='/root/.claude/projects/-home-claude/6e3c6b7d-8a98-55e0-8adc-eb35b8516b8e.jsonl'
D={}
def walk(o):
    if isinstance(o,str):
        if o.startswith('{"method":"project_read"'):
            try: j=json.loads(o); D[j['path'].split('/')[-1]]=j['content']
            except Exception: pass
    elif isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for l in open(T):
    if 'project_read' in l:
        try: walk(json.loads(l))
        except Exception: pass
print(len(D),[k for k in D if '12-2' in k][:60])
R='../2026-12-22-c/'
for f in ('rer-captions-2026-12-22-c.md',): D[f]=open(R+f).read()
def sec(doc,cid):
    t=D[doc]; b=t[t.index('## '+cid):]; m=re.search(r'\n## ',b[5:]); b=b[:m.start()+5] if m else b
    hs=[(m.group(1),m.start(),m.end()) for m in re.finditer(r'^(CAPTION|FIRST COMMENT|AUTHOR REPLIES|IG CAPTION|ALT TEXT|VERIFICATION|##.*verification)[^\n]*$',b,re.M)]
    o={}
    for i,(k,s,e) in enumerate(hs): o[k]=b[e:hs[i+1][1] if i+1<len(hs) else None].strip().rstrip('-').strip()
    return o
def reorder(c):
    p=c.split('\n\n'); tag=[x for x in p if re.fullmatch(r'#\w+',x)]; ps=[x for x in p if x.startswith('P.S.')]; nm=[x for x in p if x.startswith('R.J. Weiss, CFP')]; dc=[x for x in p if x.startswith('The content shared')]
    body=[x for x in p if x not in tag+ps+nm+dc]; assert len(tag)==len(nm)==len(dc)==1
    return '\n\n'.join(body+tag+ps+nm+dc)
F='factcheck-fixes-2026-12-23-%s.md'
S={'TW-20261222-RER-20':(F%'b1','twtw-rer-mortgage-15-vs-30-principal-2026-12-22'),'TW-20261223-RER-01':(F%'b1','twtw-rer-roth-401k-no-rmds-3-changes-2027-2026-12-23'),
'TW-20261223-RER-08':(F%'b2','twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23'),'RJ-20261223-RER-02':(F%'b2','rj-rer-do-not-call-6-calls-2026-12-23'),
'RJ-20261222-RER-04':(F%'b4','rj-rer-amazon-commingling-7-checks-2026-12-22'),'TW-20261223-RER-05':(F%'b5','twtw-rer-child-tax-credit-2026-8-tests-2026-12-23'),
'TW-20261222-RER-21':('rer-captions-2026-12-22-c.md','twtw-rer-my-social-security-12-things-2026-12-22'),'TW-20261223-RER-04':('rer-captions-2026-12-23.md','twtw-rer-original-medicare-leaves-you-paying-2027-2026-12-23'),
'TW-20261222-RER-23':(F%'b7','twtw-rer-spouse-dies-13-money-deadlines-2026-12-22'),'TW-20261223-RER-02':(F%'b8','twtw-rer-spousal-vs-survivor-switch-70-2026-12-23'),
'TW-20261222-RER-22':(F%'b8','twtw-rer-revocable-trust-what-goes-in-10-assets-2026-12-22'),'RJ-20261222-CHT-POINTS12':('chat-captions-2026-12-22-points-miles-12.md','rj-cht-points-miles-12-changes-2027-2026-12-22'),
'RJ-20261223-CHT-INVOP13':('chat-captions-2026-12-23-investing-opinions-13.md','rj-cht-13-investing-opinions-2026-12-23')}
C={}
for cid,(doc,h) in S.items():
    if 'CHT' in cid:
        D[doc]='## '+cid+'\n'+D[doc]
    s=sec(doc,cid); C[cid]={'file':h,'cap':reorder(s['CAPTION']),'fc':s['FIRST COMMENT'],'rep':s['AUTHOR REPLIES'],'ig':reorder(s['IG CAPTION']) if 'IG CAPTION' in s else ''}
    if h+'.html' in D: t=D[h+'.html']; src='project'
    else: t=open(R+h+'.html').read(); src='repo'
    open('h/'+h+'.html','w').write(t); print(cid,src,len(C[cid]['cap']),len(C[cid]['fc']),len(C[cid]['ig']),'__FACE__' in t, t.count('base64,'))
json.dump(C,open('caps0.json','w'),ensure_ascii=False,indent=1)
