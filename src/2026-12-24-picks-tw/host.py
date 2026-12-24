import json,secrets,shutil,sys,os,hashlib
C=json.load(open('caps.json')); O=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
h=lambda f:'sha256:'+hashlib.sha256(open(f,'rb').read()).hexdigest()+':'+os.path.abspath(f)
for k in sys.argv[1:]:
    x=O.get(k,{}).get('hex') or secrets.token_hex(8); shutil.copy('o/'+C[k]['file']+'.jpg','../../c/'+x+'.jpg')
    O.setdefault(k,{}).update(hex=x,txt=h('t/'+k+'.txt'),ig=h('t/'+k+'.ig.txt') if C[k]['ig'] else '')
    print(k,x,O[k]['txt'],O[k]['ig'],sep='\n ')
json.dump(O,open('plan.json','w'),indent=1)
