import re,html
S='/home/claude/card-images/src/2026-12-22-b/'
t=open(S+'twtw-rer-salt-cap-2027-every-income-2026-12-22.html').read()
TB=t[t.index(':root{'):t.index('.takeaway-text{')]; TB+='.takeaway-text{font-size:24px;font-weight:500;color:var(--navy);line-height:1.28}\n'
TB=TB.replace('line-height:1.3;margin-bottom:10px}\n.framing b','line-height:1.3;margin-bottom:14px}\n.framing b')
TF=t[t.index('<footer'):]
r=open(S+'rj-rer-paycheck-8-things-2027-2026-12-22.html').read()
RB=r[r.index(':root{'):r.index('.headline{font-size:62px')]; RF=r[r.index('<footer'):]
D='-2026-12-22'
def tw(name,title,mark,css,body):
    open(f'h/twtw-rer-{name}{D}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TB}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n{TF}')
def rj(name,title,css,body):
    open(f'h/rj-rer-{name}{D}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RB}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>\n<main class="content">{body}</main>\n{RF}')
def H(*l,c=''): return f'<h1 class="headline"{c}>'+''.join(f'<span class="hl">{x}</span>' for x in l)+'</h1>'

# RER-08
data="""Florida +53,150 +12.9|Arizona +21,440 +18.2|N. Carolina +8,963 +5.5|Texas +6,854 +2.0|S. Carolina +5,525 +6.5|Nevada +3,189 +7.1|Idaho +2,953 +11.3|Georgia +2,935 +2.1|Tennessee +2,557 +2.4|Oregon +2,483 +3.5|Alabama +1,508 +1.9|Kansas +1,206 +2.7|Utah +1,053 +3.2|Maine +949 +3.6|Delaware +798 +4.6|Mississippi +649 +1.4|Oklahoma +501 +0.8|Colorado +313 +0.4|Arkansas +214 +0.4|Nebraska -205 -0.7|Montana -216 -1.1|Rhode Island -286 -1.6|Washington -420 -0.4|New Mexico -476 -1.4|N. Hampshire -481 -2.0|Alaska -574 -6.9|Washington, D.C. -628 -7.5|Wisconsin -695 -0.7|N. Dakota -706 -6.2|Wyoming -752 -8.2|S. Dakota -843 -5.9|Hawaii -955 -3.8|Vermont -960 -8.1|Louisiana -979 -1.4|Kentucky -1,391 -2.0|Indiana -1,403 -1.4|Iowa -1,530 -2.9|W. Virginia -1,692 -4.8|Virginia -1,703 -1.3|Missouri -3,078 -3.1|Connecticut -3,584 -5.9|Minnesota -4,314 -5.0|Maryland -4,342 -4.8|Pennsylvania -4,482 -2.0|Massachusetts -4,720 -4.3|Ohio -4,804 -2.5|Michigan -6,253 -3.7|New Jersey -9,832 -7.0|Illinois -12,280 -6.3|California -19,240 -3.5|New York -23,420 -7.4""".split('|')
assert len(data)==51
rows=[]
for i,x in enumerate(data,1):
    s,v,q=x.rsplit(' ',2); rows.append(f'<div class="r {"g" if v[0]=="+" else "l"}"><span class="k">{i}</span><span class="s">{s}</span><span class="v">{v}</span><span class="t">{q}</span></div>')
hd='<div class="r hd"><span>#</span><span>State</span><span class="v">Net / yr</span><span class="t">Per 1k</span></div>'
tw('retirees-move-50-states','Where Retirees Move in All 50 States, and Where They Leave','RETIREMENT','''
.content{padding:24px 44px 0 44px}.headline{font-size:56px;letter-spacing:-1.5px;margin:0 0 8px -3px}.framing{font-size:22px;margin-bottom:10px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;flex-shrink:0}
.col{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 20px rgba(41,51,82,0.06);overflow:hidden}
.r{display:grid;grid-template-columns:34px 1fr 104px 70px;align-items:center;padding:0 14px;height:30.6px;font-size:22px;border-top:1px solid #f0eee9}
.r:nth-child(even){background:#f7f8fb}
.r.hd{height:32px;background:var(--navy)!important;color:var(--cream);font-size:15px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;border-top:none}
.k{color:var(--slate);font-size:17px;font-variant-numeric:tabular-nums}.s{color:var(--navy);font-weight:600;white-space:nowrap}
.v,.t{text-align:right;font-variant-numeric:tabular-nums;font-weight:700}.t{font-weight:500;font-size:22px}.r.hd .v,.r.hd .t{font-size:15px;font-weight:700}
.g .v,.g .t{color:var(--blue-text)}.l .v,.l .t{color:var(--red)}.fn{margin:8px 4px 6px}.fn b{color:var(--navy)}''',
H('Where Retirees Move in All 50 States,','and Where They Leave')+'<p class="framing">Net gain or loss of adults 65+ per year from moves between states, 2015 to 2019. <b>Per 1k</b> is the rate per 1,000 residents 65+, which puts small states on equal footing.</p><div class="cols"><div class="col">'+hd+''.join(rows[:26])+'</div><div class="col">'+hd+''.join(rows[26:])+'</div></div><p class="fn"><b>Blue</b> gained older residents, <b>red</b> lost them. Arizona had the highest rate (+18.2 per 1,000), ahead of Florida (+12.9). Source: U.S. Census Bureau, Older Americans\' domestic migration, 2015 to 2019 (P23-218, Table 3), the latest 50-state count. Checked Dec. 22, 2026.</p>')

