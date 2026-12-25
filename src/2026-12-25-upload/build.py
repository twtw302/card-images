import re,secrets,shutil,json,hashlib,os,html,subprocess
t=open('../2026-12-12-upload/twtw-rer-free-photo-file-storage-8-places-2026-12-12.html').read()
def r(a,b,n=1):
    global t
    assert a in t,a
    t=t.replace(a,b,n)
r('.headline{font-family:var(--font-display);font-size:70px','.headline{font-family:var(--font-display);font-size:64px')
r('grid-template-columns:300px 1fr 1fr 56px;gap:14px;align-items:center;padding:10px 22px','grid-template-columns:262px 1fr 1fr 40px;gap:12px;align-items:center;padding:6px 20px')
r('border-top:0;padding:10px 22px;}','border-top:0;padding:9px 20px;}')
r('.tr.h span{font-size:13.5px','.tr.h span{font-size:16px')
r('.bv{font-size:17px','.bv{font-size:22px'); r('.pv{font-size:17px','.pv{font-size:22px'); r('.legend{display:flex;gap:26px;font-size:17px','.legend{display:flex;gap:26px;font-size:19px')
r('.c{font-size:18.5px;font-weight:500;color:var(--ink-soft);line-height:1.25;}','.c{font-size:22px;font-weight:500;color:var(--ink-soft);line-height:1.2;}')
r('padding:14px 26px 16px;margin-top:14px;','padding:12px 26px 14px;margin-top:12px;')
r('use the 5 GB.','use the&nbsp;5&nbsp;GB.'); r('checked Dec. 12, 2026','checked Dec. 25, 2026')
S='twtw-rer-free-photo-file-storage-8-places-2026-12-12.html'; open('h/'+S,'w').write(t)
# 12 Medicare terms, from the project copy (Dec 16 fact-check version)
base=t[t.index(':root{'):t.index('.headline{')]; foot=t[t.index('.footer{'):t.index('</style>')]
G=[('The four parts',[('Part A','Hospital stays and hospice. <b>Most pay no premium.</b>'),('Part B','Doctor visits. <b>$209.40 a month</b>, $292 deductible.'),('Part C','Medicare Advantage: a private plan for A, B, and usually D.'),('Part D','Drug coverage. National base premium <b>$41.33</b>.')]),
('How coverage works',[('Original Medicare','A and B. Any doctor who takes Medicare, no network.'),('Medigap','A private policy for costs A and B leave to you.'),('IRMAA','Surcharge above <b>$112,000</b> single, <b>$224,000</b> joint (2025 income).')]),
('Windows and penalties',[('Initial enrollment','7 months: 3 before, the month you turn 65, 3 after.'),('Special enrollment','<b>8 months</b> after job-based coverage ends. Not COBRA.'),('Medigap window','6 months from 65 and in Part B. Health can&rsquo;t block you or raise the price.'),('Part B penalty','<b>+10%</b> per full year late, usually for life.'),('Part D penalty','<b>+1%</b> of $41.33 per month without creditable drug coverage.')])]
n=0;b=''
for g,L in G:
    b+=f'<section class="grp"><div class="gh">{g}</div>'
    for a,d in L: n+=1; b+=f'<div class="t"><div class="k">{n}</div><div class="term">{a}</div><div class="def">{d}</div></div>'
    b+='</section>'
