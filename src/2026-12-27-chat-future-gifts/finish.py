import json,csv,io
C=json.load(open('caps.json')); s=open('captions.md').read()
h=s[:s.index('CAPTION\n')]; v=s[s.index('VERIFICATION (checked'):]
b='CAPTION\n'+C['cap']+'\n\nFIRST COMMENT\n'+C['fc']+'\n\nAUTHOR REPLIES\n'+'\n'.join(f'{i}. (To "{q}") {r}' for i,(q,r) in enumerate(zip(C['repq'],C['rep']),1))+'\n\nIG CAPTION\n'+C['ig']+'\n\nALT TEXT\n'+C['alt']+'\n\n'
open('captions.md','w').write(h+b+v)
