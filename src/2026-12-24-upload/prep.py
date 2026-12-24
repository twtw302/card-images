import json,glob,re,shutil
T=[f for f in glob.glob('/root/.claude/projects/*/*.jsonl')]
D={}
def walk(o):
    if isinstance(o,str):
        if o.startswith('{"method":"project_read"'):
            try: j=json.loads(o); D[j['path'].split('/')[-1]]=j['content']
            except Exception: pass
    elif isinstance(o,dict): [walk(v) for v in o.values()]
    elif isinstance(o,list): [walk(v) for v in o]
for f in T:
    for l in open(f):
        if 'project_read' in l:
            try: walk(json.loads(l))
            except Exception: pass
W='''twtw-cht-brokerage-transfer-lock-12-firms rj-cht-7-security-questions-dont-answer rj-cht-6-scam-excuses-to-click rj-cht-face-id-does-bank-get-your-face rj-cht-unsubscribe-or-block-emails rj-cht-lose-brokerage-fraud-protection-5 rj-cht-ai-assistant-email-5-limits rj-cht-guest-wifi-which-devices rj-cht-password-managers-who-can-see'''.split()
for w in W: open('h/'+w+'-2026-12-22.html','w').write(D[w+'-2026-12-22.html'])
shutil.copy('../2026-12-23-c/twtw-rer-medicare-savings-programs-part-b-2027-2026-12-23.html','h/')
shutil.copy('../2026-12-23-chat-weddings/rj-cht-13-wedding-money-decisions-2026-12-23.html','h/')
for n in ('chat-captions-2026-12-22-cyber-10.md','factcheck-fixes-2026-12-24.md'): open(n,'w').write(D[n])
