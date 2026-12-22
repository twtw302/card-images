import csv,collections,json
from gen_core import TWCSS,FOOT_TW,E
N=dict(l.split('=') for l in "AL=Alabama,AK=Alaska,AZ=Arizona,AR=Arkansas,CA=California,CO=Colorado,CT=Connecticut,DE=Delaware,FL=Florida,GA=Georgia,HI=Hawaii,ID=Idaho,IL=Illinois,IN=Indiana,IA=Iowa,KS=Kansas,KY=Kentucky,LA=Louisiana,ME=Maine,MD=Maryland,MA=Massachusetts,MI=Michigan,MN=Minnesota,MS=Mississippi,MO=Missouri,MT=Montana,NE=Nebraska,NV=Nevada,NH=New Hampshire,NJ=New Jersey,NM=New Mexico,NY=New York,NC=North Carolina,ND=North Dakota,OH=Ohio,OK=Oklahoma,OR=Oregon,PA=Pennsylvania,RI=Rhode Island,SC=South Carolina,SD=South Dakota,TN=Tennessee,TX=Texas,UT=Utah,VT=Vermont,VA=Virginia,WA=Washington,WV=West Virginia,WI=Wisconsin,WY=Wyoming".split(','))
F="01 AL 02 AK 04 AZ 05 AR 06 CA 08 CO 09 CT 10 DE 11 DC 12 FL 13 GA 15 HI 16 ID 17 IL 18 IN 19 IA 20 KS 21 KY 22 LA 23 ME 24 MD 25 MA 26 MI 27 MN 28 MS 29 MO 30 MT 31 NE 32 NV 33 NH 34 NJ 35 NM 36 NY 37 NC 38 ND 39 OH 40 OK 41 OR 42 PA 44 RI 45 SC 46 SD 47 TN 48 TX 49 UT 50 VT 51 VA 53 WA 54 WV 55 WI 56 WY".split();F=dict(zip(F[::2],F[1::2]))
def page(fn,title,topic,hl,framing,body,fnote,tl,tt,css,hs=58):
    h=''.join(f'<span class="hl">{x}</span>' for x in hl)
    open(fn+'.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(title)}</title><style>{TWCSS}
.headline{{font-size:{hs}px;margin-bottom:8px}}.framing{{font-size:23px;margin-bottom:9px;line-height:1.28}}.fn{{margin:6px 2px 7px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:0 22px;flex-shrink:0}}
.hd{{font-size:14px;font-weight:700;letter-spacing:.6px;white-space:nowrap;text-transform:uppercase;color:var(--slate);border-bottom:2px solid var(--navy);padding-bottom:4px}}
{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{topic}</span></div>
<main class="content"><h1 class="headline">{h}</h1><p class="framing">{framing}</p>{body}<p class="fn">{fnote}</p>
<div class="takeaway"><div class="takeaway-label">{tl}</div><div class="takeaway-text">{tt}</div></div></main>{FOOT_TW}</div></body></html>''')
RANK='''.hd,.r{display:grid;grid-template-columns:24px minmax(0,1fr) 96px %s;column-gap:7px;align-items:center}
.hd span:last-child,.v{text-align:right}.r{height:29.2px;border-bottom:1px solid var(--hairline)}
.k{font-size:14px;font-weight:700;color:var(--slate);text-align:right}.s{font-size:22px;font-weight:500;color:var(--navy);white-space:nowrap}
.b i{display:block;height:13px;border-radius:3px;background:#3b4666}.b i.lo{background:var(--red)}.b i.hi{background:var(--blue)}
.v{font-family:var(--font-display);font-size:22px;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums}.p{font-size:20px;font-weight:600;color:var(--ink-soft);text-align:right;font-variant-numeric:tabular-nums}'''
def two(rows,head):
    return '<div class="grid">'+''.join('<div class="col">'+head+''.join(rows[a:b])+'</div>' for a,b in((0,25),(25,50)))+'</div>'
# 2 paid off
o=[]
for r in csv.DictReader(open('b25081.dat'),delimiter='|'):
    g=r['GEO_ID']
    if g[:9]=='0400000US' and g[-2:] in F: o.append((int(r['B25081_E009'])/int(r['B25081_E001'])*100,F[g[-2:]]))
o=sorted((x for x in o if x[1]!='DC'),reverse=True);mx=o[0][0]
rows=[f'<div class="r"><span class="k">{i+1}</span><span class="s">{N[s]}</span><span class="b"><i class="{"hi" if i<10 else "lo" if i>39 else ""}" style="width:{v/mx*96:.0f}px"></i></span><span class="v">{v:.1f}%</span></div>' for i,(v,s) in enumerate(o)]
page('PAIDOFF','How Many Homes in Your State Are Paid Off, All 50 States Ranked','HOME',['How Many Homes in Your State','Are Paid Off, All 50 States Ranked'],
 'Share of owner-occupied homes with no mortgage in 2025. U.S.: <b>41.0%</b>.',
 two(rows,'<div class="hd"><span></span><span>State</span><span>Share</span><span>Paid off</span></div>'),
 'Paid off means no mortgage, contract to purchase, home equity loan, or similar debt. Homes, not people. Washington, D.C. is not ranked: 26.5%. Source: U.S. Census Bureau, 2025 American Community Survey, 1-year estimates, Table B25081. Checked Dec. 22, 2026.',
 'Who has no mortgage','Mostly older owners. Nationally, <b>PCT65</b> of owners 65 and up have no mortgage, against <b>PCTU65</b> of those under 65.',RANK%'74px',58)
# 65+ from B25027
u=next(r for r in csv.DictReader(open('b25027.dat'),delimiter='|') if r['GEO_ID']=='0100000US')
v=[int(u[f'B25027_E{i:03d}']) for i in range(1,18)]
# 3-9 with mort by age(<35,35-44,45-54,55-59,60-64,65-74,75+), 11-17 without
w65=v[15]+v[16];m65=v[7]+v[8];wu=sum(v[10:15]);mu=sum(v[2:7]);assert v[1]==sum(v[2:9]) and v[9]==sum(v[10:17])
print('65+',w65/(w65+m65),'under',wu/(wu+mu))
s=open('PAIDOFF.html').read().replace('PCT65',f'{w65/(w65+m65)*100:.0f}%').replace('PCTU65',f'{wu/(wu+mu)*100:.0f}%');open('PAIDOFF.html','w').write(s)
# 5 pensions
A=collections.defaultdict(lambda:[0,0])
for r in csv.DictReader(open('pen/u2025.csv',encoding='utf-8-sig')):
    if r['ITEM_CODE'] in('RX40','RJ20'): A[r['STATE']][r['ITEM_CODE']=='RJ20']+=float(r['ITEM_VALUE'] or 0)*float(r['FINAL_WEIGHT'])
P=sorted(((a/b,s) for s,(a,b) in A.items() if s!='DC'),reverse=True);mx=P[0][0]
rows=[f'<div class="r"><span class="k">{i+1}</span><span class="s">{N[s]}</span><span class="b"><i class="{"hi" if i<10 else "lo" if i>39 else ""}" style="width:{v/mx*58:.0f}px"></i></span><span class="p">${v/12:,.0f}</span><span class="v">${v:,.0f}</span></div>' for i,(v,s) in enumerate(P)]
json.dump({'pen':P,'own':o},open('data6.json','w'))
page('PENSION','What Retired Teachers, Police, and State Workers Collect in Your State','RETIREMENT',['What Retired Teachers, Police, and','State Workers Collect in Your State'],
 'Average state and local government pension in 2025. U.S.: <b>$33,124</b>.',
 two(rows,'<div class="hd"><span></span><span>State</span><span></span><span class="p" style="font-size:14px">A month</span><span>A year</span></div>'),
 'Method: total benefits paid divided by everyone receiving a check, including survivors, disability retirees, and people who worked only part of a career there. Before tax. Washington, D.C. is not ranked: $43,268. Source: U.S. Census Bureau, 2025 Annual Survey of Public Pensions, unit file. Checked Dec. 22, 2026.',
 'Before you compare','In some states many of these workers don\'t pay into Social Security on the job, so this may be their <b>main</b> monthly check.',(RANK%'70px 90px').replace('96px','58px').replace('column-gap:7px','column-gap:7px'),54)
# 6 property tax
R='''AL|Dec 31|Any owner
AK|Mar 15|Anchorage; varies
AZ|Mar 1|Widowed or disabled
AR|Oct 15|Any owner
CA|Feb 15|Any owner
CO|Jul 15|65+, 10 years in home
CT|May 15|65+ or disabled
DE|Apr 30|65+
FL|Mar 1|Any owner
GA|Apr 1|Any owner
HI|Sep 30|Honolulu; varies
ID|End of Dec|Any owner
IL|By county|Any owner
IN|Jan 15|Any owner
IA|Jul 1|Any owner
KS|Apr 15|55+, disabled, or child
KY|Dec 31|65+ or disabled
LA|By parish|Any owner
ME|Apr 1|Any owner
MD|May 1|Any owner
MA|Apr 1|65+, vets, disabled
MI|Jun 1|Any owner
MN|Dec 31|Any owner
MS|Apr 1|Any owner
MO|Apr 15|65+ or disabled
MT|Mar 1|Any owner
NE|Jun 30|65+, vets, disabled
NV|Jun 30|Any owner
NH|Apr 15|65+, vets, disabled
NJ|Fall|Income to $250,000
NM|30 days*|Any head of family
NY|Mar 1|65+, most towns
NC|Jun 1|65+ or disabled
ND|Apr 1|Any owner
OH|Dec 31|Any owner
OK|Mar 15|Any owner
OR|Apr 15|62+, disabled; a loan
PA|Mar 1|Any owner
RI|By town|Varies by town
SC|Jan 15|Any owner
SD|Mar 15|Any owner
TN|With bill|65+, vets, disabled
TX|Apr 30|Any owner
UT|Sep 15|Any owner
VT|Apr 15|Any owner
VA|Mar 31|65+; locals vary
WA|Dec 31|61+, vets, disabled
WV|Dec 1|65+ or disabled
WI|Jan 31|Any owner
WY|Mar 1|Any owner'''.split('\n')
rows=[]
for l in R:
    s,d,wh=l.split('|');early=d[:3] in('Jan','Feb','Mar')
    rows.append(f'<div class="r"><span class="s">{N[s]}</span><span class="d {"no" if early else ""}">{d}</span><span class="w {"a" if wh.startswith("Any") else ""}">{wh}</span></div>')
assert len(rows)==50;print('early',sum(' no' in r for r in rows),'any',sum('Any' in r for r in rows))
page('PTFILE','When to File for Your Property Tax Break in All 50 States','PROPERTY TAX',['When to File for Your Property','Tax Break in All 50 States'],
 'Last day to apply with your county, town, or state. <b style="color:var(--red)">Red</b> is due by March 31.',
 two(rows,'<div class="hd"><span>State</span><span>Last day</span><span>Open to</span></div>'),
 '*New Mexico: 30 days after the value notice is mailed. Michigan: June 1 for summer bills, Nov. 1 for winter. Wisconsin: only if the credit is missing from your bill. New Jersey: the last window closed Nov. 2, 2026. New York: STAR, for owners with income to $500,000, is a separate state sign-up. One main program per state; 65+ programs often have income limits. Weekend dates can shift. Sources: state statutes, tax agencies, and assessors, checked Dec. 22, 2026.',
 'File once, mostly','Most homestead breaks renew on their own. Moved, turned 65, or lost a spouse? <b>File again.</b>',
 '''.hd,.r{display:grid;grid-template-columns:158px 102px minmax(0,1fr);column-gap:7px;align-items:center}.r{height:28.6px;border-bottom:1px solid var(--hairline)}
.s{font-size:20px;font-weight:500;color:var(--navy);white-space:nowrap}.d{font-family:var(--font-display);font-size:20px;font-weight:700;color:var(--navy);white-space:nowrap}.d.no{color:var(--red)}
.w{font-size:17px;font-weight:500;color:var(--slate);white-space:nowrap}.w.a{color:var(--blue-text);font-weight:600}''',60)
# 1 eyes
L=[('40','Maryland'),('62','Maine'),('64','Georgia'),('65','Ohio, Oregon, South Dakota, Utah'),('69','Alaska'),('70','California, Iowa, Louisiana'),('71','Nevada'),('72','Nebraska'),('75','Indiana, Massachusetts, New Mexico, Virginia'),('79','Illinois, Texas'),('80','Florida')]
lad=''.join(f'<div class="ar"><span class="ag">{a}</span><span class="bar"><i style="width:{(int(a)-30)*3.0:.0f}px"></i></span><span class="st">{t}</span></div>' for a,t in L)
ev='Arizona, Colorado, Delaware, Hawaii, Idaho, Kansas, Kentucky, Minnesota, Missouri, Montana, New Hampshire, New York, North Dakota, Rhode Island, South Carolina, Washington, West Virginia, Wisconsin, Wyoming'
assert len(ev.split(','))==19
body=f'''<div class="card lad"><div class="th"><span>From age</span><span></span><span>Every renewal requires proof you can see well enough</span></div>{lad}</div>
<div class="bx"><div class="bh">At every renewal, at any age <span>19 states</span></div><div class="bt">{ev}. Also Washington, D.C.</div></div>
<div class="duo"><div class="bx"><div class="bh">On another schedule <span>4</span></div><div class="bt"><b>Arkansas</b>, every other renewal. <b>Michigan</b> and <b>North Carolina</b>, when you renew in person. <b>New Jersey</b>, every 10 years.</div></div>
<div class="bx"><div class="bh">No eye test to renew <span>7</span></div><div class="bt">Alabama, Connecticut, Mississippi, Oklahoma, Pennsylvania, Tennessee, Vermont</div></div></div>'''
page('EYES','When Your State Tests Your Eyes to Renew Your License, by Age','DRIVING',['When Your State Tests Your Eyes','to Renew Your License, by Age'],
 'In 20 states, the rule for renewing tightens at a certain birthday.',body,
 'A test at the license office or a form from your eye doctor can count, depending on the state. Some states accept your own statement when you renew online. Sources: Insurance Institute for Highway Safety, December 2026; Georgia, North Carolina, and Oregon from state rules. Confirm with your state license office. Checked Dec. 22, 2026.',
 'Before your next renewal','Ask if your state takes a form from your eye doctor.',
 '''.card.lad{margin-bottom:12px}.th,.ar{display:grid;grid-template-columns:92px 156px 1fr;gap:0 12px;padding-left:22px;padding-right:22px;align-items:center}
.ar{border-top:1px solid var(--hairline);height:37px}.ag{font-family:var(--font-display);font-size:30px;font-weight:700;color:var(--red)}.bar i{display:block;height:14px;border-radius:3px;background:#3b4666}
.st{font-size:23px;font-weight:600;color:var(--navy);white-space:nowrap}
.bx{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:11px 20px 12px}.bh{font-size:22px;font-weight:700;color:var(--navy);margin-bottom:3px}.bh span{color:var(--blue-text)}
.bt{font-size:21px;font-weight:500;color:var(--ink-soft);line-height:1.28}.bt b{color:var(--navy)}.duo{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}''',58)
# 3 mortgage
def run(P,r,n,x):
    i=r/1200;p=P*i/(1-(1+i)**-n);b=P;m=0;I=0
    while b>1e-6:
        t=b*i;I+=t;b=b+t-min(b+t,p+x);m+=1
        if m>n+2: break
    return p,m,I
S=[('New loan','$350,000, 30 years left','7.15%',350000,7.15,360),('Bought in 2023','$300,000, 27 years left','6.75%',300000,6.75,324),('Refinanced in 2021','$200,000, 25 years left','3%',200000,3.0,300),('Nearly done','$120,000, 12 years left','4.5%',120000,4.5,144)]
hb='';out={}
for t,d,rt,P0,r,n in S:
    p,m,I=run(P0,r,n,0);c=''
    for x in(100,250,500):
        _,m2,I2=run(P0,r,n,x);k=n-m2;out[t,x]=(k,I-I2)
        y,mo=divmod(k,12);c+=f'<div class="c"><div class="y">{y}<small> yr</small> {mo}<small> mo</small></div><div class="yl">sooner</div><div class="sv">${round((I-I2)/100)*100:,}</div><div class="yl">less interest</div></div>'
    print(t,round(p,2),round(I),{k:v for k,v in out.items() if k[0]==t})
    hb+=f'<div class="lb"><div class="lt">{t}</div><div class="ld">{d}</div><div class="rt">{rt}</div><div class="ld">Payment ${p:,.0f}</div></div>{c}'
page('EXTRAPAY','What an Extra $100, $250, or $500 a Month Does to Your Mortgage','HOME',['What an Extra $100, $250, or $500','a Month Does to Your Mortgage'],
 'Four loans, the same extra payments. Find the one closest to yours.',
 f'<div class="card mg"><div class="h"></div><div class="h">+$100 a month</div><div class="h">+$250 a month</div><div class="h">+$500 a month</div>{hb}</div>',
 'Fixed-rate loans; the extra goes to principal every month starting now. Payment is principal and interest only. Interest saved is rounded to the nearest $100, before any lost mortgage-interest deduction. 7.15% is Freddie Mac\'s average 30-year rate for the week of Dec. 17, 2026; the other three loans are examples.',
 'Two checks before you send it','Mark it <b>apply to principal</b>, then see that the balance dropped. At a low rate, a savings account may pay you more.',
 '''.mg{display:grid;grid-template-columns:270px 1fr 1fr 1fr}.h{background:var(--navy);color:var(--cream);font-weight:700;font-size:22px;padding:13px 8px;text-align:center}
.lb{background:#f3f5f9;border-top:1px solid var(--hairline);padding:12px 10px 12px 20px}.lt{white-space:nowrap;font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--navy);line-height:1.1}.ld{font-size:21px;color:var(--ink-soft);font-weight:500;line-height:1.25;margin-top:3px}
.rt{font-family:var(--font-display);font-size:44px;font-weight:700;color:var(--navy);line-height:1.1;margin-top:5px}
.c{border-top:1px solid var(--hairline);border-left:1px solid var(--hairline);text-align:center;padding:10px 4px;display:flex;flex-direction:column;justify-content:center}
.y{font-family:var(--font-display);font-size:38px;font-weight:700;color:var(--navy);white-space:nowrap;line-height:1.1}.y small{font-size:21px;font-weight:600}.yl{font-size:21px;color:var(--slate);font-weight:500;line-height:1.2}
.sv{font-family:var(--font-display);font-size:38px;font-weight:700;color:var(--blue-text);margin-top:7px;line-height:1.1}''',58)
# 4 forms
T=[('W-2','Wages, tips, and tax withheld from your job','Feb 1'),('1099-NEC','Freelance pay, $2,000 or more from one payer','Feb 1'),('1099-K','App or site sales, over $20,000 and 200 sales','Feb 1'),('SSA-1099','Social Security benefits; also in your online account','January'),('1099-R','Pension, IRA, and 401(k) withdrawals','Feb 1'),('1099-INT','Bank interest, $10 or more','Feb 1'),('1099-DIV','Dividends, $10 or more, when it comes on its own','Feb 1'),('1099-B','Investments you sold, or a combined 1099','Feb 16'),('1098','Mortgage interest you paid, $600 or more','Feb 1'),('1098-T','College tuition paid and scholarships','Feb 1'),('1095-A','Marketplace health plan; wait for it before you file','Mid-Feb'),('K-1','Your share of a partnership or S corporation','Mar 15')]
rows=''.join(f'<div class="fr"><span class="n">{i+1}</span><span class="f">{a}</span><span class="t">{b}</span><span class="d {"no" if c not in("Feb 1","January") else ""}">{c}</span></div>' for i,(a,b,c) in enumerate(T))
page('TAXFORMS','12 Tax Forms Coming Your Way in 2027, and When Each Is Due to You','TAXES',['12 Tax Forms Coming Your Way in','2027, and When Each Is Due to You'],
 'For your 2026 return. January 31 is a Sunday, so most are due February 1.',
 f'<div class="card"><div class="th fr2"><span>#</span><span>Form</span><span>What it reports</span><span style="text-align:right">Due to you</span></div>{rows}</div>',
 'A due date is when the sender must mail or post it, so paper can land days later. K-1 date is for calendar-year partnerships and S corporations; estates and trusts have until April 15. Sources: IRS Publication 1099 (2026), W-2, 1065, and 1120-S instructions, HealthCare.gov, Social Security. Checked Dec. 22, 2026.',
 'No form, still taxable','Income counts even if the form never shows up. Missing a W-2 or 1099-R? Check your <b>IRS online account</b> first, then ask the sender.',
 '''.fr,.fr2{display:grid;grid-template-columns:36px 142px 1fr 112px;gap:0 14px;padding-left:20px;padding-right:20px;align-items:center}.fr{border-top:1px solid var(--hairline);height:58px}
.n{width:32px;height:32px;font-size:17px}.f{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy);white-space:nowrap}.t{font-size:21px;font-weight:500;color:var(--ink-soft);line-height:1.18}
.d{font-family:var(--font-display);font-size:27px;font-weight:700;color:var(--navy);text-align:right;white-space:nowrap}.d.no{color:var(--red)}''',56)
