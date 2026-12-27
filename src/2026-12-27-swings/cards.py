exec(open('head.py').read())
import json,csv
P='TW-20261227-CHT-';J='RJ-20261227-CHT-'
sec=lambda x,c='#293352',n='':f'<div style="background:{c};color:#FAF9F7;font-size:18px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:8px 22px;flex:0 0 auto;display:flex;justify-content:space-between"><span>{x}</span><span>{n}</span></div>'
def rows(cols,rs): return ''.join(f'<div class="rw {k}" style="grid-template-columns:{cols}">'+''.join(f'<div>{x}</div>' for x in q)+'</div>' for k,q in rs)
# 17
chip=lambda t,c:f'<span style="display:inline-block;background:{c};color:#FAF9F7;font-family:Lora,serif;font-weight:700;font-size:27px;white-space:nowrap;border-radius:10px;padding:8px 10px;line-height:1.05;text-align:center;min-width:140px">{t}</span>'
Y=lambda t:f'<b style="font-family:Lora,serif;font-size:38px;line-height:1.02">{t}</b>'
tw(P+'TRUMPFORM','twtw-cht-trump-account-form-by-birth-year-'+D,'The Trump Account Form Your Kid May Need, by Birth Year','FAMILY',
H(70,'The Trump Account Form','Your Kid May Need,','by Birth Year')+fr("It's IRS <b>Form 4547.</b> Find your child's birth year.")+
T('215px 176px 1fr',['Born in','Need the form?','What to do in 2027'],[
('b',(Y('2025, 2026, or 2027'),chip('Yes','#3e74b4'),'The form is how you ask for the <b>$1,000 from the Treasury.</b> Send it even if your child has an account, then claim the account in the app. U.S. citizens only.')),
('',(Y('2011 to 2024'),chip('Usually no','#293352'),"The Treasury has opened accounts for most kids. <b>Find your child's in the official app</b> and finish the setup there. The $1,000 isn't for these years.")),
('hi',(Y('2010'),chip('Usually no','#293352'),'Same steps, but <b>December 31, 2027 is the last day</b> to open an account. After that, they need a job to add money.')),
('r',(Y('2009'),chip('Too late','#A51C30'),"They turn 18 in 2027, so <b>you can't open a new one.</b> One you've already claimed moves to regular IRA rules."))])+
pn('How to send it','<b>Use the Trump Accounts app or website, or your IRS online account.</b> You only need to do it once.')+
fn("No account in the app for a child born 2010 to 2024? You can open one there or with Form 4547. A child needs a Social Security number that's valid for work. A baby born in 2028 can qualify for the $1,000 too. To ask for the $1,000, you must expect the child to be your qualifying child for taxes that year and have legal authority to act for them. Sources: IRS Trump Accounts page and Form 4547 instructions; 26 CFR 1.530A-1T. Checked Dec. 27, 2026."),'.rw{padding:9px 22px;font-size:23px}')
# 16
V=lambda t,s='':f'<div style="text-align:right"><b class="v" style="font-size:29px">{t}</b>'+(f'<br><span style="font-size:18px">{s}</span>' if s else '')+'</div>'
g=lambda i,a,b,v,s='',k='':(k,(f'<div class="n">{i}</div>',f'<b>{a}</b><br><span style="font-size:20px">{b}</span>',V(v,s)))
tw(P+'GRANDTAX','twtw-cht-10-grandparent-tax-breaks-2027-'+D,'10 Grandparent Tax Breaks for 2027, and What Each Is Worth','FAMILY',
H(55,'10 Grandparent Tax Breaks for 2027,','and What Each Is Worth')+
'<div class="cd">'+sec('If your grandchild lives with you','#3e74b4','Up to')+rows('38px 1fr 250px',[
g(1,'Earned Income Credit','You need income from a job. No upper age limit with a child.','$4,573','one child','b'),
g(2,'College credit','First four years of college, if you claim them.','$2,500','a year per student','b'),
g(3,'Child Tax Credit','Under 17 at the end of the year.','$2,300','per child','b'),
g(4,'Child care credit','Under 13, for care while you work.','$1,050','income up to $75,000','b'),
g(5,'Head of household','Unmarried, and you pay over half the cost of the home.','$8,325','more deducted than single','b')])+
sec("If you're helping from your own home",'#293352','Limit')+rows('38px 1fr 250px',[
g(6,'Pay the school or hospital yourself','Tuition or medical bills only. Not room, board, or books.','No limit','and no gift tax form'),
g(7,'Give them money each year','No gift tax form needed up to this much.','$20,000','per grandchild'),
g(8,'Put five years into a 529 at once','File a gift tax form to spread it out.','$100,000','per grandchild'),
g(9,'Fund a Roth IRA for a working teen','Never more than they earned that year.','$7,500','a year'),
g(10,'Add to their Trump Account','A parent or guardian has to claim it first.','$5,000','a year from everyone')])+'</div>'+
pn('The difference','<b>The first five can cut your own taxes.</b> The other five let you give or save for them without extra tax.')+
fn("For 2027. Credits shrink or end as income rises. Only one person can claim a child, and a parent who lives there usually comes first. For 1 to 5, the child generally must live with you more than half the year. Row 4 can be a bit more at lower incomes, but never more than the tax you owe. Gifts in 7 to 10 all count toward one $20,000 per giver, per grandchild. Sources: IRS Rev. Proc. 2026-35, Notice 2026-66, Pubs. 501, 503, 596, 970; IRC 2503, 529, 530A. Checked Dec. 27, 2026."),'.rw{padding:4px 22px;line-height:1.16;font-size:22px}.n{width:36px;height:36px;font-size:19px}.pn{padding:11px 24px 12px;margin-top:10px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 6px}')
# 18
b=lambda i,a,d,lim,v,k='':(k,(f'<div class="n">{i}</div>',f'<b>{a}</b><br><span style="font-size:20px">{d}</span>',f'<span style="font-size:20px">{lim}</span>',f'<b class="v" style="font-size:{30 if len(v)<8 else 22}px;line-height:1.05">{v}</b>'))
tw(P+'COLLEGETAX','twtw-cht-biggest-tax-breaks-parents-paying-college-ranked-'+D,'The Biggest Tax Breaks for Parents Paying for College, Ranked','FAMILY',
H(56,'The Biggest Tax Breaks for Parents','Paying for College, Ranked')+
'<div class="cd">'+'<div class="hd" style="grid-template-columns:36px 1fr 200px 128px"><span></span><span>For your 2026 return</span><span>Gone at income of</span><span>Up to</span></div>'+rows('36px 1fr 200px 128px',[
b(1,'Earned Income Credit','A full-time student under 24 can still count.','$51,593<br>$58,863 joint','$4,427','b'),
b(2,'American Opportunity Credit','First four years. Up to $1,000 is refundable.','$90,000<br>$180,000 joint','$2,500','b'),
b(3,'Lifetime Learning Credit','Any year, even one class. One per tax return.','$90,000<br>$180,000 joint','$2,000','b'),
b(4,'Student loan interest','If the loan is in your name, like a Parent PLUS.','$100,000<br>$205,000 joint','$550*','b'),
b(5,'Credit for other dependents','For students too old for the $2,200 child credit.','Shrinks at $200,000<br>$400,000 joint','$500','b')])+
sec('No set dollar amount','#293352')+rows('36px 1fr 200px 128px',[
b(6,'529 plan','Money you take out for college is tax-free.','No income limit','Tax on<br>the growth'),
b(7,'Scholarships and grants','Tax-free for tuition, fees, and required books.','No income limit','Tax on<br>the award'),
b(8,'I bonds and EE bonds','For tuition, if the bonds are in your name.','$116,800<br>$182,650 joint','Tax on<br>interest'),
b(9,'Your IRA','No early penalty, but you usually owe income tax.','No income limit','The 10%<br>penalty')])+'</div>'+
pn('Pick one for each student','<b>You can\'t take 2 and 3 for the same student in the same year.</b> With two in college, you can use one of each.')+
fn('*$2,500 of interest deducted in the 22% bracket. Ranked by the most each can cut from federal tax in one year with one child. Income is adjusted gross income, or modified AGI for some rows. The student must be your dependent for 2, 3, and 5. Married couples generally have to file jointly for 1, 2, 3, 4, and 8. Sources: IRS Rev. Proc. 2025-32 and Pubs. 501, 596, 970. Checked Dec. 27, 2026.'),'.rw{padding:4px 20px;line-height:1.17;font-size:22px}.hd{padding:9px 20px;font-size:16px}.n{width:36px;height:36px;font-size:19px}.pn{padding:11px 24px 12px;margin-top:10px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 6px}')
# 19
st=lambda s,w:f'<div style="padding:2px 0;line-height:1.16"><b style="font-size:21px;color:#293352">{s}</b><br><span style="font-size:18px">{w}</span></div>'
A=[('Arkansas','Soda, candy, energy drinks, drinks under 50% juice'),('Florida','Soda, candy, energy drinks, prepared desserts'),('Idaho','Soda and candy'),('Indiana','Soft drinks and candy'),('Louisiana','Soft drinks, energy drinks, candy'),('Montana','Sugary drinks, energy drinks, candy, prepared desserts'),('North Dakota','Sweetened drinks, energy drinks, candy'),('Oklahoma','Soft drinks and candy'),('South Carolina','Soft drinks, sweetened drinks, energy drinks, candy'),('Texas','Sweetened drinks and candy'),('Utah','Soft drinks'),('Virginia','Sweetened drinks')]
tw(P+'SNAPSTATE','twtw-cht-snap-changing-2027-state-by-state-'+D,'SNAP Is Changing in 2027, State by State','SNAP',
H(70,'SNAP Is Changing in','2027, State by State')+fr("What you <b>can't buy with SNAP</b> where you live, and when it starts.")+
'<div class="cd">'+sec('Starting in 2027','#A51C30','5 states')+rows('200px 170px 1fr',[
('r',('<b class="k">Wyoming</b>','<b class="k rd">Feb. 1</b>','Sweetened carbonated drinks')),
('r',('<b class="k">Kansas</b>','<b class="k rd">Feb. 15</b>','Soft drinks and candy')),
('r',('<b class="k">Missouri</b>','<b class="k rd">Feb. 15</b>','Candy, prepared desserts, and some drinks')),
('r',('<b class="k">Hawaii</b>','<b class="k rd">April 1</b>','Soft drinks')),
('r',('<b class="k">Ohio</b>','<b class="k rd">April 1</b>','Sugary drinks and all fountain drinks'))])+
sec('Already in effect','#293352','12 states')+'<div style="flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr;column-gap:20px;padding:4px 22px;color:#3f4a64;align-content:space-around">'+''.join(st(*x) for x in A)+'</div>'+
sec('Not in effect','#5b6478','6 states')+rows('1fr',[('',('<b>Colorado, Iowa, Nebraska, Tennessee, West Virginia:</b> stopped by a court. <b>Nevada:</b> not until February 2028.',))])+'</div>'+
pn('Everywhere else','<b>The other 27 states and Washington, D.C. have no limits like these.</b> One item was added in every state: hot rotisserie chicken.')+
fn("Each state defines these foods its own way, so check your state's list. A separate lawsuit challenges the rest of these limits, so dates can change. Sources: USDA food restriction waivers page (updated Nov. 30, 2026); Aragon v. Rollins, orders of June 22 and Dec. 11, 2026. Checked Dec. 27, 2026."),'.rw{padding:4px 22px;font-size:21px}.pn{padding:10px 24px 11px;margin-top:10px}.pn .x{font-size:23px}.fr{margin-bottom:10px}.fn{font-size:14px;margin:8px 4px 6px}')
# 20
HP={int(r[0][:4]):int(r[1]) for r in list(csv.reader(open('data/house.csv')))[1:]}
LG,UG={},{}
for r in csv.DictReader(open('data/gas.csv')):
    if r['YYYYMM'][4:]=='13':
        try:v=float(r['Value'])
        except: continue
        if r['Description'].startswith('Leaded Regular'):LG[int(r['YYYYMM'][:4])]=v
        if r['Description'].startswith('Unleaded Regular'):UG[int(r['YYYYMM'][:4])]=v