# RER-01
def e(a,b,c,d,k=''): return f'<div class="tr {k}"><div class="emp">{a}</div><div class="hrs">{b}<small>{c}</small></div><div class="what">{d}</div></div>'
tw('part-time-health-insurance-9-employers','Health Insurance From Your Part-Time Job, and the Hours 9 Employers Require','HEALTH COVERAGE','''
.headline{font-size:62px}
.tbl{flex-shrink:0;margin-bottom:12px}
.tr{display:grid;grid-template-columns:262px 294px 1fr;align-items:center;border-top:1px solid var(--hairline)}
.tr>div{padding:10px 16px}.th.tr{border-top:none}.th.tr>div{padding:10px 16px}
.emp{font-family:var(--font-display);font-size:27px;font-weight:700;color:var(--navy);line-height:1.1}
.hrs{font-family:var(--font-display);font-size:30px;font-weight:700;color:var(--blue-text);line-height:1.0;white-space:nowrap}
.hrs small{display:inline;white-space:nowrap;margin-left:8px;font-family:var(--font-body);font-size:17px;font-weight:600;color:var(--slate)}
.what{font-size:23px;color:var(--ink-soft);line-height:1.22}
.band{background:var(--ink-wash);font-size:16px;font-weight:700;color:var(--navy);letter-spacing:1.4px;text-transform:uppercase;padding:7px 16px}
.no .hrs{color:var(--red)}
.fed{flex-shrink:0;display:flex;align-items:center;gap:18px;background:#fff;border:1px solid var(--hairline);border-radius:12px;padding:8px 20px;margin-bottom:12px}
.fed .big{font-family:var(--font-display);font-size:44px;font-weight:700;color:var(--navy);white-space:nowrap}
.fed .t{font-size:22px;color:var(--ink-soft);line-height:1.24}''',
H('Health Insurance From Your','Part-Time Job, and the Hours','9 Employers Require')+'<p class="framing">From each employer\'s own benefits pages, as of Dec. 2026.</p><div class="card tbl"><div class="th tr"><div>Employer</div><div>Hours to qualify</div><div>What part-timers get</div></div><div class="band">Medical plan below 30 hours</div>'
+e('Federal jobs','16 to 32 hrs','career job','FEHB plans, cost share prorated')+e('Starbucks','20','weekly average','Medical, dental, and vision')+e('JPMorgan Chase','20','scheduled weekly','Medical, dental, and vision')+e('REI','20','yearly average','Health care benefits')+e('Target','25','hourly staff','Health benefits')
+'<div class="band">At 30 hours, or by total hours</div>'+e('Walmart','30','over 60 days','Medical (24 hrs in a few roles)')+e('Costco','600 hrs','or 180 days','Medical and core dental')
+'<div class="band">Limited or no medical for part-timers</div>'+e('Chipotle','Any','hourly crew','Preventive plan, dental, vision','no')+e('Home Depot','None','full-time only','Dental and vision only','no')
+'</div><div class="fed"><div class="big">30 hrs</div><div class="t">The federal line: an employer with 50 or more full-time workers that skips coverage at 30 hours a week may owe the IRS a payment.</div></div><div class="takeaway"><div class="takeaway-label">Before you take the job</div><div class="takeaway-text">Ask HR your share of the premium and the waiting period. At 65 or older, ask whether the plan lets you delay Part B without a penalty.</div></div>')

