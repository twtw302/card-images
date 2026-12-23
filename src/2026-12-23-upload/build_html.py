A='../2026-12-22-c/';B='../2026-12-23-b/'
def cp(d,n,*subs):
    t=open(d+n+'.html').read()
    for a,b in subs:
        assert t.count(a)>=1,(n,a); t=t.replace(a,b)
    open('h/'+n+'.html','w').write(t); return t
t=open(A+'twtw-rer-mortgage-15-vs-30-principal-2026-12-22.html').read()
import re
print(re.findall(r'width:[\d.]+%">[34]%',t),re.findall(r'Checked[^<]*',t))
t=cp(A,'twtw-rer-mortgage-15-vs-30-principal-2026-12-22',('Checked Dec. 22, 2026','Checked Dec. 23, 2026'))
i=t.index('Year 15<'); j=t.index('4%</div>',i); assert j<t.index('Year 20<'); t=t[:j]+'3%'+t[j+2:]; open('h/twtw-rer-mortgage-15-vs-30-principal-2026-12-22.html','w').write(t)
cp(A,'rj-rer-amazon-commingling-7-checks-2026-12-22'); cp(A,'twtw-rer-spouse-dies-13-money-deadlines-2026-12-22'); cp(A,'twtw-rer-revocable-trust-what-goes-in-10-assets-2026-12-22')
t=cp(A,'twtw-rer-my-social-security-12-things-2026-12-22'); print(re.findall(r'<h1.*?</h1>',t))
t=open(B+'twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23.html').read()
print(re.findall(r'<div class="sec">.*?</div>|<div class="tr lo">.*?</div>|\.sec em\{[^}]*\}|\.tr \.c small[^}]*\}|<span class="n">[16]</span>.*?</p>|Checked[^<]*',t))
t=open(B+'rj-rer-do-not-call-6-calls-2026-12-23.html').read()
print(re.findall(r'\.st \.c\{[^}]*\}|\.sp \.x\{[^}]*\}|<div class="sp">.*?</div></div>|<div class="st">.*?</div></div>|\.st\{[^}]*\}|\.it\{[^}]*\}|\.stats\{[^}]*\}',t))
S66='.headline .hl{display:block;white-space:nowrap}\n.framing{font-size:24px;font-weight:500;color:var(--ink-soft);line-height:1.3;margin-bottom:16px}\n.framing b{color:var(--navy)}\n.card{flex-shrink:0;background:#fff;border:1px solid var(--hairline);border-radius:18px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 12px 32px rgba(41,51,82,0.07);overflow:hidden}\n.fn{font-size:15px;color:var(--slate);line-height:1.32;margin:10px 4px 8px}\n.panel{flex-shrink:0;background:var(--navy);border-radius:14px;padding:16px 26px 18px;margin-top:16px}\n.panel-label{font-size:16px;font-weight:700;color:#f0a9b4;letter-spacing:1.6px;text-transform:uppercase;margin-bottom:5px}\n.panel-text{font-size:26px;font-weight:500;color:var(--cream);line-height:1.28}\n'
c=cp(B,'twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23',('letter-spacing:.6px;text-transform:none;font-size:17px','letter-spacing:1.3px;font-size:17px'),('.tr .c small{font-family:var(--font-body);font-size:17px','.tr .c small{font-family:var(--font-body);font-size:22px'),("is yours, and can be collected from savings, a home, or wages.","is yours, and your state's law decides how much of your savings, home, or wages it can reach."),('The insurer sets the limits','The insurer usually sets the limits'))
cp(B,'rj-rer-do-not-call-6-calls-2026-12-23',('.st .c{text-wrap:balance;font-size:18px','.st .c{text-wrap:balance;font-size:22px'),('.sp .x{font-size:20px','.sp .x{font-size:22px'),('Not sure you did it years ago?','Signed up years ago?'))
t=open('h/twtw-rer-my-social-security-12-things-2026-12-22.html').read()
t=t.replace('<span class="hl">my Social Security, Before</span><span class="hl">and After You Claim</span>','<span class="hl">my Social Security,</span><span class="hl">Before and After You Claim</span>'); open('h/twtw-rer-my-social-security-12-things-2026-12-22.html','w').write(t)
TB=c[c.index(':root{'):c.index('.headline{')]; TF=c[c.index('<footer'):]
def tw(n,title,mark,css,body): open('h/'+n+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TB}{S66}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n{TF}')
def H(*l,s=''): return f'<h1 class="headline"{s}>'+''.join(f'<span class="hl">{x}</span>' for x in l)+'</h1>'
HL='.headline{font-family:var(--font-display);font-size:%dpx;font-weight:700;color:var(--navy);line-height:1.04;letter-spacing:-1.6px;margin:0 0 %dpx -3px}\n'
G='''.g{display:grid;grid-template-columns:248px 1fr 1fr;column-gap:0}
.th{background:var(--navy);color:var(--cream);font-size:16px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;padding:11px 20px}
.th.now{background:#3e74b4}
.c{padding:15px 20px;border-top:1px solid var(--hairline);font-size:22px;line-height:1.22;color:var(--ink-soft)}
.c.k{font-weight:700;color:var(--navy);font-size:22px}
.c.o{background:#f6f5f2}
.c.nw{background:var(--blue-tint);color:var(--navy)}
.c.nw b,.c.o b{font-family:var(--font-display);font-size:30px;line-height:1.05;display:block;margin-bottom:2px;color:var(--navy)}
.c.o b{color:#5b6478}
'''
def rows(L): return ''.join(f'<div class="c k">{a}</div><div class="c {x}">{b}</div><div class="c nw">{d}</div>' for a,x,b,d in L)
r=rows([("Roth 401(k), 403(b), 457(b), and Roth TSP","o","<b>Yearly RMDs</b>from RMD age. To skip them, you rolled to a Roth IRA first.","<b>No RMDs</b>while you are alive, since 2024. No rollover needed."),
("Age RMDs start","o","<b>72</b>70&#189; if you reached it before 2020","<b>73</b>75 if you were born in 1960 or later"),
("Missed RMD penalty","o","<b>50%</b>of the amount not taken","<b>25%</b>10% if you fix it within 2 years"),
("IRA gift to charity (QCD) limit","o","<b>$100,000</b>fixed, never rose with inflation","<b>$114,000</b>indexed now; it was $111,000 in 2026")])
r+='<div class="c k">Traditional 401(k)s and IRAs</div><div class="c o"><b>Yearly RMDs</b>taxed as income</div><div class="c nw" style="background:#f6f5f2;color:var(--ink-soft)"><b style="color:#5b6478">Unchanged</b>yearly RMDs, taxed as income</div>'
tw('twtw-rer-roth-401k-no-rmds-3-changes-2027-2026-12-23','Your Roth 401(k) No Longer Has RMDs, and 3 More Rules for 2027','RMD',HL%(66,12)+G,H('Your Roth 401(k) No Longer','Has RMDs, and 3 More','Rules for 2027')+f'''<p class="framing">What the rules said before SECURE 2.0, and what applies now.</p>
<div class="card g"><div class="th">The rule</div><div class="th">Before SECURE 2.0</div><div class="th now">Now, in 2027</div>{r}</div>
<div class="panel"><div class="panel-label">The part most people miss</div><div class="panel-text">The Roth exemption ends at death. <b>Most heirs other than a spouse must empty an inherited Roth within 10 years.</b></div></div>
<p class="fn">Sources: 26 U.S.C. 402A(d)(5), 401(a)(9), and 4974; IRS RMD FAQs; IRS Notice 2026-66 (2027 QCD limit); TSP. QCDs start at age 70&#189;. Checked Dec. 23, 2026.</p>''')
r=rows([("Earliest age","o","<b>62</b>or any age caring for their child under 16","<b>60</b>(50 if disabled), or any age caring for their child under 16"),
("Most it pays","o","<b>50%</b>of their full retirement age benefit, counting your own first","<b>100%</b>of what they got or were owed, delayed credits included"),
("At the earliest age","o","<b>32.5%</b>of their full benefit, at 62 if your full age is 67","<b>71.5%</b>of the full survivor amount at 60"),
("Marriage needed","o","<b>1 year</b>or a child together; 10 years if divorced","<b>9 months</b>with exceptions; 10 years if divorced"),
("Remarriage","x","<b>Ends it</b>for a divorced spouse","<b>Keeps it</b>if at 60 or later (50 if disabled)"),
("Switch later?","x","<b>No</b>filing for one files for both (born Jan. 2, 1954 or later)","<b>Yes</b>take one now, switch to the other later, as late as 70")])
tw('twtw-rer-spousal-vs-survivor-switch-70-2026-12-23','Spousal vs. Survivor Benefits, and the One That Lets You Switch at 70','Social Security',HL%(64,12)+G+'''.g{grid-template-columns:200px 1fr 1fr}.c{padding:10px 18px}
.c.nw b,.c.o b,.c.x b{font-family:var(--font-display);font-size:28px;line-height:1.05;display:inline;margin-right:6px;margin-bottom:0}
.c.x{background:var(--red-tint)}.c.x b{color:var(--red)}
.c.full{grid-column:1 / span 3;background:var(--ink-wash);color:var(--navy)}
''',H('Spousal vs. Survivor Benefits,','and the One That Lets You','Switch at 70')+f'''<p class="framing" style="margin-bottom:12px">Both are paid from your spouse's work record. The rules differ in 6 places.</p>
<div class="card g"><div class="th">The rule</div><div class="th">Spousal: spouse alive</div><div class="th now">Survivor: spouse died</div>{r}<div class="c full"><b>Still working before full retirement age?</b> Either check can be held back. In 2027, $1 for every $2 you earn over $25,560.</div></div>
<div class="panel" style="margin-top:12px"><div class="panel-label">The part most people miss</div><div class="panel-text">A widow at 60 can take the survivor check, <b>let her own grow to 70, then switch.</b></div></div>
<p class="fn">Sources: SSA POMS RS 00202.001, RS 00202.005, RS 00207.001, RS 00207.003, RS 00615.201, RS 00615.301, GN 00204.035; SSA 2027 COLA fact sheet. Checked Dec. 23, 2026.</p>''')
T=[("Social Security numbers","You (or one spouse, if joint) and the child, valid for work and issued by the return's due date"),("Age","Under 17 on December 31, 2026"),("Relationship","Your child, stepchild, foster child, sibling, or a descendant of one, like a grandchild"),("Residence","Lived with you more than half the year"),("Support","Did not pay more than half of their own support"),("Dependent","Claimed as a dependent on your return"),("Joint return","Did not file a joint return (except only to get a refund)"),("Citizenship","U.S. citizen, U.S. national, or resident alien")]
r=''.join(f'<div class="c n">{i}</div><div class="c k">{a}</div><div class="c">{b}</div>' for i,(a,b) in enumerate(T,1))
tw('twtw-rer-child-tax-credit-2026-8-tests-2026-12-23','The $2,200 Child Tax Credit on Your 2026 Taxes, and the 8 Tests to Qualify','Taxes',HL%(62,14)+'''.content{padding-top:24px}
.strip{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-bottom:14px;flex-shrink:0}
.st{background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;padding:10px 16px 12px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 12px 32px rgba(41,51,82,0.07)}
.st .v{font-family:var(--font-display);font-size:50px;font-weight:700;color:var(--navy);line-height:1.05}
.st .l{font-size:22px;color:var(--ink-soft);line-height:1.25;margin-top:2px}
.g{display:grid;grid-template-columns:60px 250px 1fr}
.th{background:var(--navy);color:var(--cream);font-size:16px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;padding:10px 18px}
.c{padding:10px 16px;border-top:1px solid var(--hairline);font-size:22px;line-height:1.24;color:var(--ink-soft)}
.c.n{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy);text-align:center;background:var(--ink-wash);line-height:1.1;width:auto;height:auto;border-radius:0;display:block}
.c.k{font-weight:700;color:var(--navy)}
.panel{padding:14px 26px 16px;margin-top:14px}
''',H('The $2,200 Child Tax Credit','on Your 2026 Taxes, and','the 8 Tests to Qualify')+f'''<div class="strip"><div class="st"><div class="v">$2,200</div><div class="l">per child, on the return you file in 2027</div></div><div class="st"><div class="v">$1,700</div><div class="l">refundable part, if you earned $2,500 or more</div></div><div class="st"><div class="v">$200K</div><div class="l">income for the full credit if single, $400K joint</div></div></div>
<div class="card g"><div class="th">#</div><div class="th">Test</div><div class="th">What it takes</div>{r}</div>
<div class="panel"><div class="panel-label">Miss a test?</div><div class="panel-text">If the child is still your dependent, you may get <b>the $500 credit for other dependents</b> instead. Above $200K / $400K, the credits drop $50 per $1,000.</div></div>
<p class="fn">2027 returns: $2,300 per child, up to $1,800 refundable. Sources: IRS, Child Tax Credit and Credit for Other Dependents (updated Dec. 15, 2026); 26 U.S.C. 24; Rev. Proc. 2026-35. Checked Dec. 23, 2026.</p>''')
M=[("Part B premium","More if 2025 income was over $112,000 single","$209.40/mo",""),("Part B deductible","Once a year, before Part B starts paying","$292/yr",""),("Doctors, outpatient care, equipment","Of the Medicare-approved amount, after the deductible","20% of each bill",""),("Hospital stay, days 1 to 60","Per benefit period, so it can come more than once a year","$1,776",""),("Hospital, days 61 to 90","After day 90: $888 a day on lifetime reserve days","$444/day",""),("Skilled nursing, days 21 to 100","Days 1 to 20 are $0. After day 100, all of it.","$222/day",""),("Pharmacy drugs","Most aren't covered by A or B. Part D caps what you pay.","$2,400 cap"," lt"),("Your yearly total","Original Medicare has no out-of-pocket maximum","No cap","red")]
r=''.join(f'<div class="row{" red" if k=="red" else ""}"><div><div class="job">{a}</div><div class="why">{b}</div></div><div class="freq{k if k==" lt" else ""}">{v}</div></div>' for a,b,v,k in M)
tw('twtw-rer-original-medicare-leaves-you-paying-2027-2026-12-23','What Original Medicare Leaves You Paying in 2027, and 2 Ways to Cover It','MEDICARE',HL%(60,14)+'''.row{display:grid;grid-template-columns:1fr 210px;align-items:center;column-gap:16px;padding:5px 22px;border-top:1px solid var(--hairline)}
.job{font-size:24px;font-weight:700;color:var(--navy);line-height:1.15}.why{font-size:22px;color:var(--ink-soft);line-height:1.16;margin-top:2px}
.freq{justify-self:end;font-size:22px;font-weight:700;color:var(--cream);background:var(--navy);border-radius:99px;padding:7px 16px;white-space:nowrap;text-align:center;min-width:190px}
.freq.lt{background:var(--blue-tint);color:var(--navy)}.row.red .freq{background:var(--red);color:#fff}.row.red{background:var(--red-tint)}
.th2{display:grid;grid-template-columns:1fr 210px;padding:8px 22px;background:var(--navy);color:var(--cream);font-size:16px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase}.th2 span:last-child{text-align:right}
.ways{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:12px;flex-shrink:0}.way{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:11px 18px 12px}
.way h3{font-family:var(--font-display);font-size:28px;color:var(--navy);line-height:1.1}.way .sub{font-size:16px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase;color:var(--slate);margin:2px 0 6px}.way p{font-size:22px;color:var(--ink-soft);line-height:1.24}.way p b{color:var(--navy)}
.takeaway{flex-shrink:0;position:relative;background:var(--soft-fill);border-radius:12px;padding:12px 24px 12px 32px;margin:12px 0 6px}.takeaway::before{content:'';position:absolute;left:0;top:12px;bottom:12px;width:5px;border-radius:99px;background:var(--navy)}
.takeaway-label{font-size:16px;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:1.4px;margin-bottom:3px}.takeaway-text{font-size:24px;font-weight:500;color:var(--navy);line-height:1.28}.fn{margin:9px 4px 8px}
''',H('What Original Medicare Leaves','You Paying in 2027, and','2 Ways to Cover It')+f'''<div class="card"><div class="th2"><span>Part A and Part B alone, 2027</span><span>Amount</span></div>{r}</div>
<div class="ways"><div class="way"><h3>Medigap</h3><div class="sub">Added to Original Medicare</div><p><b>Plan G pays the 20%, hospital, and nursing rows.</b> You still pay premiums and the $292.</p></div><div class="way"><h3>Medicare Advantage</h3><div class="sub">Replaces Original Medicare</div><p><b>A yearly in-network cap, up to $9,850.</b> You may need its network and referrals.</p></div></div>
<div class="takeaway"><div class="takeaway-label">Decide this one at 65</div><div class="takeaway-text">Your 6-month Medigap window starts the month you are 65 <b>and</b> have Part B. After it, you may not be able to buy a policy, or it may cost more.</div></div>
<p class="fn">Sources: CMS 2027 fact sheet, Part D and Advantage limits; Medicare &amp; You 2027. Checked Dec. 23, 2026.</p>''')
d=open('h/rj-rer-do-not-call-6-calls-2026-12-23.html').read()
RB=d[d.index(':root{'):d.index('.two{')]+d[d.index('.footer{'):d.index('.stats{')]; RF=d[d.index('<footer'):]
def rj(n,title,css,body): open('h/'+n+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RB}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>\n<main class="content">{body}</main>\n{RF}')
def V(x,c=''): return f'<b class="v {c}">{x}</b>'
P=[("American",V('40% fewer miles','l')+" with no status or AA card. 3&nbsp;per&nbsp;$1, not 5.","May 4"),("Southwest","Companion Pass takes "+V('140,000')+' points or 100 flights. <b class="l">New-card points won\'t count.</b>',"Jan 1"),("Amex Platinum","Fine Hotels + Resorts credit needs "+V('2 nights','l')+", not 1.","Jan 1"),("United","Status by spending, plus 4 flights. Top tier takes "+V('4,000 more','l')+" points.","Jan 1"),("Chase Sapphire Reserve, both cards","A "+V('$250','l')+' hotel credit ends. The Edit hotel list <b class="g2">adds 10,000+ homes</b>.',"Jan 1"),("Bilt to Hyatt",V('25% fewer','l')+" Hyatt points per transfer.","Jan 1"),("Hyatt","Rewards at "+V('10 nights','g2')+', not 20. New Globalists <b class="l">lose automatic award parking</b>.',"Jan 1"),("JetBlue",V('First-class upgrades','g2')+" for all Mosaic members, on domestic BlueFirst, if seats are open.","Feb 1"),("Alaska",'Earn by miles, price, or flights. <b class="g2">You choose.</b>',"Jan 1"),("Chase Reserve for Business","The Edit hotel credit doubles to "+V('$1,000','g2')+", up to $250 per 2-night stay.","Jan 1"),("Citi AAdvantage Platinum, Business","Annual fee rises to "+V('$150','l')+" from $99, at your next renewal.","Jan 24"),("Best Western","Becomes <b>WorldHotels Rewards</b>. Points carry over at the same value.","Jan 5")]
r=''.join(f'<div class="r"><div class="n">{i}</div><div class="p">{a}</div><div class="c">{b}</div><div class="d">{q}</div></div>' for i,(a,b,q) in enumerate(P,1))
rj('rj-cht-points-miles-12-changes-2027-2026-12-22','12 Travel Rewards Changes','''.masthead{padding:11px 48px}.content{padding:10px 36px 0}
.headline{font-size:62px;line-height:1.02;letter-spacing:-1.1px;margin:0}.deck{font-size:25px;font-weight:500;color:var(--ink-soft);text-align:center;margin:5px 0 3px}.deck b{color:var(--red)}
.r{display:grid;grid-template-columns:36px 246px 1fr 76px;column-gap:12px;align-items:center;border-bottom:1px solid var(--hairline);padding:5px 0}
.r .n{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--slate);width:36px;text-align:center}
.r .p{font-size:24px;font-weight:700;color:var(--navy);line-height:1.08}.r .c{font-size:24px;color:var(--ink-soft);line-height:1.12}.r .c b{color:var(--navy);font-weight:700}
.r .c b.v{font-family:var(--font-display);font-size:29px;line-height:.8;white-space:nowrap}.r .c b.l{color:var(--red)}.r .c b.g2{color:var(--blue)}.r .d{font-size:20px;font-weight:700;color:var(--slate);text-align:right;white-space:nowrap}
.do{background:var(--warm);border-left:6px solid var(--red);border-radius:12px;padding:8px 20px 9px;margin-top:7px}.do h2{font-family:var(--font-display);font-size:32px;color:var(--red);line-height:1.1;margin-bottom:2px}
.do p{padding:1px 0;display:grid;grid-template-columns:148px 1fr;font-size:24px;line-height:1.28;color:var(--ink-soft)}.do p b{color:var(--navy)}
.src{font-size:14px;line-height:1.3;margin-top:4px}.footer{padding:0 48px 5px;gap:0}.footer::before{content:none}.rj-face{width:50px;height:50px}
''',H('12 Travel Rewards Changes','Coming in 2027')+f'''<p class="deck">What you're losing, what you're gaining, and what to do by <b>December 31</b></p>{r}
<div class="do"><h2>What to Do by December 31</h2><p><b>Bilt</b><span>Hyatt stay planned? Transfer before you get 25% fewer points.</span></p><p><b>Amex</b><span>Use your second $300 on one Fine Hotels + Resorts night.</span></p><p><b>Chase</b><span>Book 2 prepaid nights at a listed hotel to use the $250 credit.</span></p><p><b>Southwest</b><span>Near 135,000 points? Finish for unlimited trips through 2027.</span></p><p><b>United</b><span>Have Premier status? Keep your card open to get starter points.</span></p></div>
<p class="src" style="color:var(--slate);text-align:center">Program and card terms checked Dec. 22, 2026. Annual fees: Amex Platinum $895, both Sapphire Reserve cards $795. Terms can change.</p>''')
O=[("What to own",[("One or two funds is enough for most people.","A low-cost target-date fund, or a U.S. fund plus an international one."),("I care more about the fee than the word &ldquo;index.&rdquo;","An expensive index fund is still an expensive fund."),("If you're decades from retiring, all stocks can be fine.","The real test is whether you'd hold on in a crash."),("&ldquo;100 minus your age&rdquo; is too cautious for most 30-year-olds.","It puts 30% in bonds with about 35 years of paychecks left.")]),
("How to do it",[("Early on, your savings rate beats your fund picks.","After 10 years, most of the balance is usually money you put in."),("Automating it beats knowing more.","Set it up once, raise it 1% at a time, and leave it invested."),("Before you debate funds, check that your Roth IRA is invested.","The deposit can sit in cash until you pick a fund."),("Maxing your 401(k) early can cost you part of the match.","Ask HR if your plan has a &ldquo;true-up&rdquo; before you do it."),("Roth or traditional isn't only about this year's bracket.","What you've already saved in each one matters too.")]),
("What to skip",[("AI may be a bubble. I still wouldn't try to time it.","Every era has its list of worries. Keep buying on schedule."),("Dividends aren't extra money.","The share price drops by about what gets paid out."),("A prediction market is a bet, not an investment.","Keep your investments, and your money, away from them."),("Shortcuts sell best when people feel behind.","The people who build wealth do the simple things for decades.")])]
b='';i=0
for h,L in O:
    b+=f'<section class="g"><div class="gh">{h}</div>'
    for a,s in L: i+=1; b+=f'<div class="o"><span class="n">{i}</span><div><div class="t">{a}</div><div class="s">{s}</div></div></div>'
    b+='</section>'
rj('rj-cht-13-investing-opinions-2026-12-23','13 Opinions I Have On Investing','''.content{padding:8px 48px 0}.pill{margin:10px 0 4px;padding:5px 16px}.headline{font-size:62px;letter-spacing:-1.4px;margin-bottom:12px;line-height:1.03}
.g{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:var(--shadow-card);overflow:hidden;margin-bottom:9px;flex-shrink:0}
.gh{background:var(--navy);color:var(--cream);font-size:17px;font-weight:700;letter-spacing:2.6px;text-transform:uppercase;padding:3px 22px}
.o{display:grid;grid-template-columns:66px 1fr;align-items:center;padding:5px 20px}.o+.o{border-top:1px solid var(--hairline)}
.o .n{font-family:var(--font-display);font-size:38px;font-weight:700;color:var(--red);line-height:1}.o .t{font-size:26px;font-weight:600;color:var(--navy);line-height:1.2;letter-spacing:-.2px}.o .s{font-size:22px;color:var(--ink-soft);line-height:1.22}
''','<span class="pill">Everyday money &middot; My view</span>'+H('13 Opinions I Have On Investing')+b)