MWC=[(1963,1.25),(1967,1.40),(1968,1.60),(1974,2.00),(1975,2.10),(1976,2.30),(1978,2.65),(1979,2.90),(1980,3.10),(1981,3.35),(1990,3.80),(1991,4.25),(1996,4.75),(1997,5.15),(2007,5.85),(2008,6.55),(2009,7.25)]
MW=lambda y:[v for a,v in MWC if a<=y][-1]
Gs=lambda y:UG.get(y) or LG[y]
yrs=list(range(1963,2026));assert len(yrs)==63
def blk(q):
    s='grid-template-columns:62px 1fr 66px 66px;column-gap:4px'
    return '<div style="display:flex;flex-direction:column;flex:1;border-right:1px solid #e5e2dc">'+f'<div style="display:grid;{s};background:#293352;color:#FAF9F7;font-size:15px;font-weight:700;padding:8px 10px"><span>Year</span><span style="text-align:right">House</span><span style="text-align:right">Gas</span><span style="text-align:right">Wage</span></div>'+''.join(f'<div style="display:grid;{s};flex:1;align-items:center;padding:0 10px;font-size:19px;font-variant-numeric:tabular-nums;color:#3f4a64;border-top:1px solid #eeece7;{"background:#f3f5f9" if i%2 else ""}"><b style="color:#293352">{y}</b><span style="text-align:right"><b style="color:#293352">${HP[y]:,}</b></span><span style="text-align:right">${Gs(y):.2f}</span><span style="text-align:right">${MW(y):.2f}</span></div>' for i,y in enumerate(q))+'</div>'