# RER-04
def q(a,b,c,d): return f'<div class="tr"><span class="k">{a}</span><span class="m">{b}</span><span class="l">{c}</span><span class="l">{d}</span></div>'
tw('earned-income-credit-2026-file-even-if-owe-0','The 2026 Earned Income Credit, and Why You File Even if You Owe $0','TAXES','''
.headline{font-size:56px;margin-bottom:14px}.framing{font-size:25px}.tbl{margin-bottom:16px}
.tr{display:grid;grid-template-columns:1.25fr 1fr 1.15fr 1.15fr;column-gap:14px;align-items:center;padding:12px 22px;border-top:1px solid var(--hairline)}
.tr:nth-child(odd){background:#f7f8fb}.tr.h{background:var(--navy);border-top:none;padding:10px 22px}
.tr.h span{color:var(--cream);font-size:16px;font-weight:700;letter-spacing:1.1px;text-transform:uppercase;line-height:1.2}
.tr span{text-align:right}.tr span:first-child{text-align:left}
.tr .k{font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--navy)}
.tr .m{font-family:var(--font-display);font-size:34px;font-weight:700;color:var(--blue-text)}
.tr .l{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums}
.stats{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:16px}
.st{background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;padding:10px 16px 12px}
.st b{display:block;font-family:var(--font-display);font-size:40px;color:var(--navy);line-height:1.05}.st.r b{color:var(--red)}
.st i{display:block;font-style:normal;font-size:22px;color:var(--ink-soft);line-height:1.22;margin-top:3px}
.rules{margin-bottom:16px}
.rule{display:flex;gap:14px;align-items:baseline;padding:9px 22px;border-top:1px solid var(--hairline);font-size:22px;color:var(--ink-soft);line-height:1.25}
.rule:first-child{border-top:none}.rule b{color:var(--navy)}.rule .n{width:30px;height:30px;font-size:16px;flex-shrink:0;align-self:center}
.navy{flex-shrink:0;background:var(--navy);border-radius:14px;padding:14px 26px;margin-bottom:6px}
.navy .tl{font-size:16px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#aab2c8;margin-bottom:3px}
.navy p{font-size:26px;font-weight:500;color:var(--cream);line-height:1.28}.navy p b{color:#fff}''',
H('The 2026 Earned Income Credit,','and Why You File Even if You Owe $0')+'<p class="framing">The credit is <b>refundable</b>: what\'s left after your tax is paid to you as a refund. <b>The IRS can only pay it if you file a return.</b></p><div class="card tbl"><div class="tr h"><span>Qualifying children</span><span>Most you can get</span><span>Income limit, single or head of household</span><span>Income limit, married filing jointly</span></div>'
+q('None','$664','$19,540','$26,820')+q('1 child','$4,427','$51,593','$58,863')+q('2 children','$7,316','$58,629','$65,899')+q('3 or more','$8,231','$62,974','$70,244')
+'</div><div class="stats"><div class="st"><b>$2,894</b><i>average credit, 2024 returns</i></div><div class="st r"><b>1 in 6</b><i>eligible workers missed it for 2023 (17.8%)</i></div><div class="st"><b>$12,200</b><i>investment income limit, 2026</i></div></div><div class="card rules"><div class="rule"><span class="n">1</span><span><b>You need earned income:</b> wages or self-employment, not only Social Security or a pension.</span></div><div class="rule"><span class="n">2</span><span><b>No qualifying child?</b> You (or your spouse) must be 25 to 64 at the end of 2026.</span></div><div class="rule"><span class="n">3</span><span><b>A valid Social Security number</b> by the return\'s due date, and U.S. citizen or resident all year.</span></div></div><div class="navy"><div class="tl">Missed a year?</div><p>You have 3 years to file. <b>A 2023 return with the credit can still be filed until April 15, 2027.</b></p></div><p class="fn">Income limits use AGI or earned income, whichever is larger. Sources: IRS Rev. Proc. 2025-32, sec. 3.06; 26 U.S.C. 32; IRS EITC statistics and participation rates; IRS, How to claim the EITC. Checked Dec. 22, 2026.</p>')

# RER-13
def rw(a,b): return f'<div class="row"><span>{a}</span><span class="v">{b}</span></div>'
tw('cd-interest-social-security-tax-2027','When $8,000 of CD Interest Raises Your Taxes on Social Security in 2027','TAXES','''
.scen .row{display:flex;justify-content:space-between;align-items:baseline;padding:10px 24px;border-top:1px solid var(--hairline);font-size:23px;color:var(--ink-soft)}
.scen .v{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy)}
.scen .ttl{font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--navy);padding:12px 24px 4px}
.strip{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin:16px 0 0}
.cell{background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;padding:12px 16px 12px}.cell.r{border-top-color:var(--red)}
.cell .num{font-family:var(--font-display);font-size:50px;font-weight:700;color:var(--navy);line-height:1.05;font-variant-numeric:tabular-nums}.cell.r .num{color:var(--red)}
.cell .lb{font-size:22px;color:var(--ink-soft);line-height:1.22;margin-top:4px}
.bars{margin:16px 0 0}.bl{display:flex;justify-content:space-between;font-size:22px;color:var(--ink-soft);margin-top:10px}
.bl b{font-family:var(--font-display);font-size:28px;color:var(--navy)}.bl b.r{color:var(--red)}
.bar{height:26px;border-radius:99px;background:var(--ink-wash);margin-top:5px;overflow:hidden}.bar span{display:block;height:100%;border-radius:99px;background:var(--navy)}.bar span.r{background:var(--red)}
.pay{flex-shrink:0;background:var(--navy);border-radius:16px;padding:16px 26px;margin:16px 0 0}
.pay .k{font-size:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#f0c9ce}.pay .t{font-size:26px;font-weight:500;color:var(--cream);line-height:1.3;margin-top:4px}''',
H('When $8,000 of CD Interest','Raises Your Taxes on','Social Security in 2027')+'<p class="framing">CD interest is taxed as ordinary income. Once a single retiree\'s provisional income passes <b>$34,000</b>, each dollar of it also makes <b>85 cents</b> more of Social Security taxable.</p><div class="card scen"><div class="ttl">Carol, 71, single, 2027 tax rules</div>'+rw('IRA withdrawals','$20,000')+rw('Social Security','$28,000')+rw('$200,000 in CDs at an assumed 4%','$8,000')
+'</div><div class="strip"><div class="cell"><div class="num">$0</div><div class="lb">Federal tax without the CD interest</div></div><div class="cell r"><div class="num">$1,496</div><div class="lb">Federal tax with the CD interest</div></div><div class="cell r"><div class="num">$14,800</div><div class="lb">Added to her income: $8,000 interest plus $6,800 of Social Security</div></div></div><div class="bars"><div class="bl"><span>Her tax bracket</span><b>12%</b></div><div class="bar"><span style="width:38.5%"></span></div><div class="bl"><span>Federal tax per dollar of CD interest</span><b class="r">18.7%</b></div><div class="bar"><span class="r" style="width:60%"></span></div></div><div class="pay"><div class="k">What she keeps</div><div class="t">$6,504 of the $8,000 after federal tax. Below $25,000 of provisional income, none of a single filer\'s Social Security is taxed.</div></div><p class="fn">Provisional income: other income plus half of Social Security. Lines of $25,000 and $34,000 single are set in 26 U.S.C. 86 and not indexed. 2027 deductions: $16,600 standard, $2,100 extra at 65, $6,000 senior deduction (through 2028). Rev. Proc. 2026-35. State tax not included. Checked Dec. 22, 2026.</p>')

