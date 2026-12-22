# Groups 1 and 2, revised to R.J.'s Dec 22 editorial reviews. Overrides b1/b2/b3 output for these ten slugs.
from lib import *
import re
src=open('b1.py').read(); ns={}
B3=open('b3.py').read(); T=re.search(r"^T='(.*?)'",B3,re.S|re.M)[1]
T=[x.split('|') for x in T.split(';') if x.strip()]
B2=open('b2.py').read(); G=re.search(r"^G='(.*?)'",B2,re.M)[1].split('|')
# 1
C='128px 1fr'
def ag(a,items): return row(C,[f'<div class="lo" style="font-size:58px">{a}</div>','<div>'+''.join(f'<div style="padding:2.5px 0"><b class="b">{x}</b> {y}</div>' for x,y in items)+'</div>'],None)
tw('senior-discounts-by-age','Senior Discounts That Start at 55, 60, 62 and 65','SAVINGS','.gr{font-size:26px;padding:8px 20px;line-height:1.24}.gt{margin-bottom:12px}',
H('Senior Discounts That Start','at 55, 60, 62 and 65',s=68)+fr('Know which day to shop, and ask before you pay.')+gt(
ag('55',[('Ross:','10% off on Tuesdays'),('Michaels:','10% off every day'),('Walgreens:','20% off eligible regular-price items, usually the first Tuesday, with myWalgreens'),("Denny's and many IHOPs:",'55+ menus'),('Savers:','ask your store for its senior day and rate')]),
ag('60',[("Kohl's:",'15% off eligible items on Wednesdays, in store'),("Sam's Club:",'ask about new-member offers for ages 60+')]),
ag('62',[('National parks:','$20 a year or $80 for life, for U.S. citizens and residents. You can apply the $20 pass toward the lifetime one')]),
ag('65',[('Amtrak:','10% off most fares on most trains'),('PetSmart:','10% off Tuesday grooming, with Treats Rewards')]))
+tk('AARP members, and anyone 18 or older can join',"15% off at participating Denny's, 10% off food and nonalcoholic drinks at Outback, and 20% off regular menu prices online at Papa Johns.")
+pay('Before your next property tax bill','<b>Call your local assessor.</b> Ask what age, income and residency rules apply, when to file, and whether you can claim a missed year.')
+sr('AARP, store, National Park Service, USGS, and Amtrak pages, checked Dec. 2026. Exclusions apply and locations vary, so ask first.'))
# 2
hi=[('Chemical Engineering',85,135),('Computer Engineering',90,131),('Aerospace Engineering',85,130),('Electrical Engineering',82,123),('Computer Science',87,120),('Mechanical Engineering',80,120),('Construction Services',75,120),('Civil Engineering',75,115),('Economics',72,115),('Finance',70,112)]
lo=[('Early Childhood Education',45,52),('Elementary Education',45,55),('General Education',45,56),('Special Education',46,56),('Social Services',43,60),('Miscellaneous Education',48,60),('Secondary Education',45.3,62),('Anthropology',45,65),('Family and Consumer Sciences',48,65),('Theology and Religion',41.6,66)]
f=lambda v:f'${v*1000:,.0f}'
C='1.7fr 1fr 1fr'
def mj(x,k): return row(C,[nm(x[0]),n(f(x[1])),n(f(x[2]),k)],33.3)
tw('10-best-worst-majors-midcareer','The 10 Highest- and 10 Lowest-Paid Majors at Midcareer','COLLEGE','.num{font-size:25px}.gr{font-size:23.5px}',
H('The 10 Highest- and 10 Lowest-Paid','Majors at Midcareer',s=57)+fr("Median pay, full-time workers whose highest degree is a bachelor's.")+gt(row(C,['Major',n('Ages 22 to 27'),n('Ages 35 to 45')],38,'hd'),sec('10 highest at midcareer',28),*[mj(x,'blu') for x in hi],sec('10 lowest at midcareer',28),*[mj(x,'red') for x in lo],row(C,['<div class="nm" style="font-weight:700">All 73 majors</div>',n('$58,000'),n('$87,000')],40,'sec'))
+pay('Before anyone borrows','Keep total loans under <b>one year of starting pay</b>, and lower is safer.')+sr('New York Fed, The Labor Market for Recent College Graduates, Feb. 2026 release, 2024 American Community Survey. Same-year snapshot, not a forecast. Seven of the bottom 10 are education or social services majors.'))
# 3
SS=[('1940',22.60,14.1),('1950',43.86,25),('1960',74.04,29.8),('1970',118.10,39.8),('1980',341.40,86.3),('1990',602.60,133.8),('2000',844.50,174),('2010',1175.50,219.179),('2020',1544.15,260.474),('2026',2093.06,336.040)]
bud=64445*336.040/321.943; assert round(bud)==67267
A=[(y,m*12*336.040/q) for y,m,q in SS]; P_=[(y,a/bud*100) for y,a in A]; assert round(A[0][1])==6463 and round(A[-1][1])==25117
def hero(p,c,a,b): return f'<div class="he"><div class="lo" style="font-size:128px;line-height:.95;color:{c}">{round(p)}%</div><div class="hb"><i style="width:{p:.1f}%;background:{c}"></i></div><div class="ht"><b class="b">{a}</b><br>{b}</div></div>'
bars=''.join(f'<div class="cb"><div class="v">{round(p)}%</div><i style="height:{p/40*190:.0f}px;background:{"#3e74b4" if y=="2026" else "#5b6478" if y=="1940" else "#b9c4d8"}"></i><div class="y">{y}</div></div>' for y,p in P_)
tw('needed-to-retire-every-decade','How Much of a $67,267 Budget Would Social Security Cover?','RETIREMENT','''.he{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:22px 26px;box-shadow:0 10px 26px rgba(41,51,82,.07)}
.hb{height:26px;background:#eef0f5;border-radius:6px;margin:14px 0 12px;overflow:hidden}.hb i{display:block;height:100%}.ht{font-size:23.5px;line-height:1.26;color:#3f4a64}
.ch{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:14px 22px 12px;margin:14px 0 12px}.ch .l{font-size:15px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#5b6478}
.cs{display:flex;align-items:flex-end;gap:12px;height:258px}.cb{flex:1;text-align:center}.cb i{display:block;border-radius:5px 5px 0 0}.cb .v{font-size:24px;font-weight:700;color:#293352;margin-bottom:3px}.cb .y{font-size:20px;color:#3f4a64;margin-top:4px;font-weight:600}''',
H('How Much of a $67,267 Budget','Would Social Security Cover?',s=61)+fr('One average retired-worker check, in November 2026 dollars.')+'<div class="c2">'+hero(P_[0][1],'#5b6478','December 1940 check','$6,463 a year')+hero(P_[-1][1],'#3e74b4','November 2026 check','$25,117 a year')+'</div>'
+f'<div class="ch"><div class="l">Share of the same budget, decade by decade</div><div class="cs">{bars}</div></div>'
+pay('The gap today','<b>$42,150 a year</b> has to come from somewhere else. At a 4% first-year withdrawal, that is about <b>$1,054,000</b> in savings.')
+tk('What this leaves out','Pensions, a second check, other income, and taxes. It shows how the check changed, not what people needed to retire in each era.')
+sr('Illustrative budget: BLS 2025 spending, households 65 and older, moved to Nov. 2026 prices. Benefits: SSA Table 5.C2 (Decembers) and Nov. 2026 snapshot, times 12, adjusted by CPI-U. The 4% guideline does not promise savings will last.'))
# 4
def j(i,a,b): return row('54px 252px 1fr',[f'<div class="lo" style="font-size:40px;color:#A51C30">{i}</div>',f'<div class="lo" style="font-size:26px;line-height:1.12">{a}</div>',b])
tw('employer-owes-leave-job','7 Things to Check Before Your Last Day at Work','WORK','.gr{font-size:23.2px;line-height:1.25}',
H('7 Things to Check Before','Your Last Day at Work',s=70)+pay('Do this first','While your login works, save your <b>pay stubs</b>, <b>benefits information</b>, and <b>retirement statements</b>.')+gt(
j(1,'Final paycheck','Federal law: by the regular payday. Some states are faster. California generally requires it at once if you are fired.'),
j(2,'Unused vacation','California counts it as wages. Elsewhere, check state law and the written policy.'),
j(3,'401(k) match','What you put in is yours. The match vests on the plan\'s schedule, so a later last day can matter.'),
j(4,'Moving the 401(k)','Leaving in or after the year you turn 55? Withdrawals from this plan can avoid the 10% extra tax. An IRA does not get that rule. Above $7,000 vested, a plan generally needs your consent to cash you out.'),
j(5,'Pension','Vested rights generally survive. Get a benefit statement in writing.'),
j(6,'Health plan','COBRA usually runs up to 18 months at up to 102% of plan cost, at employers with 20 or more workers. You get at least 60 days to choose. Compare Marketplace plans now.'),
j(7,'Unemployment','The state decides, not your boss. Reasons to quit that qualify vary by state.'))
+tk('The question to ask today','"If I left today, how much of my 401(k) match would I keep?"')+sr('U.S. Department of Labor, IRS, HealthCare.gov, and California Labor Commissioner. Checked Dec. 22, 2026.'))
# 5
G=sorted([(g.rsplit(' ',1)[0],float(g.rsplit(' ',1)[1])) for g in G]); assert len(G)==50 and sum(93<=v<=107 for _,v in G)==46
C='1fr 130px'
def gr(g): return row(C,[nm(g[0]),n(f'${g[1]:.2f}','blu' if g[1]<100 else 'red')],29.4)
h=row(C,['State',n('Est. cost')],32,'hd')
rj('100-groceries-every-state-2026','How Grocery Prices Compare Across All 50 States','.gr{font-size:22.5px}.num{font-size:23px}.gt{margin-bottom:8px}',
pill('Everyday money')+H('How Grocery Prices Compare','Across All 50 States',s=56)+fr('The survey\'s average basket is set at $100. <b class="blu">Blue</b> is below average, <b class="red">red</b> is above.')+'<div class="c2">'+gt(h,*[gr(g) for g in G[:25]])+gt(h,*[gr(g) for g in G[25:]])+'</div>'+pay('The spread','<b>$93.80 in Arkansas</b> to <b>$134.30 in Hawaii</b>. 46 states: $93 to $107.')+sr('Missouri Economic Research and Information Center, grocery index, third quarter 2026. Estimates from participating urban areas. Small gaps between states do not mean much.'))
# 6
def q7(i,a): return row('54px 1fr',[f'<div class="lo red" style="font-size:40px">{i}</div>',f'<div class="lo" style="font-size:28px;line-height:1.18">"{a}"</div>'],83)
rj('7-things-ask-company-chatbot','7 Things to Ask Customer Service Before Paying Full Price','',
pill('Everyday money')+H('7 Things to Ask Customer Service','Before Paying Full Price',s=54)+fr('Exact words to use when shopping online or trying to lower a monthly bill.')+gt(sec('You already bought it'),
q7(1,'The price dropped after I bought this. Am I eligible for a refund of the difference?'),
q7(2,'My order missed the guaranteed delivery date. Can you refund the shipping charge?'),sec('Before you pay'),
q7(3,"Are there any discounts I qualify for that haven't been applied to my cart?"),
q7(4,'Is there a way to get free shipping on this order?'),
q7(5,'I found the identical item for less at another store. Can you match it?'),sec('On a monthly bill'),
q7(6,'My bill has gotten too expensive. Are there any current retention offers?'),
q7(7,"My subscription just renewed and I haven't used it. Can you reverse the charge?"))
+pay('Two stores that put it in writing','<b>Best Buy</b> matches its own lower price during your return period, if you ask. <b>Target</b> takes requests within 14 days.')
+tk('Not ready to cancel?','Say so first. And save a copy of the chat before you close it.')+sr('Best Buy and Target price match policies, checked Dec. 22, 2026. Exclusions apply. Other companies set their own rules, and none has to say yes.'))
# 7
C='1.3fr 1fr';C4='2.1fr .8fr .8fr 1fr'
tw('house-bill-physical-jobs-60','Full Social Security at 60 for Physically Demanding Jobs?','SOCIAL SECURITY','''.gr{font-size:23.5px}.num{font-size:25px}.pl{display:inline-block;align-self:flex-start;background:#A51C30;color:#fff;font-size:19px;font-weight:700;letter-spacing:2px;padding:7px 18px;border-radius:6px;margin-bottom:10px}
.hx{display:grid;grid-template-columns:200px 1fr;align-items:center;gap:22px;margin-bottom:10px}.hx .lo{font-size:172px;line-height:.86;color:#A51C30}.hx p{font-size:25px;line-height:1.3;color:#3f4a64;margin:0}.nt{font-size:23px;line-height:1.28;color:#293352;margin:0 0 10px}''',
'<div class="pl">PROPOSED LEGISLATION, NOT LAW</div>'+H('Full Social Security at 60 for','Physically Demanding Jobs?',s=62)
+'<div class="hx"><div class="lo">60</div><p>The age for a full check under <b class="b">H.R. 10608</b>, for workers who qualify. Today it is <b class="b">67</b> if you were born in 1960 or later. Claiming at 62 cuts the check about 30%.</p></div>'
+gt(row(C,['A year of qualifying work, by your age on Dec. 31',n('Points')],38,'hd'),*[row(C,[nm(a),n(b)],41) for a,b in [('18 to 34','0.5'),('35 to 44','1'),('45 to 54','1.5'),('55 and older','2')]])
+'<p class="nt">A year counts with 8 or more months in a listed job. You would need <b>15 points or 20 counted years</b>.</p>'
+gt(row(C4,['How four example careers would score',n('Points'),n('Years'),n('At 60?')],38,'hd'),*[row(C4,[nm(a),n(b),n(c),n(d,k)],43) for a,b,c,d,k in [('Nursing, ages 45 to 54','15','10','Yes','blu'),('Construction, ages 18 to 37','11.5','20','Yes','blu'),('Warehouse, ages 52 to 59','14.5','8','No','red'),('Roofing, ages 20 to 34','7.5','15','No','red')]])
+tk('These examples assume the jobs qualify','No official list exists. Social Security would have a year to publish one.')
+pay('Where it stands','In committee since Sept. 24. This Congress ends <b>January 3, 2027</b>. A bill that has not passed by then has to start over.')
+sr('H.R. 10608 text and status, checked Dec. 22, 2026. Workers would also need enough work credits for Social Security.'))
# 8
C='1.15fr 1.15fr .95fr'
def k(a,b,c): return row(C,[f'<div class="nm" style="font-size:25px">{a}</div>',f'<div class="lo blu" style="font-size:31px;line-height:1.05">{b}</div>',c],58.5)
def k2(a,b,c): return row(C,[f'<div class="nm" style="font-size:25px">{a}</div>',f'<div class="lo" style="font-size:31px;line-height:1.05">{b}</div>',c],58.5)
rj('kirkland-10-name-brands',"10 Name Brands Behind Costco's Kirkland Products",'',
pill('Costco')+H('10 Name Brands Behind',"Costco's Kirkland Products",s=60)+fr('Six are easy to verify today. Four rest on older records.')+gt(row(C,['Kirkland product','Name brand','Evidence'],38,'hd'),sec('6 brands identified on products or listings'),
k('Aluminum foil','Reynolds','Costco listing'),k('Cranberry juice','Ocean Spray','Costco listing'),k('Green tea bags','Ito En','Product label'),k('Red plastic cups','Chinet','Costco listing'),k('Mattress','Stearns &amp; Foster','Costco listing'),k('Dried plums','Sunsweet','Costco listing'),sec('4 suppliers identified in historical records'),
k2('AA and AAA batteries','Duracell','Then-CEO, 2016'),k2('Albacore tuna','Bumble Bee','FDA recall, 2020'),k2('Dry dog food','Diamond','Recall, 2012'),k2('K-Cup pods','Green Mountain','Company news, 2012'))
+pay('Before you switch','The same manufacturer does not guarantee the same product. Compare <b>ingredients, package size, and price per unit</b>.')
+tk('Read the year','An old record shows who made it then. Suppliers change.')+sr('Costco listings, FDA recall records, company releases, and news reports. Checked Dec. 22, 2026.'))
# 9
C='1fr 1.42fr 168px'
def sb(a,b,c): return row(C,[f'<div class="lo" style="font-size:26px;line-height:1.1">{a}</div>',b,f'<div style="font-weight:700;font-size:21px;text-align:center;line-height:1.1;color:{"#3e74b4" if c in("FREE","INCLUDED") else "#293352"}">{c}</div>'],74)
rj('10-subscriptions-what-replaces','10 Subscriptions You Can Replace With Free or One-Time Options','',
pill('The bill audit')+H('10 Subscriptions You Can Replace','With Free or One-Time Options',s=55)+fr('Check your bank statement before these renew in 2027.')+gt(row(C,['Instead of','Try','<div style="text-align:center">Cost</div>'],38,'hd'),
sb('Microsoft 365','LibreOffice. Works on Windows, Mac, and Linux','FREE'),
sb('An audiobook plan','Libby, with a card from a participating library','FREE'),
sb('Paid antivirus','Microsoft Defender, built into Windows 11','INCLUDED'),
sb('A password manager',"Bitwarden's free plan, unlimited passwords and devices",'FREE'),
sb('Credit monitoring','Freezes at all three bureaus, plus your own report checks. No alerts','FREE'),
sb('Cable for local channels','A TV antenna. Reception depends on where you live','ONE-TIME'),
sb('Tax software','IRS Free File, income of $95,000 or less. Opens in January','FREE'),
sb('Extra cloud storage','An external drive for older files. Keep a separate backup','HARDWARE'),
sb('Creative software','Affinity, for photo, design, and layout work','FREE'),
sb('HP Instant Ink','Standard cartridges, before your final billing cycle ends','AS NEEDED'))
+pay('The subscription test','If it expired today, would you sign up again at its current price?')
+sr('Company, IRS, and FTC pages, checked Dec. 22, 2026. The $95,000 is adjusted gross income. Features and prices can change.'))
# 10
C='38px 186px 86px minmax(0,1fr)'
def rp(x):
    a,b,v,s=x[:4]
    if a=='NE': b,v,s='Warren Buffett*','147B','Berkshire'
    if a=='SD': b,v,s='Not identified','n/a','n/a'
    v=v.replace('*',' ea.')
    hot=a in('LA','KY','WI','IA','AL')
    return row(C,[f'<div style="font-weight:700;color:#A51C30;font-size:21px">{a}</div>',f'<div class="nm" style="white-space:nowrap;font-size:19.5px">{b}</div>',f'<div class="num" style="font-size:{16.5 if "ea." in v else 19}px">{"$"+v if v!="n/a" else ""}</div>',f'<div style="white-space:nowrap;font-size:18px;{"font-weight:700;color:#A51C30" if hot else ""}">{s if s!="n/a" else ""}</div>'],33)
