exec(open('head.py').read())
import json,datetime as dt
from states import R as ST
n=lambda i:f'<div class="n">{i}</div>'
K=lambda a,b:f'<b>{a}</b><br>{b}'
P='TW-20261226-CHT-';J='RJ-20261226-CHT-'
# 1
r=lambda a,s,x,y,z,k='':(k,(f'<b>{a}</b><br><span style="font-size:19px">{s}</span>',x,f'<span class="v">{y}</span>',f'<b class="rd">{z}</b>'))
tw(P+'MED27','twtw-cht-medicare-2027-what-changes-costs-'+D,'Medicare in 2027: What Changes and What It Costs','MEDICARE',
H(76,'Medicare in 2027: What','Changes and What It Costs')+fr('Eight numbers that move on January 1. <b>The biggest jump is on the drug side.</b>')+
T('1fr 130px 172px 112px',['What you pay','2026','2027','Change'],[
r('Part B premium','Standard, per month','$202.90','$209.40','+$6.50'),
r('Part B deductible','Per year','$283','$292','+$9'),
r('Hospital deductible (Part A)','Each benefit period, not each year','$1,736','$1,776','+$40'),
r('Hospital, days 61 to 90','Per day','$434','$444','+$10'),
r('Skilled nursing, days 21 to 100','Per day. Days 1 to 20 are $0','$217','$222','+$5'),
r('Drug plan deductible','The most a plan can charge','$615','$700','+$85','hi'),
r('Drug spending cap','Covered drugs, per year','$2,100','$2,400','+$300','hi'),
r('Higher premiums start above','2025 income, one person (couple: $224,000)','$109,000','$112,000','+$3,000')])+
pn('What to check in January','<b>If you take expensive drugs, you could pay up to $300 more in 2027 before the cap stops the bills.</b> Ask your plan about spreading it out by month.')+
fn('Original Medicare amounts. A Medicare Advantage plan sets its own hospital and nursing costs. Sources: CMS 2027 Parts A and B fact sheet; CMS 2027 Part D parameters. Checked Dec. 26, 2026.'),'.rw{padding:6px 22px}')
# 2
def B(a,m,w):
    q=lambda v,c,l:f'<div style="display:flex;align-items:center;gap:12px;margin:3px 0"><span style="width:76px;font-size:19px;font-weight:600;color:#3f4a64">{l}</span><div class="bar" style="width:{v*7.4:.0f}px;background:{c}"></div><b style="font-family:Lora,serif;font-size:26px">{v}%</b></div>'
    return ('',(f'<b style="font-size:23px">{a}</b>',q(w,'#4E84C4','Women')+q(m,'#293352','Men')))
tw(P+'LTCODDS','twtw-cht-odds-long-term-care-after-65-'+D,'After 65, How Likely Are You to Need Long-Term Care?','LONG-TERM CARE',
H(68,'After 65, How Likely Are You','to Need Long-Term Care?')+
hero('56 in 100','people turning 65 are projected to need <b>serious help with daily life</b> at some point, like bathing, dressing, or eating.','font-size:78px')+
T('300px 1fr',['How long you need help','Share of people turning 65'],[B('Never',51,36),B('Less than 1 year',11,12),B('1 to 2 years',7,9),B('2 to 5 years',13,16),B('More than 5 years',18,26)])+
T('1fr 1fr 1fr',['Who pays for paid care','',''],[('',('<span class="v">43%</span> Medicaid','<span class="v">37%</span> You and your family','<span class="v">20%</span> Everyone else'))],'fx').replace('<div class="cd fx">','<div class="cd fx" style="margin-top:14px">')+
pn('Two papers to sign while you can','A <b>financial power of attorney</b> and a <b>health care power of attorney</b> let someone you trust step in without going to court first.')+
fn('Need means help with 2 or more daily activities for 90+ days, or severe cognitive impairment. Much of this help is unpaid family care. Rounded projections, not a forecast for you. Source: HHS (ASPE), 2022, for people turning 65 in 2021 to 2025.'))
# 3
tw(P+'PHOTOS','twtw-cht-who-can-access-photos-accounts-'+D,'Who Can Access Your Photos and Accounts After You Die?','ESTATE',
H(68,'Who Can Access Your Photos','and Accounts After You Die?')+fr('Often nobody, unless you name them first. <b>Your will usually isn\'t enough to get family past a login.</b>')+
T('176px 1fr 356px',['Company','What the person you name gets','Where to set it up'],[
('hi',('<span class="k">Apple</span>','<b>Photos, messages, notes, files, and backups.</b> Not your saved passwords, payment info, or movies and books you bought.','Settings, your name, Sign-In &amp; Security, <b>Legacy Contact</b>')),
('',('<span class="k">Google</span>','<b>Whatever you pick,</b> such as Photos, Gmail, or Drive. You can name up to 10 people.','Google Account, Data &amp; privacy, <b>Make a plan for your digital legacy</b>')),
('',('<span class="k">Microsoft OneDrive</span>','<b>Your OneDrive files and photos,</b> to view and download. They need a Microsoft account.','OneDrive on the web, Settings, <b>Digital legacy</b>')),
('',('<span class="k">Facebook</span>','<b>They look after your profile.</b> They can download your photos and posts if you allow it. They can\'t read your messages.','Accounts Center, Account ownership and control, <b>Memorialization</b>')),
('r',('<span class="k">Amazon</span>','<b>You can\'t name anyone ahead of time.</b> Family has to contact Amazon with a death certificate and estate papers, and Kindle books don\'t transfer.','No setting. <b>Save copies of photos somewhere else</b>'))])+
pn('Do this one first','<b>Apple gives you an access key when you name someone.</b> Print it and keep it with your estate papers. Without that key, your family may need a court order.')+
fn('Menu names can change with updates. Sources: Apple Support; Google Account Help; Microsoft Support; Meta and Amazon help pages. Checked Dec. 26, 2026.'),'.rw{padding:9px 22px}')
# 4
m=lambda v:f'${v:,.0f}'
def col(a,b):
    s='<div class="cd" style="border-radius:12px"><div class="hd g4"><span></span><span>State</span><span>Tax</span><span>Ins.</span><span>Elec.</span><span>Total</span></div>'
    for i,(q,v) in list(enumerate(ST,1))[a:b]:
        s+=f'<div class="rw g4{" r" if i<=5 else " b" if i>45 else ""}"><span>{i}</span><b>{q}</b><span>{m(v["t"])}</span><span>{m(v["i"])}</span><span>{m(v["e"])}</span><b class="tt">{m(v["s"])}</b></div>'
    return s+'</div>'