# RER-07
mm=[('JAN','Estimate your spending and <b>stress-test the plan</b> against a bad market year.'),('FEB','<b>Line up health coverage</b> for every month until Medicare at 65.'),('MAR','Consolidate accounts, pay off high-interest debt, and <b>build cash reserves</b>.'),('APR','Finish <b>2026 IRA contributions by April 15</b>, up to <span class="r">$7,500</span>, or $8,600 at 50+.'),('MAY',"Plan money before 59½. <b>Leave a job in or after the year you turn 55</b>, and that plan's 401(k) skips the 10% penalty."),('JUN','Decide whether staying put, downsizing, renting, or moving <b>fits your budget</b>.'),('JUL',"<b>Live on your retirement income</b> for a month, and plan how you'll spend your time."),('AUG','Update your will, powers of attorney, health directives, and <b>every beneficiary form</b>.'),('SEP','<b>Check your Social Security earnings record</b> and your pension details.'),('OCT','Finalize health insurance and review life and <b>long-term care coverage</b>.'),('NOV','Notify your employer and use leftover benefits. On job coverage past 65? You have <b>8 months after it ends</b> to join Part B.'),('DEC','Set up withdrawals, <b>adjust tax withholding</b>, and mark the transition.')]
tw('retire-month-by-month-2027','Your Month-by-Month 2027 Checklist for the Year Before You Retire','RETIREMENT','''
.content{padding:24px 44px 0 44px}.headline{font-size:60px;margin:0 0 10px -3px}.framing{font-size:23px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px 14px;flex-shrink:0}
.m{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 20px rgba(41,51,82,0.06);display:flex;overflow:hidden}
.mn{width:78px;flex-shrink:0;background:var(--navy);color:var(--cream);display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700}
.mn .ab{font-size:17px;letter-spacing:1.6px}.mt{padding:9px 14px 9px 16px;font-size:22px;line-height:1.22;color:var(--ink-soft)}
.mt b{color:var(--navy);font-weight:700}.mt .r{color:var(--red);font-weight:700}
.takeaway{padding:11px 24px 11px 32px;margin-top:12px;margin-bottom:0}.fn{margin:8px 4px 6px}''',
H('Your Month-by-Month 2027','Checklist for the Year','Before You Retire')+'<p class="framing">One job a month, in the right order, so nothing gets forced at the end.</p><div class="grid">'+''.join(f'<div class="m"><div class="mn"><span class="ab">{a}</span></div><div class="mt">{b}</div></div>' for a,b in mm)+'</div><div class="takeaway"><div class="takeaway-label">Turning 65 that year?</div><div class="takeaway-text">Your Medicare sign-up window is <b>7 months</b>: 3 before your birthday month, that month, and 3 after.</div></div><p class="fn">Sources: IRS (IRA limits, Pub. 590-A, early-distribution exceptions), 42 CFR 407.14 and 406.24 (Medicare enrollment). The age-55 exception applies to employer plans, not IRAs. Checked Dec. 22, 2026.</p>')

