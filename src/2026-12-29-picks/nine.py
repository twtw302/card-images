exec(open('base.py').read())
import json,re
D='2026-12-29';LB='#4E84C4';I='-20261229-CHT-'
LF=lambda t,sz,c=NV,x='':f'<b style="font-family:Lora,serif;font-size:{sz}px;line-height:1.08;color:{c};white-space:nowrap;letter-spacing:-.3px;{x}">{t}</b>'
FNC='.fn{font-size:14px;margin:8px 4px 6px}.pn .x{font-size:25px}'
sm=lambda t:f'<span style="font-size:20px;color:#5b6478">{t}</span>'
# 1 BILLS
B=[('Medicare Part B','$202.90 to $209.40 a month','+$6.50','a month','Jan. 1'),
('A hospital stay on Medicare','The deductible goes from $1,736 to $1,776','+$40','each time','Jan. 1'),
('A Marketplace health plan','Silver plan at age 40, $625 to $703, before credits','+$78','a month','Jan. 1'),
('Federal employee health plan','The share workers and retirees pay','+10.9%','on average','Jan. 1'),
('Duke Energy in North Carolina','For 1,000 kWh, in Carolinas or Progress areas','+$6.53 or $9.62','a month','Jan. 1'),
('Bridges and tunnels into New York','Port Authority, E-ZPass at rush hour, $16.79 to $17.67','+$0.88','a trip','Jan. 3'),
('YouTube TV','$82.99 to $89.99','+$7','a month','Jan. 6'),
('11 older Verizon plans','Unlimited plans it no longer sells','+$1 or $5','a line','Jan. 7'),
('SiriusXM All Access','$25.99 to $26.99','+$1','a month','Jan. 12'),
('Mailing a package at the post office','Base price. The fuel surcharge rises, too, to 11%','+5.9%','on average','Jan. 17')]
g='92px 1fr 212px'
tw('TW'+I+'BILLS','twtw-cht-10-bills-going-up-january-2027-'+D,"10 Bills Going Up in January 2027, and How Much More You'll Pay",'EVERYDAY MONEY',
H(68,'10 Bills Going Up in January 2027,',"and How Much More You'll Pay").replace('font-size:68px','font-size:60px')+
cd(hd(g,['Starts','The bill','<span style="text-align:right;display:block">You\'ll pay</span>'],17)+rows(g,[('',(f'<b style="font-size:20px;color:{BL};white-space:nowrap">{e}</b>',f'<b style="font-size:24px;color:{NV}">{a}</b><br>{sm(b)}',f'<div style="text-align:right">{LF(c,31 if len(c)<10 else 25,RD)}<br><span style="font-size:18px;font-weight:600;color:#5b6478">{d}</span></div>')) for a,b,c,d,e in B]))+
pn('Check these two first','<b>Look up the name of your phone plan, and what your streaming costs now.</b> They\'re the easiest ones here to change.')+
fn("Marketplace figure is the average benchmark silver plan for a 40-year-old. The Part A deductible applies to each benefit period. YouTube TV's new price starts with your first bill on or after January 6. FedEx also raised its rates an average of 5.9% on January 4. Stamps don't change. Sources: CMS; KFF; OPM; YouTube TV; Verizon; SiriusXM; USPS; Port Authority of NY and NJ; Duke Energy. Checked Dec. 29, 2026."),FNC+'.rw{padding:5px 22px;line-height:1.22}.pn{padding:11px 24px 13px;margin-top:12px}')
# 2 PTAX
p=json.load(open('/home/claude/b1229/ptax.json'));us=[r for r in p if r[1]=='U.S.'][0];p=sorted([r for r in p if r[1]!='U.S.'],key=lambda r:r[1]);assert len(p)==51
top=sorted(p,key=lambda r:-r[4])[:5];tn=[r[1] for r in top];print('top$',[(r[1],r[4]) for r in top],'top%',[(r[1],r[0]) for r in sorted(p,key=lambda r:-r[0])[:5]],'low',[(r[1],r[4]) for r in sorted(p,key=lambda r:r[4])[:3]])
gs='1fr 84px 84px 100px'
def pc(q): return '<div class="cd" style="flex:1 1 0">'+f'<div style="display:grid;grid-template-columns:{gs};background:{NV};color:#FAF9F7;font-size:17px;font-weight:700;padding:8px 16px"><span>State</span><span style="text-align:right">2019</span><span style="text-align:right">2025</span><span style="text-align:right">Up</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{gs};align-items:center;padding:0 16px;border-top:1px solid #eeece7;line-height:1.04;font-size:20px;color:#3f4a64;{"background:#fcf2f3" if r[1] in tn else ""}"><b style="color:{NV};font-size:20.5px;white-space:nowrap;letter-spacing:-.3px">{r[1]}</b><span style="text-align:right">${r[2]:,}</span><span style="text-align:right">${r[3]:,}</span><b style="text-align:right;font-family:Lora,serif;font-size:22px;color:{RD if r[1] in tn else NV}">+${r[4]:,}</b></div>' for r in q)+'</div>'
tw('TW'+I+'PTAX','twtw-cht-property-tax-rise-since-2019-by-state-'+D,'How Much Your Property Tax Bill Rose Since 2019, State by State','HOME',
H(66,'How Much Your Property Tax Bill','Rose Since 2019, State by State').replace('font-size:66px','font-size:61px')+
f'<p class="fr" style="margin-bottom:10px">What the typical homeowner pays a year. For the U.S., it went from <b>$2,578 to $3,344.</b> <b class="rd">Red</b> marks the 5 biggest jumps.</p>'+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+pc(p[:26])+pc(p[26:])+'</div>'+
pn('By percent, it\'s a different list','<b>Florida is up 56%, Alabama 55%, and Georgia and Colorado 51%.</b> Connecticut rose the least, 12%.')+
fn("The median yearly real estate tax for homeowners, as reported to the Census. Half pay more and half pay less. Not adjusted for inflation. Small states have a bigger margin of error. Source: Census Bureau, American Community Survey, 1-year, table B25103, 2019 and 2025. Checked Dec. 29, 2026."),'.pn{padding:9px 24px 11px;margin-top:11px}.pn .x{font-size:23px}.fn{font-size:14px;margin:8px 4px 5px}.fr{font-size:22.5px}')
# 3 PAY
PY=[('Bank of America','',25),('Truist','',22),('UPS','part-time package handler',21),('Hobby Lobby','full-time',21),('Fifth Third Bank','',21),('Amazon','full-time warehouse',20),('Costco','',20),('Walt Disney World','',20),('Wells Fargo','teller',20),('Chase','',20),("Buc-ee's",'',20),('U.S. Postal Service','mail asst.',19.02),("Sam's Club",'',16),('Starbucks','',15.25),('Target','',15),('Best Buy','',15),("Lowe's",'',15),('Home Depot','',15),('CVS','',15),('Walmart','',14)]
assert len(PY)==20
bar=lambda n,s,w:f'<div style="flex:1;display:grid;grid-template-columns:330px 1fr 92px;align-items:center;gap:12px;padding:0 20px;border-top:1px solid #eeece7;line-height:1.05"><div style="white-space:nowrap"><b style="font-size:22.5px;color:{NV}">{n}</b>'+(f' <span style="font-size:15.5px;color:#5b6478">{s}</span>' if s else '')+f'</div><div style="position:relative;height:22px;background:#eef0f4;border-radius:5px"><div style="width:{w/34.73*100:.1f}%;height:100%;background:{LB};border-radius:5px"></div></div>'+f'<div style="text-align:right">{LF(f"${w:.2f}".replace(".00",""),26)}</div></div>'
tw('TW'+I+'PAY','twtw-cht-starting-pay-20-companies-vs-rent-'+D,'Starting Pay at 20 Big Employers vs. the $34.73 an Hour It Takes to Rent','WORK & PAY',
H(62,'Starting Pay at 20 Big Employers','vs. the $34.73 an Hour','It Takes to Rent').replace('font-size:62px','font-size:58px')+
fr('The lowest starting pay we found for each one in the U.S.')+
f'<div class="cd"><div style="display:grid;grid-template-columns:330px 1fr 92px;gap:12px;align-items:center;padding:8px 20px;background:#fcf2f3"><b style="font-size:21px;color:{RD}">To rent a two-bedroom</b><div style="height:24px;background:{RD};border-radius:5px"></div><div style="text-align:right">{LF("$34.73",27,RD)}</div></div>'+''.join(bar(*x) for x in PY)+'</div>'+
pn('What it would take','<b>At $15 an hour, you\'d need to work about 93 hours a week</b> to pay for a modest two-bedroom. At $20, it\'s about 70.')+
fn("The $34.73 is what a full-time worker needs to earn to spend no more than 30% of their pay on a modest two-bedroom at the national average fair market rent. For a one-bedroom, it's $29.19. Many of these jobs start higher in some cities and states, and not all are full-time. The Postal Service job is mail handler assistant. Sources: National Low Income Housing Coalition, Out of Reach 2026; each employer's own statements, job postings, or union contract. Checked Dec. 29, 2026."),FNC+'.pn{padding:10px 24px 12px;margin-top:11px}.fr{margin-bottom:9px}')
print('hours',34.73*40/15,34.73*40/20)
# 4 HOUSE
import io,contextlib; _r=rows
with contextlib.redirect_stdout(io.StringIO()): exec(open('house.py').read())
rows=_r; h5=[]
for r in h5:
    m=re.match(r'^(\d{4})',r[0])
    if m and r[2].replace('.','').isdigit(): med.setdefault(int(m[1]),int(float(r[2])))
