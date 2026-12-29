import json,secrets,shutil,hashlib,os
from check import C,R
h=lambda f:'sha256:'+hashlib.sha256(open(f,'rb').read()).hexdigest()+':'+os.path.abspath(f)
O=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
for k,ch,t in R:
    v=C[k]
    if ch=='IG':
        if k.endswith('EBIKE'): t='01-03 20:24'
        O[k]['ig']=t;open(f't/{k}.ig.txt','w').write(v['ig']);O[k]['igtxt']=h(f't/{k}.ig.txt');continue
    x=O.get(k,{}).get('hex') or secrets.token_hex(8);shutil.copy(v['img'],'../../c/'+x+'.jpg')
    open(f't/{k}.txt','w').write(v['cap']);O[k]=dict(ch=ch,t=t,hex=x,txt=h(f't/{k}.txt'),n=len(v['cap']),head=v['head'],fc=v['fc'],alt=v['alt'],fbid='',igid='')
json.dump(O,open('plan.json','w'),indent=1,ensure_ascii=False);print(len(O),min(o['n'] for o in O.values()))