# RER-14
def d(a,b,c,k): return f'<div class="row"><div><div class="h">{a}</div><div class="d">{b}</div></div><div class="pill {k}">{c}</div></div>'
tw('spouse-dies-who-pays-debt','When Your Spouse Dies, Who Pays Their Debt?','ESTATE','''
.headline{font-size:70px}
.lk .row{display:grid;grid-template-columns:1fr 250px;gap:0 18px;padding:8px 22px;border-top:1px solid var(--hairline);align-items:center}
.lk .hd{display:grid;grid-template-columns:1fr 250px;gap:0 18px;padding:9px 22px}
.lk .h{font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--navy);line-height:1.12}.lk .d{font-size:22px;color:var(--ink-soft);line-height:1.24;margin-top:2px}
.pill{border-radius:10px;padding:8px 12px;font-size:22px;font-weight:600;line-height:1.15;text-align:center}
.pill.b{background:var(--blue-tint);color:#2b5a91}.pill.r{background:var(--red-tint);color:var(--red)}.pill.g{background:var(--ink-wash);color:var(--navy)}
.ss{flex-shrink:0;background:var(--navy);border-radius:16px;padding:14px 24px;margin-top:14px}
.ss .k{font-size:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#f0c9ce}.ss .t{font-size:24px;font-weight:500;color:var(--cream);line-height:1.3;margin-top:4px}.ss .t b{color:#fff}''',
H('When Your Spouse Dies,','Who Pays Their Debt?')+'<p class="framing" style="font-size:26px">Usually the estate, not you. <b>Before you pay a collector, ask whose name is on the debt.</b> The FTC names four cases where you can owe it.</p><div class="card lk"><div class="th hd"><span>The debt</span><span>Who pays it</span></div>'
+d('Debt in their name alone','Paid from the estate first. If the estate runs out, unsecured creditors go unpaid.','The estate, not you','b')+d('A joint account or a loan you co-signed','You signed for it, so it stays yours after the death.','You owe it','r')+d('The mortgage on the house','The loan stays attached to the home, whoever keeps it.','Whoever keeps the house','g')+d('Marriage debt in a community property state','AZ, CA, ID, LA, NV, NM, TX, WA, WI, even if your name was never on it.','You may owe it','r')+d('Some health care bills','In states whose laws make a spouse pay certain family expenses.','You may owe it','r')+d('Their estate, if you are the executor',"Only if you skip your state's probate rules for paying creditors.",'You may owe it','r')
+'</div><div class="ss"><div class="k">Your Social Security check</div><div class="t">A spouse\'s debt does not reduce it, and private creditors cannot take it. Your bank must protect <b>2 months</b> of direct deposits. The exceptions are your own debts: federal taxes and federal debts like defaulted student loans (each up to <b>15%</b>), child support, and alimony.</div></div><p class="fn">Sources: FTC, Debts and Deceased Relatives; 42 U.S.C. 407 and 659; 31 C.F.R. 212 and 285.4 (the first $750 a month is protected from federal debt offsets); 26 U.S.C. 6331(h). State law varies. Checked Dec. 22, 2026.</p>')

# RER-16
def p(k,b,l,h,x): return f'<div class="prob"><div class="pl"><div class="k">{k}</div><div class="big">{b}</div><div class="lab">{l}</div></div><div class="pr"><h3>{h}</h3>{x}</div></div>'
tw('early-retiree-3-problems-2027','3 Problems Every Early Retiree Has to Solve Before 65','RETIREMENT','''
.prob{flex-shrink:0;display:grid;grid-template-columns:250px 1fr;background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 12px 32px rgba(41,51,82,.07);margin-bottom:12px;overflow:hidden}
.pl{background:var(--ink-wash);padding:14px 18px;display:flex;flex-direction:column;justify-content:center}
.pl .k{font-size:16px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:var(--slate)}
.pl .big{font-family:var(--font-display);font-weight:700;font-size:52px;color:var(--navy);line-height:1.02;margin:4px 0 4px;font-variant-numeric:tabular-nums}
.pl .lab{font-size:17px;font-weight:600;color:var(--ink-soft);line-height:1.25}.pr{padding:12px 22px 12px 22px}
.pr h3{font-family:var(--font-display);font-size:30px;color:var(--navy);margin-bottom:2px;white-space:nowrap}
.pr p{font-size:22px;color:var(--ink-soft);line-height:1.27;margin-bottom:4px}.pr p b{color:var(--navy)}.pr p.r{color:var(--red);font-weight:600}
.ways{list-style:none}.ways li{font-size:22px;color:var(--ink-soft);line-height:1.24;padding:4px 0;border-top:1px solid var(--hairline)}.ways li:first-child{border-top:none}.ways b{color:var(--navy)}
.miss{flex-shrink:0;background:var(--red-tint);border-radius:12px;padding:12px 24px 12px 32px;margin:2px 0 6px;position:relative}.miss::before{content:'';position:absolute;left:0;top:12px;bottom:12px;width:5px;border-radius:99px;background:var(--red)}''',
H('3 Problems Every Early Retiree','Has to Solve Before 65')+'<p class="framing">Plans break down not from a lack of savings, but from three problems that arrive before Medicare. <b>2027 numbers.</b></p>'
+p('1. Health insurance','$63,840','2027 subsidy cliff for one person. Couple: $86,560','Credits follow income, not net worth','<p><b>Counts:</b> traditional IRA and 401(k) withdrawals, Roth conversions, capital gains, untaxed Social Security.</p><p><b>Does not count:</b> Roth IRA contributions taken back, brokerage principal, HSA money for medical bills.</p><p class="r">$1 over: no credit, and advance credit is repaid in full.</p>')
+p('2. The bridge','59&frac12;','The age the 10% early withdrawal penalty ends','5 ways to reach money before 59&frac12;','<ul class="ways"><li><b>Roth IRA contributions:</b> out anytime, no tax or penalty</li><li><b>Taxable brokerage:</b> no penalty, gains taxed</li><li><b>Rule of 55:</b> 401(k) of a job left in or after the year you turn 55</li><li><b>72(t) equal payments:</b> fixed to the later of 59&frac12; or 5 years</li><li><b>Roth conversion ladder:</b> each conversion waits 5 years</li></ul>')
+p('3. Tax window','$51,050','Top of the 0% gains bracket, single, 2027. Joint: $102,100','The low-income years are a window','<p>Between the last paycheck and Social Security or RMDs, income is often at its lowest. Roth conversions and 0% gain harvesting <b>compete for the same room.</b></p><p>The window closes when RMDs begin: <b>age 73</b> today, rising to 75 in 2033.</p>')
+'<div class="miss"><div class="takeaway-label" style="color:var(--red)">How the 3 connect</div><div class="takeaway-text">A Roth conversion counts twice: it can push gains out of the 0% bracket and push income over the subsidy cliff. Plan all three together.</div></div><p class="fn">Cliff: 400% of the 2026 poverty guideline, used for 2027 coverage (48 states; higher in AK and HI). Gains line is taxable income. Checked Dec. 22, 2026.</p>')