css='''.content{padding:28px 52px 0}.headline{font-family:var(--font-display);font-size:61px;font-weight:700;color:var(--navy);line-height:1.02;letter-spacing:-1.8px;margin:0 0 8px -3px}.headline .hl{display:block;white-space:nowrap}.framing{font-size:24px;font-weight:500;color:var(--ink-soft);line-height:1.3;margin-bottom:16px}
.grp{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 12px 32px rgba(41,51,82,.07);padding:8px 20px 3px;margin-bottom:8px}.gh{font-family:var(--font-display);font-size:23px;font-weight:700;color:var(--navy);padding-bottom:4px;border-bottom:2px solid var(--navy);margin-bottom:2px}
.t{display:grid;grid-template-columns:28px 218px 1fr;gap:10px;padding:9px 0;border-top:1px solid var(--hairline);align-items:baseline}.t:nth-of-type(2){border-top:none}.k{font-family:var(--font-display);font-size:18px;font-weight:700;color:var(--slate)}.term{font-size:22px;font-weight:700;color:var(--navy);line-height:1.2}.def{font-size:22px;font-weight:500;color:var(--ink-soft);line-height:1.22}.def b{color:var(--navy)}
.payoff{background:var(--navy);border-radius:14px;padding:12px 24px 13px;margin-bottom:6px;display:grid;grid-template-columns:1fr 220px;gap:16px;align-items:center}.pl{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#c9cfdd;margin-bottom:3px}.pt{font-size:22px;color:var(--cream);line-height:1.3;font-weight:500}.big{font-family:var(--font-display);font-size:54px;font-weight:700;color:#f3c3ca;text-align:right;line-height:1}.bigl{font-size:14px;font-weight:700;letter-spacing:1px;color:#c9cfdd;text-align:right;margin-top:4px}.src{font-size:14px;color:var(--slate);text-align:center;line-height:1.3}
'''
F=t[t.index('<footer'):t.index('</footer>')+9]
M='twtw-rer-medicare-terms-twelve-2026-12-16.html'
open('h/'+M,'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>12 Medicare Terms to Know Before 65, With the 2027 Numbers</title><style>\n{base}{foot}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">Medicare</span></div><main class="content"><h1 class="headline"><span class="hl">12 Medicare Terms to Know</span><span class="hl">Before 65, With the 2027 Numbers</span></h1><p class="framing">Most enrollment mistakes start with not knowing what these mean.</p>{b}<section class="payoff"><div><div class="pl">THE COST OF MISSING IT BY 2 YEARS</div><div class="pt">Sign up for Part B 24 months late and your 2027 premium is $251.30, not $209.40, for as long as you have Part B.</div></div><div><div class="big">$251.30</div><div class="bigl">A MONTH IN 2027</div></div></section><p class="src">Sources: CMS 2027 Part B premium notice; CMS 2027 Part D base premium; Medicare.gov. Checked Dec. 16, 2026.</p></main>{F}</div></body></html>')
w=open('../2026-12-12-upload/TW-20261212-RER-23.md').read()
cap=w[w.index('CAPTION\n')+8:w.index('\n\nFIRST COMMENT')].strip(); ig=w[w.index('IG CAPTION\n')+11:].strip()
end=cap[cap.index('P.S. If'):]
med='''📋 These 12 terms decide most Medicare mistakes, and every number on this card is now for 2027. The penalty example at the bottom comes from Medicare's own website: wait 2 years too long on Part B and you pay $251.30 a month in 2027 instead of $209.40.

Part B is the one with a monthly bill. In 2027 the standard premium is $209.40 and the yearly deductible is $292. Most people pay no premium for Part A.

IRMAA is the surcharge that catches people who had a big income year. For 2027 it starts above $112,000 for single filers and $224,000 for joint filers, and it's based on your tax return from 2 years earlier.

Your Initial Enrollment Period is 7 months: the 3 months before the month you turn 65, that month, and the 3 months after.

If you're still covered by a current job at 65, you can usually wait. You then get 8 months to sign up for Part B after the job or that coverage ends. COBRA and retiree coverage don't count as coverage from a current job.

The Medigap window is the term most people learn too late. It's a one-time 6-month period starting when you're 65 and enrolled in Part B. During it, a Medigap insurer can't turn you down or charge more because of your health.

The two penalties work differently. Part B adds 10% for each full 12 months you could have signed up and didn't. Part D adds 1% of the $41.33 national base premium for each month you went without creditable drug coverage. Both usually last as long as you have that coverage.

#thewaystowealthmedicare

'''+end
P={}
for k,f,q in (('storage',S,{'fb':cap,'ig':ig}),('medterms',M,{'fb':med})):
    subprocess.run(['python3','/home/claude/fc1220/render2.py','h/'+f,'o'])
    x=secrets.token_hex(8);shutil.copy('o/'+f[:-5]+'.jpg','../../c/'+x+'.jpg');P[k]=x;print(k,x,os.path.getsize('../../c/'+x+'.jpg'))
    for e,v in q.items():
        p=os.path.abspath(f't/{k}.{e}.txt');open(p,'w').write(v);print(e,len(v),f'sha256:{hashlib.sha256(v.encode()).hexdigest()}:{p}')
    for z in list(q.values())+[re.sub(r'<style.*?</style>|<[^>]+>',' ',open('h/'+f).read(),flags=re.S)]:
        print([z[max(0,m.start()-25):m.end()+15] for m in re.finditer(r'[\u2013\u2014]|\bfree\b|\.gov|\.com|\d{3}-\d{4}|quietly|crucial|unlock|everyone',z,re.I)])
json.dump(P,open('plan.json','w'))