tw(P+'PAIDHOME','twtw-cht-paid-off-home-3-costs-50-states-'+D,'3 Costs of a Paid-Off Home, Compared Across All 50 States','HOME',
H(64,'3 Costs of a Paid-Off Home,','Compared Across All 50 States')+fr('Property tax, insurance, and electricity for a year, <b>ranked from most to least.</b>')+
'<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1 1 auto;min-height:0">'+col(0,25)+col(25,50)+'</div>'+
pn('Before you retire',f'<b>A paid-off house still costs {m(ST[0][1]["s"])} a year in {ST[0][0]} and {m(ST[-1][1]["s"])} in {ST[-1][0]},</b> before repairs, water, or heat.')+
fn('Tax is the median paid on owner-occupied homes, with or without a mortgage. Insurance is the average HO-3 premium. Electricity is the average monthly bill times 12. Your home will differ. Sources: Census ACS 2025; NAIC 2023 data via Triple-I; EIA 2025. Newest available, checked Dec. 26, 2026.'),
'.content{padding-left:32px;padding-right:32px}.g4{grid-template-columns:22px 1fr 58px 58px 58px 68px!important;column-gap:6px!important;font-size:16px!important;padding:0 10px!important;font-variant-numeric:tabular-nums}.hd.g4{font-size:13px!important;letter-spacing:.3px;padding:6px 10px!important}.g4 span:nth-child(n+3),.g4 .tt{text-align:right}.g4 span:first-child{color:#5b6478;font-size:14px}.g4 b{white-space:nowrap}.pn{padding:11px 24px 13px}.pn .x{font-size:24px}')
# 5
def yr(s,y=2027):
    o={};t=s
    while t.year==y:o.setdefault(t.month,[]).append(t.day);t+=dt.timedelta(14)
    return o
A,Bb=yr(dt.date(2027,1,1)),yr(dt.date(2027,1,8))
MN='January February March April May June July August September October November December'.split()
def ch(o,k): 
    v=o[k];s=', '.join(map(str,v));return f'<b class="v bl" style="font-size:27px">{s}</b>' if len(v)==3 else f'<span style="font-size:24px">{s}</span>'