# RER-10
b10=[('Extra Help (Part D)','SOCIAL SECURITY','Income under $23,940 ($32,460 couple); $5.80 generic','$0','premium, deductible'),('Medicare Savings Programs','STATE MEDICAID','QMB, SLMB, or QI pays your Part B premium','$209.40','a month, 2027 Part B'),('VA Aid and Attendance','THE VA','Wartime vets or survivors who need daily help','$35,730','max a year, with spouse'),('SNAP at 60 and older','STATE SNAP OFFICE','Medical costs over $35 a month come off your income','$306','max a month, 1 person'),('LIHEAP','STATE ENERGY OFFICE','Help with heating and cooling bills','Varies','by state'),('Weatherization','STATE WAP AGENCY','Insulation, sealing, and furnace work for your home','$372+','avg yearly savings'),('State drug assistance','STATE PROGRAM','Help with drug costs Medicare leaves to you','Varies','by state'),('Property tax relief','COUNTY ASSESSOR','Senior exemptions, freezes, or deferrals on your home','Varies','by state'),('Tax help at no charge','IRS VITA OR TCE SITE','VITA for income about $70,244 or less; TCE for 60+','$0','to have it filed'),('Lifeline','NATIONAL VERIFIER','Phone or internet bill; via Medicaid, SNAP, SSI, or income','$9.25','a month off')]
tw('government-benefits-10-retirees-2027','10 Government Benefits for Retirees Worth Checking in 2027','RETIREMENT','''
.headline{font-size:57px}.rows{margin-bottom:6px}.row{display:flex;align-items:center;gap:14px;padding:11px 18px;border-top:1px solid var(--hairline)}
.row:nth-child(even){background:#f7f8fb}.row:first-child{border-top:none}.row .n{width:34px;height:34px;font-size:18px;flex-shrink:0}.s{flex:1;min-width:0}
.s b{display:block;font-family:var(--font-display);font-size:24px;color:var(--navy);line-height:1.15}.s i{display:block;font-style:normal;font-size:22px;color:var(--ink-soft);line-height:1.22}
.s em{font-family:var(--font-body);font-style:normal;font-size:16px;font-weight:600;color:var(--blue-text);letter-spacing:.3px;margin-left:12px}
.v{width:215px;flex-shrink:0;text-align:right;font-family:var(--font-display);font-weight:700;font-size:30px;color:var(--navy);line-height:1.05}
.v small{display:block;font-family:var(--font-body);font-size:16px;font-weight:600;color:var(--slate);margin-top:2px}''',
H('10 Government Benefits for Retirees','Worth Checking in 2027')+'<p class="framing">None of these find you. <b>You have to apply,</b> and each row names where.</p><div class="card rows">'+''.join(f'<div class="row"><span class="n">{i}</span><div class="s"><b>{a}<em>APPLY: {b}</em></b><i>{c}</i></div><div class="v">{v}<small>{w}</small></div></div>' for i,(a,b,c,v,w) in enumerate(b10,1))+'</div><p class="fn">Sources: Medicare.gov (Extra Help, Medicare Savings Programs, 2026 limits, 2027 costs); CMS 2027 Part B fact sheet; VA pension rates eff. Dec. 1, 2026; USDA FNS SNAP FY2027; 7 CFR 273.9; DOE WAP; IRS VITA/TCE; 47 CFR 54.403. Checked Dec. 22, 2026.</p><div class="takeaway"><div class="takeaway-text"><b>One screener checks them all:</b> the National Council on Aging\'s BenefitsCheckUp.</div></div>')