h68,h25=round(HP[1968]/MW(1968)),round(HP[2025]/MW(2025));print('hours',h68,h25,h68/2080,h25/2080)
tw(P+'YEAR18','twtw-cht-what-a-house-cost-the-year-you-turned-18-'+D,'What a House Cost the Year You Turned 18','THEN AND NOW',
H(74,'What a House Cost the','Year You Turned 18')+fr('With the price of gas and the <b>federal minimum wage.</b> Add 18 to your birth year.')+
'<div class="cd" style="flex-direction:row">'+blk(yrs[:21])+blk(yrs[21:42])+blk(yrs[42:])+'</div>'+
pn('How long you\'d have to work',f'<b>At minimum wage, a new house cost {h68/2080:.1f} years of full-time pay in 1968. In 2025, it was {h25/2080:.1f} years.</b>')+
fn('Not adjusted for inflation. House is the median price of a new home sold that year, and today\'s homes are often bigger. Gas is the yearly average for regular: leaded through 1975, unleaded after. Wage is the main federal minimum at the end of the year. Many states pay more now. Full-time is 2,080 hours a year, before taxes. Sources: U.S. Census Bureau and HUD; Energy Information Administration; Department of Labor. Checked Dec. 27, 2026.'),'.pn{padding:11px 24px 12px;margin-top:11px}.fn{font-size:14px;margin:8px 4px 6px}')
# 21
RT=json.load(open('data/rich50.json'));SN=json.load(open('data/sn.json'))
L=sorted(RT,key=lambda s:SN[s]);assert len(L)==50
top5=sorted(RT,key=lambda s:-RT[s][1])[:5]
NM={'WI':'Middleton (town)'}
def rb(q):
    s='grid-template-columns:143px 1fr 90px;column-gap:6px'
    return '<div style="display:flex;flex-direction:column;flex:1;min-width:0;border-right:1px solid #e5e2dc">'+f'<div style="display:grid;{s};background:#293352;color:#FAF9F7;font-size:15px;font-weight:700;padding:8px 14px"><span>State</span><span>Richest town</span><span style="text-align:right">Average</span></div>'+''.join(f'<div style="display:grid;{s};flex:1;align-items:center;padding:0 14px;font-size:18px;line-height:1.1;font-variant-numeric:tabular-nums;color:#3f4a64;border-top:1px solid #eeece7;white-space:nowrap;{"background:#e3ecf5" if x in top5 else ("background:#f8f7f4" if i%2 else "")}"><span>{SN[x]}</span><b style="color:#293352">{NM.get(x,RT[x][0])}</b><b style="text-align:right;color:#293352">${RT[x][1]:,}</b></div>' for i,x in enumerate(q))+'</div>'