import openpyxl
ws=openpyxl.load_workbook('/home/claude/b1229/h5.xlsx',data_only=True).worksheets[0]; med={}
for r in list(ws.iter_rows(values_only=True))[8:75]:
    m=re.match(r'^(\d{4})',str(r[0]))
    if m: med.setdefault(int(m[1]),int(r[2]))
YR=list(range(1972,2026)); R=[]
for y in YR:
    rt=round(rate[y],2);n=need(P[y],rt)[1];R.append((y,rt,P[y],n,med[y]))
print('over median',[r[0] for r in R if r[3]>r[4]]); print('1972 med',med[1972],'2025',med[2025]); print({r[0]:(round(r[3]),r[4]) for r in R if r[0] in(1972,1976,1981,1998,2012,2020,2021,2022,2023,2024,2025)})
gs='78px 88px 1fr 1fr'
def hc(q): return '<div class="cd" style="flex:1 1 0">'+f'<div style="display:grid;grid-template-columns:{gs};background:{NV};color:#FAF9F7;font-size:16px;font-weight:700;line-height:1.15;padding:8px 16px;align-items:end"><span>Year</span><span style="text-align:right">Rate</span><span style="text-align:right">New house</span><span style="text-align:right">Had to earn</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{gs};align-items:center;padding:0 16px;border-top:1px solid #eeece7;line-height:1.04;font-size:19.5px;color:#3f4a64;{"background:#fcf2f3" if n>m else ""}"><b style="color:{NV};font-size:20px">{y}</b><span style="text-align:right">{rt:.2f}%</span><span style="text-align:right">${pr:,.0f}</span><b style="text-align:right;font-family:Lora,serif;font-size:21px;color:{RD if n>m else NV}">${n:,.0f}</b></div>' for y,rt,pr,n,m in q)+'</div>'
tw('TW'+I+'HOUSE','twtw-cht-what-you-had-to-earn-to-buy-a-house-'+D,'What You Had to Earn to Buy a House the Year You Bought Yours, vs. Today','HOME',
H(58,'What You Had to Earn to Buy a House','the Year You Bought Yours, vs. Today').replace('font-size:58px','font-size:54px')+
f'<div class="hero" style="padding:10px 24px;gap:22px;margin-bottom:11px;background:#fcf2f3"><div style="text-align:center">{LF("$95,900",60,RD)}</div><div class="w" style="font-size:23px"><b>a year is what it takes now,</b> for a $411,800 new house at 7.21%. <b class="rd">Red</b> years took more than the typical household made.</div></div>'+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+hc(R[:27])+hc(R[27:])+'</div>'+
fn("Income needed for the loan payment, principal and interest only, to be 28% of pay, with 20% down on a 30-year loan. Taxes and insurance would add to it. Not adjusted for inflation. The house is the median price of a new one sold that year, and the rate is that year's average. Today uses November's price and the December 24 rate. The typical household made $87,460 in 2025. Sources: Census Bureau; Freddie Mac. Checked Dec. 29, 2026."),'.fn{font-size:14px;margin:9px 4px 5px}')
# 5 SS5
g='52px 1fr 190px'
s5=[('You can\'t work because of your health','The condition has to last a year or more.','$2,000','your own'),
('Your spouse died, and you\'re 60','50, if you\'re disabled. An ex can count, too.','$1,430','71.5% of theirs'),
('Your spouse died, and you\'re raising their child','At any age, if the child is under 16 or disabled.','$1,500','75% of theirs'),
('Your spouse collects, and you have their child','At any age, if the child is under 16 or disabled.','$1,000','50% of theirs'),
('You\'ve been disabled since before 22','You can collect on a parent\'s record. $1,500 if they\'ve died.','$1,000','50% of theirs')]
tw('TW'+I+'SS5','twtw-cht-5-ways-social-security-before-62-'+D,'5 Ways to Collect Social Security Before 62, and What Each One Pays in 2027','SOCIAL SECURITY',
H(64,'5 Ways to Collect Social','Security Before 62, and What','Each One Pays in 2027').replace('font-size:64px','font-size:60px')+
fr('Say the full benefit on the record is <b>$2,000 a month.</b>')+
cd(rows(g,[('',(f'<div class="n">{i}</div>',f'<b style="font-family:Lora,serif;font-size:27px;line-height:1.15;color:{NV}">{a}</b><br><span style="font-size:22px;line-height:1.27">{b}</span>',f'<div style="text-align:right">{LF(c,44,BL)}<br><span style="font-size:19px;font-weight:600;color:#5b6478">{d}</span></div>')) for i,(a,b,c,d) in enumerate(s5,1)]))+
f'<div class="cd fx" style="margin-top:14px">'+sec('If you work in 2027')+rows('200px 1fr',[('',(LF('$1,770',34),'<b>a month</b> is the most you can usually earn on disability.')),('',(LF('$25,560',34),'<b>a year</b> is where 2, 3, and 4 lose $1 for every $2 over it.'))])+'</div>'+
pn('Family checks have a cap','<b>When several people collect on one record, each check can shrink.</b> The worker\'s own check doesn\'t.')+
fn("Before the family limit. Number 2 is the amount at 60, and it grows if you wait. Remarrying can end 2 (before age 60) and 3. For number 5, work can end the benefit at the $1,770 level, too. The average disabled worker gets about $1,701 a month in January 2027. Disability also takes enough recent work. The disabled widow's benefit has its own deadlines. SSI is a separate program that doesn't need a work record. Source: Social Security Administration. Checked Dec. 29, 2026."),FNC+'.rw{padding:9px 22px}.pn{padding:11px 24px 13px;margin-top:12px}')
# 6 HOA
g='42px 1fr 330px'
hx=lambda q,o:rows(g,[('',(f'<div class="n" style="background:{o}">{i}</div>',f'<b style="font-family:Lora,serif;font-size:27px;line-height:1.14;color:{NV}">{a}</b><br><span style="font-size:21px;line-height:1.25">{b}</span>',f'<span style="font-size:20px;font-weight:600;line-height:1.25;color:{NV}">{c}</span>')) for i,a,b,c in q])
tw('TW'+I+'HOA','twtw-cht-7-things-hoa-cant-stop-'+D,"7 Things Your HOA Can't Stop You From Doing, and the Law Behind Each",'HOME',
H(66,"7 Things Your HOA Can't Stop",'You From Doing, and','the Law Behind Each')+
cd(sec('In every state','The law',NV,'#FAF9F7')+hx([(1,'Fly the American flag','It can set fair rules on size, place, and time.','Freedom to Display the American Flag Act of 2005'),
(2,'Put up a small dish or TV antenna','A dish up to about 39 inches, in a space that\'s only yours.','FCC rule on antennas, 47 CFR 1.4000'),
(3,'Keep a trained assistance animal','If it\'s trained to help with your disability, even with a no-pets rule.','Fair Housing Act'),
(4,'Add a ramp or grab bars','If you need them for a disability. You usually pay for it.','Fair Housing Act')],BL)+
sec('In some states','Where it applies',NV,'#FAF9F7')+hx([(5,'Put solar panels on your roof','It can often have a say in where they go.','More than half the states'),
(6,'Plant a yard that needs less water','You may still need your plan approved.','Includes CA, CO, FL, MD, NV, TX, and UT'),
(7,'Charge an electric car at your own spot','You pay for it, and it has to meet code.','Includes CA, CO, MD, OR, and WA')],NV))+
pn('Before you do most of these','<b>Send your HOA the request in writing, and name the law.</b> Most of these laws still let it ask for an application.')+
fn("Fair rules on placement and safety are often allowed. The antenna rule doesn't cover shared areas like a condo roof. The housing act covers most HOAs. For 5, 6, and 7, look up your own state's law, since the details differ. Sources: Public Law 109-243; 47 CFR 1.4000; 42 U.S.C. 3604(f)(3); Kansas Legislative Research Department, 2024; state statutes. Checked Dec. 29, 2026."),FNC+'.rw{padding:8px 22px}.pn{padding:11px 24px 13px;margin-top:12px}')
# 9 AMZ
A=[('Gift cards','Add it to your account today'),('Prepaid game cards','Check the system before you buy'),('Groceries and perishables','Ask for a refund if they\'re bad'),('Prescriptions','Call Amazon Pharmacy if it\'s wrong'),('Pet medicine','Order a small amount first'),
('Things made just for you','Check the spelling before you order'),('Downloaded software','Try it out before you pay'),('Opened software and video games','Keep it sealed until you\'re sure'),('Trading cards','Compare prices before you buy'),('Collectibles marked Final Sale','Look for those words on the page'),
('Deals marked Final Sale','Weigh the discount against no return'),('Amazon Haul items $3 and under','Items over $3 get 15 days'),('Anything with fuel or gas in it','Ask the maker about a return'),('New cars from Amazon Autos','Used ones get 3 days or 300 miles'),('Live insects','Report it if they arrive dead')]
assert len(A)==15
g='40px 1fr 1fr'
rj('RJ'+I+'AMZ','rj-cht-15-things-amazon-wont-take-back-'+D,"15 Things Amazon Won't Take Back, and What You Can Do Instead",'STORES & PRICES',
H(58,"15 Things Amazon Won't Take Back,",'and What You Can Do Instead').replace('font-size:58px','font-size:53px')+
fr('Most holiday buys can go back until January 31. These usually can\'t.')+
cd(hd(g,['','Amazon won\'t take back','What you can do'],17)+rows(g,[('',(f'<div class="n" style="width:30px;height:30px;font-size:17px;line-height:30px">{i}</div>',f'<b style="font-size:22px;color:{NV}">{a}</b>',f'<span style="font-size:21px">{b}</span>')) for i,(a,b) in enumerate(A,1)]))+
pn('If it shows up broken or wrong','<b>Contact Amazon anyway.</b> Its policy says to, even for items you can\'t send back.')+
fn("Opened software, video games, trading cards, and board games can be charged a fee of 100% of the price, so you'd get nothing back. Items sold and shipped by another seller go back to that seller, and rules can differ. Source: Amazon return policy and nonreturnable items pages. Checked Dec. 29, 2026."),FNC+'.rw{padding:4px 22px;line-height:1.2}.pn{padding:11px 24px 13px;margin-top:12px}')
# 10 PHONE
F=[('Mint Mobile','T-Mobile',90,'Paid 3 or 12 months ahead'),('Google Fi','T-Mobile',90,'Unlimited Essentials'),('Total Wireless','Verizon',95,'Taxes included'),
('US Mobile','Your pick',100,'$90 if paid yearly, taxes in'),('Cricket','AT&amp;T',100,'Taxes included'),('Metro','T-Mobile',100,'Taxes included'),('Visible','Verizon',100,'Taxes included'),('Boost Mobile','AT&amp;T, others',100,''),('Tello','T-Mobile',100,''),('Straight Talk','Verizon',100,''),('Simple Mobile','Verizon',100,''),('Ultra Mobile','T-Mobile',100,''),
('Walmart Family Mobile','Verizon',109.52,''),('T-Mobile','T-Mobile',115,'$100 if you bring numbers'),('AT&amp;T','AT&amp;T',120,'After 3 years of credits'),('Verizon','Verizon',120,'$100 if you switch to it'),('Xfinity Mobile','Verizon',120,'Needs Xfinity internet'),('Spectrum Mobile','Verizon',120,'Needs Spectrum internet'),('Pure Talk','AT&amp;T',139.96,'')]
assert len(F)==19 and [f[2] for f in F]==sorted(f[2] for f in F)
g='1fr 170px 290px 130px'
rj('RJ'+I+'PHONE','rj-cht-4-phone-lines-19-carriers-ranked-'+D,'What 4 Phone Lines Cost at 19 Carriers, Ranked','EVERYDAY MONEY',
H(62,'What 4 Phone Lines Cost','at 19 Carriers, Ranked').replace('font-size:62px','font-size:60px')+
fr('A month, for each one\'s cheapest unlimited plan with autopay.')+
f'<div class="cd">'+hd(g,['Carrier','Network','What to know','<span style="text-align:right;display:block">4 lines</span>'],17)+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{g};align-items:center;padding:0 22px;border-top:1px solid #eeece7;line-height:1.08;{"background:#e3ecf5" if c<100 else "background:#fcf2f3" if c>=120 else ""}"><b style="font-size:22.5px;color:{NV};white-space:nowrap">{a}</b><span style="font-size:19px;color:#3f4a64">{b}</span><span style="font-size:18.5px;color:#5b6478">{d}</span><span style="text-align:right">{LF(f"${c:.2f}".replace(".00",""),26,BL if c<100 else RD if c>=120 else NV)}</span></div>' for a,b,c,d in F)+'</div>'+
pn('Before you switch','<b>Check the coverage map for home and work.</b> Then ask how much fast data you get, because "unlimited" slows down at different points.')+
fn("Regular prices for four new lines, not short-term offers, before taxes and fees unless it says so. Plans differ in hotspot, fast data, and video quality. Prices change often. Source: each carrier's own site, December 29, 2026."),FNC+'.pn{padding:11px 24px 13px;margin-top:12px}.pn .x{font-size:24px}')
json.dump(OUT,open('out.json','w'),indent=1)