rows=[('b' if len(A[i])==3 or len(Bb[i])==3 else '',(f'<b>{MN[i-1]}</b>',ch(A,i)+('<span class="bl" style="font-weight:700">*</span>' if i==1 else ''),ch(Bb,i))) for i in range(1,13)]
rj(J+'PAY3','rj-cht-3-paycheck-months-2027-'+D,'Paid Every 2 Weeks? Find Your 3-Paycheck Months in 2027','WORK &amp; PAY',
H(60,'Paid Every 2 Weeks? Find Your','3-Paycheck Months in 2027')+fr('Find your first Friday payday of the year. <b>Blue months have three.</b>')+
T('230px 1fr 1fr',['Month','First payday Jan. 1','First payday Jan. 8'],rows)+
pn('What to do with the third check','If your rent, car, and insurance run on two checks a month, <b>most of the third one has no bill waiting for it.</b> Decide where it goes before it lands.')+
fn('*January 1 is a holiday, so employers often pay that check on December 31, 2026. Then January has two. Paid on Thursdays? Your months are April and September, or July and December. Dates counted from the 2027 calendar.'),'.rw{padding:4px 26px}')
# 6
C6=[('Hyundai Venue SE','2027','SUV',20850,1650),('Chevrolet Trax LS','2026','SUV',21700,1795),('Kia K4 LX','2027','Sedan',22390,1245),('Hyundai Elantra SE','2026','Sedan',22825,1295),('Nissan Sentra S','2027','Sedan',22990,1275),('Nissan Kicks S','2027','SUV',22990,1575),('Toyota Corolla LE','2027','Sedan',23325,1295),('Volkswagen Jetta S','2027','Sedan',23995,1325),('Chevy Trailblazer Limited LS','2027','SUV',23600,1795),('Subaru Impreza','2027','Hatch',24595,1295),('Kia K4 Hatchback EX','2027','Hatch',25090,1245),('Mazda3 2.5 S','2027','Sedan',24750,1315),('Toyota Corolla Hatchback','2027','Hatch',24780,1295),('Honda Civic LX','2027','Sedan',24995,1295),('Kia Seltos LX','2027','SUV',24990,1495)]
C6.sort(key=lambda x:x[3]+x[4]); json.dump(C6,open('cars.json','w'))
rj(J+'CHEAPCARS','rj-cht-cheapest-new-cars-2027-'+D,'The Cheapest New Cars You Can Buy in 2027','CARS',
H(66,'The Cheapest New Cars','You Can Buy in 2027')+fr('Ranked by the price <b>with the delivery charge you can\'t skip.</b>')+
T('42px 1fr 92px 130px 150px',['','Model and trim','Type','Base price','You start at'],[('b' if i<=3 else '',(n(i),f'<b>{a}</b> <span style="font-size:18px">{y}</span>',f'<span style="font-size:20px">{k}</span>',m(p),f'<span class="v" style="font-size:28px">{m(p+d)}</span>')) for i,(a,y,k,p,d) in enumerate(C6,1)])+
pn('Watch the model year','<b>The low-priced Trax LS ends with 2026.</b> Chevy drops that trim for 2027, and it starts at $25,495 with delivery when it arrives in spring.')+
fn('Before tax, title, dealer fees, and options. Two that could join the list: the Mitsubishi Outlander Sport ($23,995 before delivery) and the Slate electric truck ($26,400 with delivery), which just started production. Sources: each maker\'s price page or pricing release. Checked Dec. 26, 2026.'),'.rw{padding:2px 20px}.n{width:36px;height:36px;font-size:19px}')
# 7
q=lambda a,b,c,d,k='':(k,(f'<span class="k" style="font-size:25px">{a}</span>',f'<b>{b}</b>',c,d))
rj(J+'NORECEIPT','rj-cht-no-gift-receipt-12-stores-'+D,'No Gift Receipt? What 12 Major Stores Will Give You Back','EVERYDAY MONEY',
H(58,'No Gift Receipt? What 12 Major','Stores Will Give You Back')+
T('176px 288px 1fr 118px',['Store','You get','At what price','ID?'],[
q("Kohl's",'Merchandise credit','Lowest sale price, last 13 weeks','Maybe'),
q('JCPenney','Return voucher','Lowest price, last 45 days','Yes'),
q("Macy's",'Store credit','Lowest price, last 180 days','Not listed'),
q("Dick's",'Store credit','Lowest selling price','Yes'),
q('Home Depot','Store credit','Lowest advertised price','Yes'),
q('CVS','Store credit','Can be the lowest advertised price, last 60 days','Yes'),
q('Walmart','Walmart gift card','Not listed','Yes'),
q('Target','Return card, stores only','Not listed. Can say no','Yes'),
q('T.J. Maxx','Merchandise credit','Not listed','Yes'),
q('Nordstrom','Gift card, if approved','Current price','Yes'),
q('Best Buy','Store credit, if approved','Not listed. No tax back','Not listed'),
q('Amazon','Gift card credit','Needs the 17-digit order number','No','hi')])+
pn('Ask for this first','<b>Text the giver for a photo of the receipt or order number.</b> It can get you what they paid instead of the lowest sale price.')+
fn('Any store can turn down a return without a receipt, and some items are excluded. Sources: each store\'s own return policy. Checked Dec. 26, 2026.'),'.rw{padding:5px 20px;font-size:21px;column-gap:12px}.hd{column-gap:12px;padding:10px 20px}')
# 8
I8=[('American Family','American Family Insurance Co.',.30),('Travelers','Standard Fire Insurance Co.',.38),('Auto-Owners','Auto-Owners Insurance Co.',.47),('Amica','Amica Mutual Insurance Co.',.50),('Erie','Erie Insurance Exchange',.55),('State Farm','State Farm Mutual Automobile',.59),('Nationwide','Nationwide Ins. Co. of America',.72),('Progressive','Progressive Direct',.75),('Allstate','Allstate Fire and Casualty',.81),('Mercury','Mercury Insurance Co.',.82),('Farmers','Farmers Insurance Exchange',.85),('GEICO','GEICO General',.88),('Liberty Mutual','Liberty Mutual Personal',.96),('USAA','USAA Casualty',1.00),('Safeco','Now sold as Liberty Mutual',1.62)]
rj(J+'COMPLAINTS','rj-cht-15-car-insurers-complaint-rate-'+D,'15 Major Car Insurers, Ranked by Complaint Rate','CARS',
H(66,'15 Major Car Insurers,','Ranked by Complaint Rate')+fr('<b>1.00 is average for a company\'s size.</b> 0.50 is half what you\'d expect.')+
T('42px 470px 1fr',['','Insurer (company measured)','2025 complaint index'],[('b' if i<=5 else 'pk' if v>1 else '',(n(i),f'<b>{a}</b> <span style="font-size:17px">{b}</span>',f'<div style="display:flex;align-items:center;gap:10px"><div class="bar" style="width:{v*165:.0f}px;background:{"#A51C30" if v>1 else "#4E84C4" if i<=5 else "#293352"}"></div><b style="font-family:Lora,serif;font-size:26px">{v:.2f}</b></div>')) for i,(a,b,v) in enumerate(I8,1)])+
pn('Check the name on your ID card','<b>One brand can be several companies with different records.</b> Another Liberty Mutual company scored 2.33.')+
fn('Closed, confirmed complaints compared with share of premiums, private passenger auto, 2025. Data: NAIC, as compiled by Settlement Insight and CoverForge, read Oct. to Nov. 2026. It measures complaints, not price or coverage.'),'.rw.pk{background:#fcf2f3}.rw{padding:1px 20px}.n{width:34px;height:34px;flex-shrink:0;font-size:18px}')
# 9
sec=lambda x,c:f'<div style="background:{c};color:#FAF9F7;font-size:18px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:9px 22px;flex:0 0 auto">{x}</div>'
def G(t,c,rs): return sec(t,c)+''.join(f'<div class="rw" style="grid-template-columns:330px 1fr"><div><b>{a}</b></div><div>{b}</div></div>' for a,b in rs)
rj(J+'EXPIRE','rj-cht-when-miles-points-expire-'+D,'When Airline Miles and Hotel Points Expire, Program by Program','TRAVEL',
H(56,'When Airline Miles and Hotel','Points Expire, Program by Program')+
'<div class="cd">'+G('After 12 months with no activity','#A51C30',[('Frontier Miles','You have to <b>earn</b> miles. Using them doesn\'t count'),('IHG One Rewards','Earn or redeem. Elite members\' points don\'t expire')])+
G('After 18 months','#293352',[('Choice Privileges','Elite members\' points don\'t expire'),('Wyndham Rewards','And <b>every point expires after 4 years,</b> even if you\'re active')])+
G('After 24 months','#293352',[('American AAdvantage','Doesn\'t apply to primary cardholders'),('Hilton Honors','A stay, a purchase of points, or a partner earn counts'),('Marriott Bonvoy','Points moved between members don\'t count'),('World of Hyatt','Hyatt says it can\'t restore them once they\'re gone')])+
G('They don\'t expire','#3e74b4',[('Delta, United, Southwest,<br>JetBlue, Alaska and Hawaiian','Southwest takes them back if you close your account'),('Best Western Rewards','No activity needed')])+'</div>'+
pn('The cheap way to reset the clock','<b>American, Marriott, Hilton, IHG, and Wyndham have dining programs.</b> Link a card, and one posted meal counts as earning.')+
fn('Personal accounts. Wyndham\'s 4-year rule has an exception for one of its cards. Alaska and Hawaiian share Atmos Rewards, which can lock an account idle for 2 years. Sources: each program\'s own terms. Checked Dec. 26, 2026.'),'.rw{padding:5px 22px}')
json.dump(OUT,open('out.json','w'),indent=1)
