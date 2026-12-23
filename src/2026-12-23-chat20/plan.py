import json,secrets,shutil,hashlib,os
import nb
C=json.load(open('caps.json'));IG={'TW-20261223-CHT-CARTAX':'18:45','RJ-20261223-CHT-JEWELRY':'07:42','RJ-20261223-CHT-SPOUSECREDIT':'09:28','RJ-20261223-CHT-PAYAPPS':'18:45'}
O=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
h=lambda f:'sha256:'+hashlib.sha256(open(f,'rb').read()).hexdigest()+':'+os.path.abspath(f)
for l in nb.PL.split('\n'):
    k,d,t=l.split(); x=O.get(k,{}).get('hex') or secrets.token_hex(8); v=C[k]
    shutil.copy('o/'+v['file']+'.jpg','../../c/'+x+'.jpg')
    O[k]=dict(d=d,t=t,ig=IG.get(k,''),hex=x,txt=h(f't/{k}.txt'),igtxt=h(f't/{k}.ig.txt') if k in IG else '',n=len(v['cap']))
    print(k,d,t,O[k]['ig'],x,len(v['cap']),O[k]['txt'][7:71])
json.dump(O,open('plan.json','w'),indent=1)