tw(P+'RICHTOWN','twtw-cht-richest-town-in-every-state-'+D,'The Richest Town in Every State','INCOME',
H(70,'The Richest Town','in Every State')+fr('By average household income. <b>The five highest are in blue.</b>')+
'<div class="cd" style="flex-direction:row">'+rb(L[:25])+rb(L[25:])+'</div>'+
pn('For comparison','<b>The U.S. average is $113,530.</b> Half of households make under $80,734.')+
fn('Averages for 2020 to 2024, in 2024 dollars. Cities, villages, New England-style towns, and other named places with at least 1,000 households and a margin of error under one-third. Rural townships are left out. Some states are very close: in Texas, Highland Park and Piney Point Village are within $2,000. A few very high incomes can pull an average up, and capital gains aren\'t counted. Source: American Community Survey 5-year data, tables B19025 and B11001; our math. Checked Dec. 27, 2026.'),'.pn{padding:10px 24px 11px;margin-top:10px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 6px}.fr{margin-bottom:10px}')
# 34
jb=lambda i,a,w,c,k='':(k,(f'<div class="n">{i}</div>',f'<b>{a}</b>',w,f'<span style="font-size:19px">{c}</span>'))
rj(J+'JOBS10','rj-cht-10-jobs-that-help-pay-kids-college-'+D,"10 Jobs That Can Help Pay Your Kid's College Tuition",'COLLEGE',
H(60,'10 Jobs That Can Help Pay','Your Kid\'s College Tuition')+
T('36px 212px 1fr 318px',['','The job','What your kid could get','The catch'],[
jb(1,'College staff','<b>Full tuition, or at least $45,000 a year</b> at 700+ schools','Both schools have to be in the Tuition Exchange, and spots are limited','b'),
jb(2,'Military','<b>Up to 36 months</b> of your <span style="white-space:nowrap">Post-9/11</span> GI Bill','You need 6 years in, plus 4 more. Do it before you get out','b'),
jb(3,'Union worker','<b>$1,000 to $4,000</b> from Union Plus','A year in a participating union. Apply by January 31'),
jb(4,'Federal worker','<b>$1,000 to $5,000</b> from FEEA','3 years on the job, postal workers too. Apply by March 11'),
jb(5,'Home Depot','<b>$1,000 to $2,500</b>','Hourly, with a year on the job. Apply by January 20. This is the last year','hi'),
jb(6,'Truck driver','<b>$1,000 or $2,000,</b> renewable for 3 more years','OOIDA members. Apply by February 1. 5 are given a year'),
jb(7,'Letter carrier','<b>$4,000 a year</b> for 4 years','Union members with a high school senior. 5 a year, due each December'),
jb(8,'Teacher in Tennessee','<b>25% off tuition</b> at public colleges','Full-time, public school. Child under 24. Undergraduate only'),
jb(9,'State worker in Tennessee','<b>25% off tuition</b> at public colleges','Full-time. Child under 24. Undergraduate only'),
jb(10,'Police, fire, or EMS','<b>Up to $1,621 a month</b> in full-time school','Only if a parent died or was permanently and totally disabled on duty')])+
pn('Not on the list?','<b>Ask HR about scholarships or tuition discounts for employee families.</b> Most of these have to be applied for, and you have to be picked.')+
fn('Your own state or employer may offer more. Amounts are for 2026 to 2028 school years, depending on the program. Sources: The Tuition Exchange; VA; Union Plus; FEEA; The Homer Fund; OOIDA; NALC; Tennessee Higher Education Commission; U.S. Department of Justice. Checked Dec. 27, 2026.'),'.rw{padding:5px 20px;font-size:21px;line-height:1.18;column-gap:14px}.hd{padding:9px 20px;font-size:16px;column-gap:14px}.n{width:34px;height:34px;font-size:18px}.pn{padding:12px 24px 13px;margin-top:11px}.pn .x{font-size:24px}')
# 36
r6=lambda i,a,d,v,s,k='':(k,(f'<div class="n">{i}</div>',f'<b style="font-size:25px">{a}</b><br>{d}',f'<div style="text-align:right"><b class="v" style="font-size:40px">{v}</b><br><span style="font-size:18px">{s}</span></div>'))
rj(J+'TEENFILE','rj-cht-6-reasons-teen-should-file-2026-return-'+D,'6 Reasons Your Teen Should File a 2026 Tax Return','TAXES',
H(60,'6 Reasons Your Teen Should','File a 2026 Tax Return')+fr("For a teen you claim as a dependent. The return is <b>due April 15, 2027.</b>")+
'<div class="cd">'+sec('They have to file if any one is true','#A51C30')+rows('42px 1fr 210px',[
r6(1,'They made real money at a job','Total pay from every job in 2026.','$16,100','more than this'),
r6(2,'Their savings or stocks paid them','Interest, dividends, and gains from selling.','$1,350','more than this'),
r6(3,'They had a little of both','$5,000 in pay plus $500 in interest is enough.','Pay + $450','total is over this*'),
r6(4,'They worked for themselves','Mowing, tutoring, reselling. Count the profit.','$434','or more in profit**'),
r6(5,"They didn't report tips to the boss",'They owe Social Security and Medicare tax on them.','$20','or more in a month')])+
sec("They don't have to, but they should",'#3e74b4')+rows('42px 1fr 210px',[r6(6,'Tax came out of their paychecks',"Look at box 2 on the W-2. Filing is the only way to get it back, and most teens will.",'Box 2','is more than $0','b')])+'</div>'+
pn('It won\'t cost you the dependent','<b>Your teen checks the box that says someone can claim them.</b> You can still claim them on your return.')+
fn('*Or over $1,350, if that\'s more. The pay part tops out at $15,650. **The rule is $400 in net earnings, which is 92.35% of profit. For a single dependent under 65 who isn\'t blind. If a child\'s only income is interest and dividends, a parent may be able to report it instead. State rules are separate. Sources: IRS Rev. Proc. 2025-32, Pub. 501, and Topic 761; IRC 63, 6012, and 6017. Checked Dec. 27, 2026.'),'.rw{padding:8px 22px}')
# 38
import importlib.util,sys,os
os.chdir('data');spec=importlib.util.spec_from_file_location('bls','bls.py');B=importlib.util.module_from_spec(spec);spec.loader.exec_module(B);os.chdir('..')
YR=[2014,2015,2016,2017,2018,2019,2022,2023,2024]
IT24=[('Gas','CUUR0000SETB01'),('Women\'s dresses','CUUR0000SEAC02'),('Airline tickets','CUUR0000SETG01'),('Rental cars','CUUR0000SETA04'),('Oranges and other citrus','CUUR0000SEFK03'),('Women\'s shoes','CUUR0000SEAE03'),('Tomatoes','CUUR0000SEFL03'),('Berries and other fresh fruit','CUUR0000SEFK04'),('Eggs','CUUR0000SEFH'),('Women\'s coats and jackets','CUUR0000SEAC01'),('Girls\' clothes','CUUR0000SEAD'),('Propane and firewood','CUUR0000SEHE02'),('Ice cream','CUUR0000SEFJ03'),('Houseplants and flowers','CUUR0000SEHL02'),('Major appliances','CUUR0000SEHK01'),('Soup','CUUR0000SEFT01'),('Hotel rooms','CUUR0000SEHB02'),('Potatoes','CUUR0000SEFL01'),('Men\'s suits and coats','CUUR0000SEAA01'),('Men\'s pants and shorts','CUUR0000SEAA04'),('Jewelry','CUUR0000SEAG02'),('TVs','CUUR0000SERA01'),('Computers','CUUR0000SEEE01'),('Toys','CUUR0000SERE01')]
FULL='January February March April May June July August September October November December'.split()
TB24=[]
for n,s in IT24:
    f,l=B.sea(B.D[s],YR);lo=min(range(12),key=lambda m:f[m]);hi=max(range(12),key=lambda m:f[m]);TB24.append((lo,-((1+f[lo]/100)/(1+f[hi]/100)-1)*100,n,hi,len(l)))
