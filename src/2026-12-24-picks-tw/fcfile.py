import json,sys
S='/tmp/claude-0/-home-claude-card-images/94d09e5f-9b69-52dc-8ae9-0d798b7428db/scratchpad/'
C=json.load(open('caps.json'))
import shutil
for k in sys.argv[1:]:
    v=C[k]; shutil.copy('o/'+v['file']+'.jpg',S+k+'.jpg')
    open(S+k+'_check.txt','w').write(f"TITLE: {v['head']}\n\n=== FACEBOOK CAPTION ===\n{v['cap']}\n\n=== INSTAGRAM CAPTION ===\n{v['ig'] or 'none'}\n\n=== FIRST COMMENT ===\n{v['fc']}\n\n=== AUTHOR REPLY 1 ===\n{v['rep'][0]}\n\n=== AUTHOR REPLY 2 ===\n{v['rep'][1]}\n\n=== ALT TEXT ===\n{v['alt']}\n")
    print(S+k+'.jpg',S+k+'_check.txt')
