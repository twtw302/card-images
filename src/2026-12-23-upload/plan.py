import json,secrets,shutil,hashlib,os
C=json.load(open('caps.json'));P={'TW-20261223-RER-08':('2026-12-24','20:01',''),'TW-20261222-RER-20':('2026-12-24','21:47','22:17'),'TW-20261223-RER-01':('2026-12-25','12:04',''),'TW-20261223-RER-05':('2026-12-28','11:11','11:41'),'RJ-20261222-CHT-POINTS12':('2026-12-28','16:55',''),'RJ-20261223-RER-02':('2026-12-28','21:20','21:50'),'RJ-20261222-RER-04':('2026-12-29','14:16','15:16'),'TW-20261222-RER-21':('2026-12-30','13:50',''),'TW-20261223-RER-04':('2026-12-31','12:57',''),'RJ-20261223-CHT-INVOP13':('2027-01-02','16:55',''),'TW-20261222-RER-23':('2027-01-04','19:08',''),'TW-20261223-RER-02':('2027-01-05','09:25',''),'TW-20261222-RER-22':('2027-01-08','15:36','')}
O=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
for k,(d,t,g) in P.items():
    x=O.get(k,{}).get('hex') or secrets.token_hex(8); v=C[k]; shutil.copy('o/'+v['file']+'.jpg','../../c/'+x+'.jpg')
    h=lambda f:'sha256:'+hashlib.sha256(open(f,'rb').read()).hexdigest()+':'+os.path.abspath(f)
    O[k]=dict(d=d,t=t,ig=g,hex=x,txt=h(f't/{k}.txt'),igtxt=h(f't/{k}.ig.txt') if g else '')
    print(k,d,t,g,x,O[k]['txt'][:80],O[k]['igtxt'][:78]); 
json.dump(O,open('plan.json','w'),indent=1)