TB24.sort(key=lambda x:(x[0],-x[1]))
for x in TB24:print(FULL[x[0]],x[2],'%.1f'%x[1],FULL[x[3]],x[4])
json.dump(TB24,open('data/t24.json','w'))
def mb(q):
    s='grid-template-columns:1fr 112px 78px;column-gap:8px';o='';last=None
    for lo,g_,n,hi,_ in q:
        if lo!=last:o+=f'<div style="background:#3e74b4;color:#FAF9F7;display:flex;justify-content:space-between;align-items:center;padding:5px 16px"><b style="font-family:Lora,serif;font-size:27px">{FULL[lo]}</b></div>';last=lo
        o+=f'<div style="display:grid;{s};flex:1;align-items:center;padding:3px 16px;font-size:21px;line-height:1.12;color:#3f4a64;border-top:1px solid #e5e2dc"><b style="color:#293352">{n}</b><span style="font-size:19px">{FULL[hi]}</span><b style="text-align:right;color:#3e74b4;font-family:Lora,serif;font-size:24px">{g_:.0f}%</b></div>'
    return '<div style="display:flex;flex-direction:column;flex:1;min-width:0;border-right:1px solid #e5e2dc">'+f'<div style="display:grid;{s};background:#293352;color:#FAF9F7;font-size:15px;font-weight:700;padding:8px 16px"><span>Best month</span><span>Priciest</span><span style="text-align:right">Gap</span></div>'+o+'</div>'
cut=next(i for i,x in enumerate(TB24) if i>=11 and (x[0]!=TB24[i-1][0] or i==12))
rj(J+'BEST24','rj-cht-24-things-to-buy-2027-best-month-'+D,'24 Things to Buy in 2027, and the Best Month for Each','WHEN TO BUY',
H(62,'24 Things to Buy in 2027,','and the Best Month for Each')+fr("When prices have been lowest on average, based on government price data.")+
'<div class="cd" style="flex-direction:row">'+mb(TB24[:cut])+mb(TB24[cut:])+'</div>'+
pn('How to use the gap',"<b>It's how much lower the average price has been in the best month than in the priciest one.</b> A good sale any time of year can still beat it.")+
fn("A pattern from past years, not a promise for 2027. We compared each month with the 12-month average around it, for 2014 to 2019 and 2022 to 2024, to take out long-term price changes. For airline tickets and hotels, the month is when you book, not when you travel. Source: Bureau of Labor Statistics consumer price data, not seasonally adjusted; our math. Checked Dec. 27, 2026."),'.pn{padding:12px 24px 13px;margin-top:11px}.pn .x{font-size:24px}')
json.dump(OUT,open('out.json','w'),indent=1)