# RER-05
m12=[('Automate',['One automatic savings transfer','Cancel unused subscriptions','Save 1% more if cash and debt are stable']),('Legal papers',['Review your will and power of attorney','Confirm the people named still fit','Store papers where family can find them']),('Beneficiaries',['Check beneficiaries on every account','Check how accounts are titled','Make them match your will']),('Tax feedback',["Review last year's refund or bill",'Adjust your withholding','Top up the emergency fund']),('Insurance',['Review home and auto coverage','Check the limits still fit','Match deductibles to your cash']),('Investments',['Review your stock and bond mix','Rebalance only if off target','Confirm the risk still fits']),('Midyear reset',['Compare savings and debt to your goal','Make one change for the next 6 months']),('Credit',['Check all 3 credit reports for errors',"Freeze your credit if you aren't applying"]),('Work benefits',['Get the full employer match','Review total contributions','Adjust if your income changed']),('Health coverage',['Compare health plan options','Check HSA and FSA deadlines','Review disability coverage']),('Family and taxes',['Recheck life insurance','Plan tax moves and gifts by Dec. 31']),('Snapshot',['Update your net worth','Compare it year over year','Pick one thing to simplify'])]
tw('12-month-financial-checklist','A 12-Month Checklist to Get Your Financial Life in Order','PLANNING','''
.headline{font-size:58px;margin-bottom:8px}
.grid{display:grid;grid-template-columns:1fr 1fr 1fr;grid-auto-rows:1fr;gap:10px;margin-bottom:10px}
.b{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:10px 14px 8px;box-shadow:0 1px 2px rgba(41,51,82,0.05)}
.b h3{display:flex;align-items:baseline;gap:8px;font-family:var(--font-display);font-size:24px;color:var(--navy);line-height:1.1;padding-bottom:6px;margin-bottom:5px;border-bottom:1px solid var(--hairline)}
.b h3 em{font-style:normal;font-family:var(--font-body);font-size:16px;font-weight:700;letter-spacing:1px;color:var(--blue-text);text-transform:uppercase;white-space:nowrap}
.b ul{list-style:none}.b li{position:relative;padding-left:16px;font-size:22px;line-height:1.2;color:var(--ink-soft);margin-bottom:4px}
.b li::before{content:'';position:absolute;left:2px;top:11px;width:6px;height:6px;border-radius:50%;background:var(--navy)}''',
H('A 12-Month Checklist to Get','Your Financial Life in Order')+'<p class="framing">Start in any month. Skip what doesn\'t apply. <b>One decision a month.</b></p><div class="grid">'+''.join(f'<div class="b"><h3><em>Month {i}</em>{a}</h3><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></div>' for i,(a,l) in enumerate(m12,1))+'</div>')

# RJ-02
it=[('6-digit or longer passcode','4 digits: 10,000 combinations. 6 digits: 1&nbsp;million. Face ID &amp; Passcode.'),('Theft protection','iPhone: Stolen Device Protection, in Face ID &amp; Passcode. Android: Settings, Google, All services.'),('No Control Center when locked',"So a thief can't switch on Airplane Mode. Face ID &amp; Passcode, Allow Access When Locked."),('Hide lock-screen previews','Keeps texted sign-in codes off a locked screen. Notifications, Show Previews, When Unlocked.'),('Ask before USB accessories','USB-C iPhone: Privacy &amp; Security, Wired Accessories, Ask for New Accessories.'),('Find My or Find Hub','Lock or erase a lost phone from another device. iPhone: Find My. Android: Find Hub.'),('Carrier account lock','Stops a number transfer. No cost: Verizon Number Lock, AT&amp;T Wireless Account Lock, T-Mobile Account Takeover Protection.'),('Passkey on your email','Holds up better against phishing than a password, Google says.'),('Backup codes for email','Your way back in if the phone is lost or wiped. Keep them somewhere off the phone.'),('Location only while using','Set apps to While Using the App, not Always. Privacy &amp; Security, Location Services.')]
I=[f'<div class="it"><div class="n">{i}</div><div class="t"><b>{a}</b><span>{b}</span></div></div>' for i,(a,b) in enumerate(it,1)]
rj('phone-settings-10-lock-down','10 Phone Settings to Lock Down in 10 Minutes','''.src{font-size:14px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:0 30px;margin-bottom:12px}.colh{font-size:17px;font-weight:700;letter-spacing:2px;color:var(--navy);text-transform:uppercase;border-bottom:3px solid var(--red);padding-bottom:6px}
.it{display:flex;gap:14px;padding:10px 0;border-bottom:1px solid var(--hairline)}.it .n{font-family:var(--font-display);font-size:34px;font-weight:700;color:var(--red);width:38px;flex-shrink:0;line-height:1;text-align:right}
.it .t b{display:block;font-size:22px;font-weight:700;color:var(--navy);letter-spacing:.3px;text-transform:uppercase;line-height:1.15;margin-bottom:3px}.it .t span{display:block;font-size:22px;color:var(--ink-soft);line-height:1.24}
.pay{background:var(--navy);border-radius:16px;padding:14px 24px;margin:6px 0 10px}.pay .l{font-size:16px;font-weight:700;letter-spacing:2px;color:#aab2c8}.pay .x{font-size:26px;color:#fff;line-height:1.3}.pay .x b{font-family:var(--font-display);font-size:30px}''',
'<span class="pill">Don\'t get taken &middot; Phone security</span>'+H('10 Phone Settings','to Lock Down in 10 Minutes',c=' style="font-size:64px"')+'<p class="framing">Every one is already on your phone or in your carrier\'s app. iPhone paths start in Settings.</p><div class="cols"><div><div class="colh">Lock screen and device</div>'+''.join(I[:5])+'</div><div><div class="colh">Accounts and remote</div>'+''.join(I[5:])+'</div></div><div class="pay"><div class="l">THE ONE TO DO FIRST</div><div class="x">A 4-digit passcode has <b>10,000</b> combinations. Six digits has <b>1 million</b>. Same phone, a 10-second change.</div></div><p class="src">Apple, Google, Verizon, AT&amp;T, and T-Mobile support pages, read Dec. 22, 2026. Menus vary by phone model and software version.</p>')

