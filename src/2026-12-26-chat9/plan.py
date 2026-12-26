import json,secrets,shutil,hashlib,os
C=json.load(open('caps.json'));O=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
h=lambda f:'sha256:'+hashlib.sha256(open(f,'rb').read()).hexdigest()+':'+os.path.abspath(f)
for l in open('plan.txt'):
    k,d,t,ig=l.split(); x=O.get(k,{}).get('hex') or secrets.token_hex(8); v=C[k]
    shutil.copy('o/'+v['file']+'.jpg','../../c/'+x+'.jpg')
    O[k]=dict(d=d,t=t,ig='' if ig=='-' else ig,hex=x,txt=h(f't/{k}.txt'),igtxt=h(f't/{k}.ig.txt') if ig!='-' else '')
    print(k,d,t,ig,x,O[k]['txt'],O[k]['igtxt'],'\n FC:',v['fc'],'\n ALT:',v['alt'])
json.dump(O,open('plan.json','w'),indent=1)
