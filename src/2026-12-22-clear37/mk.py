import json
from caps import C
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
D="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
for k,v in C.items(): v['text']=v['body']+'\n\n'+v['tag']+'\n\n'+PS+'\n\nR.J. Weiss, CFP®\n\n'+D
json.dump(C,open('caps.json','w'),ensure_ascii=False,indent=1)
for p in('rj','twtw'):
    open(f'/home/claude/c37/caps-{p}.txt','w').write('\n\n'.join(f"### {k}\n{v['body']}\nFIRST COMMENT: {v['fc']}\nREPLY 1: {v['r1']}\nREPLY 2: {v['r2']}\nALT: {v['alt']}" for k,v in C.items() if k.startswith(p)))