h=row(C,['','Name',n('Worth'),'Source'],30,'hd')
T=[[*x] for x in T]; assert len(T)==50
def cp(a,b,c): return f'<div style="text-align:center"><div class="lo red" style="font-size:27px;line-height:1.05">{b}</div><div style="font-size:19px;color:#3f4a64">{a}, {c}</div></div>'
rj('richest-person-every-state-2026','The Richest Person in Each State and Where Their Money Came From','.content{padding-left:24px!important;padding-right:24px!important}.gr{padding:0 9px;column-gap:8px}.gr:nth-child(even){background:#eceff6}.c2{gap:10px}.gt{margin-bottom:6px}',
H('The Richest Person in Each State','and Where Their Money Came From',s=51)+fr('<b>Forbes estimates as of October 9, 2026.</b> They move with the market.')
+'<div style="display:grid;grid-template-columns:1.15fr 1.15fr 1fr .8fr;gap:8px;margin-bottom:10px">'+cp('Louisiana','Chicken fingers','$20B')+cp('Wisconsin','Roofing supply','$23.6B')+cp('Kentucky','Self-storage','$8.9B')+cp('Alabama','Lumber','$1.7B')+'</div>'
+'<div class="c2">'+gt(h,*[rp(x) for x in T[:25]])+gt(h,*[rp(x) for x in T[25:]])+'</div>'+sr('Forbes, via Visual Capitalist. Individual or family fortunes; some were inherited. "ea." means each person. *Warren Buffett died December 1, 2026. Forbes did not identify South Dakota\'s.'))