# RJ-01
def c(a,b,x,y,k='',z=''): return f'<div class="row {k}"><div>{a}</div><div>{b}</div><div>{x}</div><div class="{z}">{y}</div></div>'
sty='style="font-size:22px;color:var(--navy);line-height:1.28;"'
rj('costco-executive-break-even','The Costco Executive Break-Even Math, and Where Your Spend Lands','''.headline{font-size:57px}.src{font-size:14px}
.strip{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:12px;margin-bottom:12px}.cell{background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;box-shadow:var(--shadow-card);padding:8px 10px;text-align:center}
.cell b{display:block;font-family:var(--font-display);font-size:38px;color:var(--navy);line-height:1.1;font-variant-numeric:tabular-nums}.cell span{font-size:18px;color:var(--slate);font-weight:600}
.tb{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:var(--shadow-card);overflow:hidden;margin-bottom:12px}
.row{display:grid;grid-template-columns:1.15fr 1fr 1fr 1.3fr;align-items:center}.row+.row{border-top:1px solid var(--hairline)}
.row>div{padding:9px 12px;font-size:24px;line-height:1.15;color:var(--ink-soft);text-align:center;font-variant-numeric:tabular-nums}.row>div:first-child{text-align:left;font-family:var(--font-display);font-weight:700;color:var(--navy);font-size:28px}
.hd>div{background:var(--wash);font-family:var(--font-body)!important;font-weight:700;color:var(--navy)!important;font-size:16px!important;letter-spacing:1.2px;text-transform:uppercase;padding:9px 10px;line-height:1.2}
.neg{color:var(--red)!important;font-weight:700}.pos{color:var(--blue)!important;font-weight:700}.even{background:var(--warm)}.even>div{font-weight:700;color:var(--navy)}.cap{background:var(--bluet)}
.cat{background:var(--warm);border-left:5px solid var(--red);border-radius:12px;padding:9px 18px;margin-bottom:8px}.cat .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--red)}.cat .x{font-size:22px;color:var(--navy);line-height:1.28}
.test{background:#fff;border:1px solid var(--hairline);border-left:5px solid var(--navy);border-radius:12px;padding:9px 18px;margin-bottom:8px}''',
'<span class="pill">Everyday money &middot; Costco membership</span>'+H('The Costco Executive Break-Even','Math, and Where Your Spend Lands')+'<p class="framing">Executive costs $65 a year more than Gold Star and pays 2% back on qualifying purchases. Find your yearly Costco spend.</p><div class="strip"><div class="cell"><b>$65</b><span>Gold Star a year</span></div><div class="cell"><b>$130</b><span>Executive a year</span></div><div class="cell"><b>2%</b><span>reward, up to $1,250 a year</span></div></div><div class="tb"><div class="row hd"><div>Yearly spend</div><div>About a month</div><div>2% reward</div><div>After the $65 upgrade</div></div>'
+c('$1,000','$83','$20','You lose $45',z='neg')+c('$2,000','$167','$40','You lose $25',z='neg')+c('$3,250','$271','$65','Break even','even')+c('$5,000','$417','$100','You gain $35',z='pos')+c('$6,500','$542','$130','You gain $65',z='pos')+c('$10,000','$833','$200','You gain $135',z='pos')+c('$25,000','$2,083','$500','You gain $435',z='pos')+c('$62,500','$5,208','$1,250 (cap)','You gain $1,185','cap','pos')
+f'</div><div class="cat"><div class="l">EARNS NO 2% REWARD</div><div class="x">Gas, tobacco, Costco Shop Cards, stamps, cellphones and phone plans, food court, membership fees, tax and shipping, alcohol in 24 states, prescriptions in 3.</div></div><div class="test"><div class="x" {sty}><b>Costco\'s own terms:</b> the reward is not guaranteed to cover the fee, and only the primary and household cardholders\' purchases count.</div></div><div class="test" style="border-left-color:var(--blue)"><div class="x" {sty}><b>Executive also adds:</b> early shopping hours every day, and a $10 monthly credit on same-day delivery orders of $150 or more.</div></div><p class="src">Costco membership and Executive Rewards terms, read Dec. 22, 2026. Fees plus sales tax. Spend is before tax, less refunds.</p>')
