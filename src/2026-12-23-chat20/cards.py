import re
U='../2026-12-23-upload/h/'
c=open(U+'twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23.html').read()
TB=c[c.index(':root{'):c.index('.headline{')]; TF=c[c.index('<footer'):]
r=open(U+'rj-rer-do-not-call-6-calls-2026-12-23.html').read()
RB=r[r.index(':root{'):r.index('</style>')] if '</style>' in r else r[r.index(':root{'):r.index('<body')]
RF=r[r.index('<footer'):]
X='''
.content{padding-bottom:0}
.headline .hl{display:block;white-space:nowrap}
.fr{font-size:24px;font-weight:500;color:#3f4a64;line-height:1.3;margin:0 0 14px}
.fr b{color:#293352}
.cd{background:#fff;border:1px solid #e5e2dc;border-radius:18px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 12px 32px rgba(41,51,82,.07);overflow:hidden;flex:1 1 auto;display:flex;flex-direction:column;min-height:0}
.cd.fx{flex:0 0 auto}
.hd{background:#293352;color:#FAF9F7;font-size:17px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;padding:11px 22px;display:grid;column-gap:16px}
.rw{flex:1;display:grid;column-gap:16px;align-items:center;padding:7px 22px;border-top:1px solid #e5e2dc;font-size:22px;line-height:1.24;color:#3f4a64}
.rw b{color:#293352;font-weight:700}
.rw .k{font-family:Lora,serif;font-weight:700;font-size:27px;line-height:1.1;color:#293352}
.rw .v{font-family:Lora,serif;font-weight:700;font-size:30px;line-height:1.1;color:#293352}
.bl{color:#3e74b4!important}.rd{color:#A51C30!important}
.rw.hi{background:#efece7}.rw.b{background:#e3ecf5}.rw.r{background:#fcf2f3}
.n{width:42px;height:42px;border-radius:50%;background:#293352;color:#FAF9F7;font-family:Lora,serif;font-weight:700;font-size:23px;display:flex;align-items:center;justify-content:center}
.hero{flex:0 0 auto;background:#fff;border:1px solid #e5e2dc;border-radius:18px;box-shadow:0 2px 4px rgba(41,51,82,.06),0 22px 52px rgba(41,51,82,.10);padding:16px 28px;margin-bottom:14px;display:flex;align-items:center;gap:26px}
.hero .a{font-family:Lora,serif;font-weight:700;font-size:84px;line-height:1;color:#293352;white-space:nowrap}
.hero .w{font-size:26px;line-height:1.28;color:#3f4a64;font-weight:500}.hero .w b{color:#293352}
.pn{flex:0 0 auto;background:#293352;border-radius:14px;padding:15px 26px 17px;margin-top:14px}
.pn .l{font-size:16px;font-weight:700;color:#f0a9b4;letter-spacing:1.6px;text-transform:uppercase;margin-bottom:4px}
.pn .x{font-size:26px;font-weight:500;color:#FAF9F7;line-height:1.27}
.fn{flex:0 0 auto;font-size:15px;color:#5b6478;line-height:1.32;margin:10px 4px 8px}
.bar{height:26px;border-radius:0 6px 6px 0}
'''
RX='.content{padding:8px 44px 0}.fr{text-align:center}.fn{text-align:center}.pn{background:#293352}\n'
OUT={}
def H(sz,*l): return f'<h1 class="headline" style="font-family:Lora,serif;font-weight:700;color:#293352;font-size:{sz}px;line-height:1.05;letter-spacing:-1.4px;margin:0 0 10px;">'+''.join(f'<span class="hl">{x}</span>' for x in l)+'</h1>'
def tw(cid,f,title,mark,body,css=''):
    open('h/'+f+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TB}{X}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n{TF}'); OUT[cid]=('TW',f,title)
def rj(cid,f,title,pill,body,css=''):
    open('h/'+f+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RB}{X}{RX}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>\n<main class="content"><span class="pill">{pill}</span>{body}</main>\n{RF}'); OUT[cid]=('RJ',f,title)
def T(cols,head,rows,cls=''):
    s=f'grid-template-columns:{cols}'
    return f'<div class="cd {cls}">'+(f'<div class="hd" style="{s}">'+''.join(f'<span>{x}</span>' for x in head)+'</div>' if head else '')+''.join(f'<div class="rw {k}" style="{s}">'+''.join(f'<div>{x}</div>' for x in q)+'</div>' for k,q in rows)+'</div>'
def N(items,cls=''): return T('42px 1fr',None,[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(items,1)],cls)
fr=lambda x:f'<p class="fr">{x}</p>'
pn=lambda l,x:f'<div class="pn"><div class="l">{l}</div><div class="x">{x}</div></div>'
fn=lambda x:f'<p class="fn">{x}</p>'
hero=lambda a,w,st='':f'<div class="hero"><div class="a" style="{st}">{a}</div><div class="w">{w}</div></div>'
D='2026-12-23'
# 1 ages
tw('TW-20261223-CHT-HEALTHAGES','twtw-cht-5-birthdays-health-insurance-'+D,'5 Birthdays That Change Your Health Insurance, and What to Do at Each','HEALTH COVERAGE',
H(66,'5 Birthdays That Change','Your Health Insurance, and','What to Do at Each')+
T('120px 1fr 1fr',['Age','What changes','What to do'],[
('',('<span class="v" style="font-size:52px">21</span>','<b>Adult pricing starts</b> on Marketplace plans. In most states it is the base rate every older age is multiplied from.','Compare your own plan with staying on a parent\'s. You can stay until 26.')),
('',('<span class="v" style="font-size:52px">26</span>','<b>You age off a parent\'s plan.</b> The exact end date depends on the plan.','Ask for the end date. You get <b>60 days before and 60 days after</b> it to pick a Marketplace plan.')),
('',('<span class="v" style="font-size:52px">55</span>','<b>HSA catch-up opens.</b> The 2027 limit goes to $5,500 for self-only coverage, or $10,000 for a family plan.','Add the extra <b>$1,000</b>. Each spouse 55 or older needs their own HSA for it.')),
('r',('<span class="v rd" style="font-size:52px">64</span>','<b>Marketplace prices peak</b> at up to <b>3 times</b> a 21-year-old\'s rate for the same plan.','Find your Medicare dates. Your sign-up window opens 3 months before the month you turn 65.')),
('b',('<span class="v bl" style="font-size:52px">65</span>','<b>Medicare starts,</b> and HSA deposits stop once you enroll.','Sign up in your 7-month window, unless you have coverage from a current job at a larger employer.'))])
+pn('The birthday with a permanent price','Miss your Part B window without job coverage, and the premium goes up <b>10% for each full year</b> you waited.')
+fn('Sources: HealthCare.gov; 45 CFR 147.102 and CMS age curve (a few states set their own; NY and VT don\'t price by age); IRS Rev. Proc. 2026-24; Medicare.gov. HSA limits include the $1,000 catch-up. Checked Dec. 23, 2026.'))
# 2 UTMA
S={'AL':'21','AK':'21*25','AZ':'21','AR':'21','CA':'18*21','CO':'21','CT':'21','DE':'21','DC':'18*21','FL':'21*25','GA':'21','HI':'21','ID':'21','IL':'21','IN':'21','IA':'21','KS':'21','KY':'18','LA':'22','ME':'18*21','MD':'21','MA':'21','MI':'18*21','MN':'21','MS':'21','MO':'21','MT':'21','NE':'21','NV':'18*21','NH':'21','NJ':'21','NM':'21','NY':'21','NC':'21','ND':'21','OH':'21*25','OK':'18*21','OR':'21*25','PA':'21','RI':'21','SC':'21','SD':'18','TN':'21*25','TX':'21','UT':'21','VT':'21','VA':'18*25','WA':'21*25','WV':'21','WI':'21','WY':'21*30'}
NM=dict(zip('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split(),'Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware D.C. Florida Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada N._Hampshire New_Jersey New_Mexico New_York N._Carolina N._Dakota Ohio Oklahoma Oregon Pennsylvania Rhode_Island S._Carolina S._Dakota Tennessee Texas Utah Vermont Virginia Washington W._Virginia Wisconsin Wyoming'.split()))
assert len(S)==51
def cell(k):
    a,_,b=S[k].partition('*'); col={'18':'r','22':'hi'}.get(a,'')
    return f'<div class="u {col}"><span>{NM[k].replace("_"," ")}</span><b>{a}{"<i>to "+b+"</i>" if b else ""}</b></div>'
ks=sorted(S,key=lambda k:NM[k].replace('_',' ').replace('N. ','North ').replace('S. ','South ').replace('W. ','West ').replace('D.C.','District'))
tw('TW-20261223-CHT-UTMAAGE','twtw-cht-custodial-account-age-by-state-'+D,'18, 21, or 25, and When Your State Hands a Child the Account','FAMILY',
H(64,'18, 21, or 25, and When Your','State Hands a Child the Account')+
fr('The age a custodial account (UTMA) becomes the child\'s when you gave the money as a gift. <b>&ldquo;To&rdquo; is the latest age you can choose when you open it.</b>')+
'<div class="cd"><div class="ug">'+''.join(cell(k) for k in ks)+'</div></div>'+
pn('What happens that day','The money was the child\'s from day one. At this age they control it, and <b>can spend it on anything.</b> You can\'t take it back.')+
fn('Gifts made during your life; money left by will or trust can have other ages. Some states let you pick an age under 21. In some &ldquo;to 25&rdquo; states, such as Florida and Virginia, the child can ask for the money at 21. Louisiana\'s 22 (was 18) also covers older accounts not yet handed over in 2023. Sources: state Transfers to Minors Acts; SSA POMS SI 01120.205; Finaid. Checked Dec. 23, 2026.'),
'.ug{display:grid;grid-template-columns:repeat(3,1fr);grid-auto-flow:column;grid-template-rows:repeat(17,1fr);flex:1}.u{display:flex;justify-content:space-between;align-items:center;padding:0 16px;border-bottom:1px solid #e5e2dc;border-right:1px solid #e5e2dc;font-size:22px;color:#3f4a64;line-height:1.1}.u b{font-family:Lora,serif;font-size:25px;color:#293352;white-space:nowrap}.u i{font-style:normal;font-size:20px;color:#3e74b4;margin-left:6px}.u.r{background:#fcf2f3}.u.r b{color:#A51C30}.u.r i{color:#3e74b4}.u.hi{background:#efece7}')
# 3 couple
tw('TW-20261223-CHT-MEDCOUPLE','twtw-cht-medicare-cost-couple-turning-65-2027-'+D,'What Medicare Really Costs a Couple Turning 65 in 2027','MEDICARE',
H(70,'What Medicare Really Costs a','Couple Turning 65 in 2027')+
fr('Tom and Linda choose Original Medicare, a drug plan, and Medigap Plan G. This is 12 months for both of them at 2027 rates.')+
T('1fr 270px 170px',['The bill','How it adds up','Both, a year'],[
('',('<span class="k">Part B premium</span><br>doctor and outpatient coverage','$209.40 a month each','<span class="v">$5,026</span>')),
('',('<span class="k">Medigap Plan G</span><br>the middle price at 65 in Iowa\'s official guide','$2,417 a year each','<span class="v">$4,834</span>')),
('',('<span class="k">Part D drug plan</span><br>CMS average for a stand-alone plan','$36 a month each','<span class="v">$864</span>')),
('',('<span class="k">Part B deductible</span><br>the one gap Plan G leaves','$292 a year each','<span class="v">$584</span>')),
('hi',('<span class="k">Before any prescriptions</span>','','<span class="v" style="font-size:42px">$11,308</span>')),
('r',('<span class="k">Their own drug costs</span><br>a legal cap on covered Part D drugs','up to $2,400 each','<span class="v rd">+$4,800</span>'))])
+pn('What moves this number most','Plan G at 65 runs from <b>$1,853 to $3,767 a year</b> in Iowa for the same benefits. Compare prices for the same letter.')
+fn('Illustrative couple; premium-free Part A; joint 2025 income of $224,000 or less, so no surcharge. Leaves out dental, vision, hearing, and long-term care. Medigap rates are for a man and vary by state. Sources: CMS 2027 fact sheets; Medicare & You 2027; Iowa SHIIP guide (Dec. 1, 2026 rates). Checked Dec. 23, 2026.'))
# 4 car tax
W=[('Virginia',3.97),('Mississippi',3.42),('Missouri',2.55),('Maine',2.40),('South Carolina',2.33),('Nebraska',2.27),('Massachusetts',2.25),('Nevada',2.12),('Connecticut',2.07),('Kansas',1.93),('New Hampshire',1.80),('Wyoming',1.80),('Colorado',1.79),('Arizona',1.68),('West Virginia',1.66),('Minnesota',1.58),('Kentucky',1.44),('Indiana',1.20),('Montana',1.13),('North Carolina',1.10),('Arkansas',1.02),('Iowa',1.00),('Alabama',.70),('California',.65),('Michigan',.61),('Louisiana',.10)]
assert len(W)==26
tw('TW-20261223-CHT-CARTAX','twtw-cht-yearly-tax-30000-car-by-state-'+D,'Your Yearly Tax on a $30,000 Car, by State','CARS',
H(84,'Your Yearly Tax on a','$30,000 Car, by State')+
fr('<b>26 states tax what your car is worth every year.</b> Some send a bill. Others fold it into your registration.')+
'<div class="cd"><div class="ct">'+''.join(f'<div class="q {"r" if i<3 else ""}"><em>{i+1}</em><span>{s}</span><b>${round(p*300):,}</b></div>' for i,(s,p) in enumerate(W))+'</div></div>'+
pn('$0 a year in 24 states and D.C.','AK, DE, FL, GA, HI, ID, IL, MD, NJ, NM, NY, ND, OH, OK, OR, PA, RI, SD, TN, TX, UT, VT, WA, and WI. Registration fees still apply. Washington leaves out a value-based transit tax near Seattle.')+
fn('A near-new car. Statewide averages, so your city or county bill can differ, and it usually falls as the car ages. Georgia charges its tax once, at purchase. Source: WalletHub\'s 2026 effective vehicle property tax rates (Jan. 29, 2026), multiplied by $30,000. Checked Dec. 23, 2026.'),
'.ct{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(13,1fr);flex:1}.q{display:grid;grid-template-columns:38px 1fr auto;align-items:center;padding:0 24px 0 16px;border-bottom:1px solid #e5e2dc;border-right:1px solid #e5e2dc;font-size:24px;color:#3f4a64;font-weight:500}.q em{font-style:normal;font-size:19px;color:#5b6478}.q b{font-family:Lora,serif;font-size:30px;color:#293352}.q.r{background:#fcf2f3}.q.r b{color:#A51C30}')
# 5 LTC
L=[('No care needed',51.4,36.3),('Under 1 year',11.2,12.4),('1 to 2 years',7.1,8.6),('2 to 5 years',12.8,16.4),('More than 5 years',17.5,26.3)]
def br(l,m,w,k=''):
    g=lambda v,c,t:f'<div style="display:flex;align-items:center;gap:14px;margin:5px 0"><span style="width:92px;font-size:22px;color:#3f4a64">{t}</span><div class="bar" style="width:{v*9.2}px;background:{c}"></div><span class="v" style="font-size:34px;color:{c}">{round(v)}%</span></div>'
    return (k,(f'<span class="k">{l}</span>',g(m,'#293352','Men')+g(w,'#A51C30' if k=='r' else '#3e74b4','Women')))
tw('TW-20261223-CHT-LTCYEARS','twtw-cht-years-of-care-after-65-men-women-'+D,'How Many Years of Care You May Need After 65, Men vs. Women','LONG-TERM CARE',
H(70,'How Many Years of Care','You May Need After 65,','Men vs. Women')+
fr('Share of people turning 65 who will need help with daily living, and for how long. A federal projection, not a forecast for you.')+
T('220px 1fr',None,[br(*x,k='r' if i==4 else '') for i,x in enumerate(L)])+
pn('Most of that care isn\'t bought','Paid care runs past 5 years for only about <b>3% of men and 6% of women.</b> Family covers much of the rest, so decide now who would help and where you\'d live.')+
fn('Need means help with at least 2 daily activities for 90 days or more, or supervision for severe cognitive impairment. People turning 65 in 2021 to 2025. Percentages are rounded. Source: HHS ASPE, Long-Term Services and Supports for Older Americans, Risks and Financing, 2022, Tables 1 and 2. Checked Dec. 23, 2026.'))
# 6 doctor
tw('TW-20261223-CHT-DOCQ4','twtw-cht-4-questions-new-doctor-medicare-'+D,"4 Questions to Ask a New Doctor When You're on Medicare",'MEDICARE',
H(62,'4 Questions to Ask a New Doctor','When You\'re on Medicare')+
fr('Ask the front desk before you book. Each answer changes your bill.')+
N(['<span class="k">Are you taking new Medicare patients?</span><br>A doctor can accept Medicare and still be full. Ask this first.',
'<span class="k">Do you accept assignment?</span><br><b class="bl">Yes:</b> after the $292 deductible in 2027, you usually pay 20% of Medicare\'s price. <b class="rd">No:</b> they can charge up to 15% more. <b class="rd">Opted out:</b> Medicare pays nothing and you owe it all.',
'<span class="k">Are you in my plan\'s network for 2027?</span><br>For Medicare Advantage. Read them the exact plan name on your card, then check it with the plan too.',
'<span class="k">How will you bill this first visit?</span><br>A yearly wellness visit is $0 when the doctor accepts assignment. Extra tests or a new problem at the same visit can bring a bill.'])
+pn('Say this on the phone','&ldquo;Do you accept Medicare <b>assignment for every service,</b> or only some?&rdquo; Some doctors decide claim by claim.')
+fn('The first 12 months on Part B, the $0 visit is called &ldquo;Welcome to Medicare.&rdquo; Medigap can cover some of the 20% and the extra 15%, depending on the plan. Sources: Medicare.gov, provider assignment page; Medicare & You 2027; CMS 2027 Part B fact sheet. Checked Dec. 23, 2026.'))
# 7 trump
tw('TW-20261223-CHT-TRUMPDIV','twtw-cht-trump-accounts-divorced-parents-7-things-'+D,'Trump Accounts for Divorced Parents, 7 Things to Know','FAMILY',
H(69,'Trump Accounts for Divorced','Parents, 7 Things to Know')+
N(['<b>Your child gets one account, not one per house.</b> Only one can hold money at a time.',
'<b>The Treasury may have opened it already.</b> It began opening accounts around October 1, 2026, for eligible children without one.',
'<b>If the Treasury opened it, a guardian or legal custodian claims it.</b> If a parent opened it with Form 4547, that parent runs it.',
'<b>If you both claim it, the first to activate runs it.</b> That parent picks the investments and can name a successor.',
'<b>The $1,000 federal deposit has its own test.</b> It\'s for U.S. citizens born 2025 to 2028, requested by a person who expects to claim the child as a qualifying child. That\'s usually the parent the child lives with more.',
'<b>Both households share one $5,000 yearly limit.</b> Grandparents\' gifts and employer money count toward it too.',
'<b>The money belongs to your child.</b> Neither parent can withdraw it for bills, and withdrawals are mostly closed until the year they turn 18.'])
+pn('Put it in writing','Agree on <b>who claims it, who adds what, and who gets the statements.</b> The federal rules don\'t say how shared custody works.')
+fn('The $1,000 deposit sits outside the $5,000 limit, which rises with inflation after 2027. Sources: 91 FR 61705 (temporary rules, Sept. 30, 2026), 26 CFR 1.530A-1T; IRS Form 4547 instructions; IRS Notice 2025-68. Ask a family-law attorney about your order. Checked Dec. 23, 2026.'),'.rw{padding:5px 20px}')
# 8 joint (rerun)
tw('TW-20261223-RER-JOINT','twtw-rer-jtwros-vs-ten-com-joint-account-'+D,'JTWROS vs. TEN COM, and Who Inherits Your Joint Account','ESTATE',
H(64,'JTWROS vs. TEN COM, and Who','Inherits Your Joint Account')+
fr('Same two owners. When one dies, the letters after their names send the money to different people.')+
'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:16px;flex:0 0 auto">'+''.join(f'<div class="cd fx"><div style="background:#e9ecf3;padding:10px 24px;font-size:17px;font-weight:700;letter-spacing:1.4px;color:#5b6478">SAMPLE STATEMENT</div><div style="padding:16px 24px 18px"><div style="font-size:22px;font-weight:700;color:#293352;line-height:1.3">ROBERT M. HALE<br>LINDA K. HALE</div><div style="display:inline-block;border:4px solid {c};border-radius:50%;padding:4px 26px;margin:12px 0;font-family:Lora,serif;font-weight:700;font-size:44px;color:{c}">{t}</div><div style="font-family:Lora,serif;font-weight:700;font-size:30px;color:{c}">{h}</div><div style="font-size:23px;line-height:1.3;color:#3f4a64;margin-top:4px">{x}</div></div></div>' for t,c,h,x in [('JTWROS','#3e74b4','Linda owns it all','Robert dies. No probate, and his will can\'t change it.'),('TEN COM','#A51C30','His share goes to his estate','Robert dies. His share passes under his will, or state law without one.')])+'</div>'+
T('220px 1fr 250px',['The letters','What they mean','Goes to'],[('',('<span class="k">JTWROS, JT TEN</span>','Joint tenants with right of survivorship','<b class="bl">The other owner</b>')),('',('<span class="k">TEN COM</span>','Tenants in common','<b class="rd">The owner\'s estate</b>')),('',('<span class="k">TEN ENT</span>','Tenants by the entirety, married couples in some states','<b>The spouse</b>')),('hi',('<span class="k">No letters</span>','Your state and account agreement decide. Many bank accounts default to survivorship.','<b>Ask the bank</b>'))])
+pn('The 5-minute check','Ask each bank and brokerage <b>which ownership type is on file,</b> and get the answer in writing.')
+fn('Hypothetical owners. A payable-on-death or transfer-on-death form adds its own rules. Source: Uniform Probate Code 6-212, as adopted by states; state law and account terms control. Checked Dec. 23, 2026.'))
# 9 medigap (rerun)
tw('TW-20261223-RER-MEDIGAP','twtw-rer-what-is-medigap-10-things-2027-'+D,'What Is Medigap? 10 Things to Know Before You Turn 65','MEDICARE',
H(72,'What Is Medigap? 10 Things','to Know Before You Turn 65')+
N(['<b>Original Medicare leaves you bills.</b> In 2027, $1,776 per hospital stay, $292 for Part B, then usually 20%, with no yearly cap.',
'<b>Medigap is private insurance</b> that helps pay those bills.','<b>You need Part A and Part B</b> to buy it.','<b>Medicare pays first.</b> Medigap pays next, by its plan letter.',
'<b>Medicare Advantage is the other path.</b> It replaces how you get Parts A and B, and you can\'t use both.',
'<b>Plans have letters.</b> A Plan G covers the same things at every company. Massachusetts, Minnesota, and Wisconsin have their own plans.',
'<b>So shop the price.</b> In Iowa, Plan G at 65 runs from $1,853 to $3,767 a year.',
'<b>One policy covers one person.</b> Spouses each buy their own.',
'<b>It leaves out</b> prescriptions, and generally dental, vision, hearing aids, and long-term care.',
'<b>Plans C and F are closed</b> to people who turned 65 in 2020 or later.'])
+pn('Your one-time 6 months','It starts when you\'re <b>65 or older and have Part B.</b> Insurers can\'t turn you down for your health. Later, in most states, they can.')
+fn('Hospital deductible applies per benefit period. Some states and situations give more rights after the 6 months. Iowa rates are for a 65-year-old man, Dec. 1, 2026. Sources: Medicare.gov; CMS 2027 costs; Choosing a Medigap Policy; Iowa SHIIP guide. Checked Dec. 23, 2026.'),'.rw{padding:4px 20px}.n{width:36px;height:36px;font-size:20px}')
# 10 will trust (rerun)
tw('TW-20261223-RER-WILLTRUST','twtw-rer-trust-will-or-both-'+D,'Do You Need a Trust, a Will, or Both?','ESTATE',
H(84,'Do You Need a Trust,','a Will, or Both?')+
fr('Find what matters to your family, then see which document does that job.')+
T('330px 1fr 1fr',['If this is you','A will','A revocable trust'],[
('',('<span class="k">You have young children</span>','<b class="bl">Names their guardian.</b> A trust generally can\'t.','<b>Holds their money</b> until the ages you pick.')),
('',('<span class="k">You own a home in another state</span>','Often a <b class="rd">second probate</b> in that state.','<b class="bl">Skips it,</b> if the home is titled in the trust.')),
('',('<span class="k">You want privacy</span>','Becomes a <b class="rd">public court record</b> in probate.','<b class="bl">Usually stays private.</b>')),
('',('<span class="k">You could lose the ability to manage money</span>','<b class="rd">No help.</b> It works only after death.','<b class="bl">Your backup trustee steps in</b> while you\'re alive.')),
('',('<span class="k">You want the simple route</span>','<b class="bl">Less to set up,</b> nothing to retitle.','<b class="rd">More work.</b> Each asset has to be moved into it.')),
('hi',('<span class="k">Most of it is IRAs, 401(k)s, and life insurance</span>','<b>Doesn\'t control them.</b> The beneficiary form does.','<b>Doesn\'t either,</b> unless the form names the trust.'))])
+pn('Why many families have both','The trust holds the big assets. A <b>pour-over will</b> catches what was left out and names the guardian.')
+fn('A revocable trust by itself doesn\'t lower your income taxes or your estate tax. A power of attorney also helps with incapacity. State law varies, so see an estate attorney before you sign. Sources: Uniform Probate Code; Uniform Trust Code; 26 U.S.C. 671 to 677 and 2038. Checked Dec. 23, 2026.'))
# 11 home (rerun)
tw('TW-20261223-RER-STAYHOME','twtw-rer-4-tests-paid-stay-home-kids-'+D,'4 Tests to Be Paid to Stay Home With Your Kids, and Where the Rule Stands','FAMILY',
'<div style="font-size:18px;font-weight:700;letter-spacing:2.4px;color:#A51C30;margin:2px 0 6px">A PROPOSED RULE, NOT LAW</div>'+
H(66,'4 Tests to Be Paid to Stay Home','With Your Kids, and Where','the Rule Stands')+
fr('Under the rule HHS proposed December 22, 2026, a family would have to pass all four.')+
T('42px 1fr 1fr',['','The test','If the answer is no'],[
('',('<div class="n">1</div>','<span class="k">Are you married and living with your child?</span>','<b class="rd">Single and unmarried parents</b> wouldn\'t qualify for this option.')),
('',('<div class="n">2</div>','<span class="k">Does your spouse work 35 or more hours a week?</span>','<b class="rd">A part-time schedule</b> wouldn\'t count.')),
('',('<div class="n">3</div>','<span class="k">Is your income under your state\'s limit?</span>','The federal ceiling is <b>85% of state median income.</b> Many states set theirs lower.')),
('r',('<div class="n" style="background:#A51C30">4</div>','<span class="k">Is the rule final, and has your state opted in?</span>','<b class="rd">Not yet, for anyone.</b> There is nothing to apply for today.'))])
+T('1fr 1fr 1fr',None,[('',('<span class="k">Dec. 22, 2026</span><br>Proposed','<span class="k rd">Feb. 22, 2027</span><br>Public comments due','<span class="k">After that</span><br>A final rule, then each state decides'))],'fx" style="margin-top:14px')
+pn('Already allowed today','The same program can pay a <b>grandparent, aunt, or uncle</b> to watch the kids while the parents work or study, under state rules.')
+fn('The program is the Child Care and Development Fund. The child must be under 13, and other citizenship and asset rules apply. Sources: 91 FR 85112 (proposed rule, Dec. 22, 2026); 45 CFR 98.2 and 98.20. Checked Dec. 23, 2026.'))
# 12 jewelry
rj('RJ-20261223-CHT-JEWELRY','rj-cht-jewelry-christmas-4-steps-insure-'+D,'Got Jewelry for Christmas? 4 Steps to Insure It Before You Wear It Out','Everyday money &middot; Insurance',
H(62,'Got Jewelry for Christmas?','4 Steps to Insure It','Before You Wear It Out')+
'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:14px;flex:0 0 auto">'+''.join(f'<div class="cd fx" style="padding:14px 12px;text-align:center"><div style="font-family:Lora,serif;font-weight:700;font-size:50px;color:{c}">{v}</div><div style="font-size:22px;line-height:1.22;color:#3f4a64">{t}</div></div>' for v,c,t in [('$6,000','#293352','what the stolen ring was worth'),('$1,500','#3e74b4','a common theft limit in a home policy'),('$4,500','#A51C30','what you\'d be out, before the deductible')])+'</div>'+
N(['<span class="k">Find your theft limit</span><br>Look for jewelry under &ldquo;special limits&rdquo; in your home or renters policy. It can cover all your pieces together.',
'<span class="k">Get proof of what it\'s worth</span><br>Save the receipt, take photos, and get an appraisal. Nebraska\'s insurance regulator suggests an independent appraiser.',
'<span class="k">Ask to list the piece on your policy</span><br>It\'s called scheduling. A separate jewelry policy is the other way. Get a price for both.',
'<span class="k">Ask three questions before you pay</span><br>Does it cover losing it, or only theft? Is there a deductible? Does it cover you when you travel?'])
+pn('If it was a surprise gift','Ask the person who gave it to you for the <b>receipt and any grading report</b> while they still have them.')
+fn('Example only. Limits vary by policy; Travelers says some run about $1,500 to $5,000 per item, and others cap all your jewelry together. Sources: Nebraska Department of Insurance; Travelers. Checked Dec. 23, 2026.'))
# 13 apps
rj('RJ-20261223-CHT-PAYAPPS','rj-cht-zelle-venmo-paypal-cash-app-protection-'+D,'Zelle vs. Venmo vs. PayPal vs. Cash App, and Which Protects Your Money','Everyday money &middot; Payment apps',
H(58,'Zelle vs. Venmo vs. PayPal vs.','Cash App, and Which Protects','Your Money')+
T('158px 1fr 1fr 1fr 1fr',['','Zelle','Venmo','PayPal','Cash App'],[
('',('<b>If what you bought never comes</b>','<span class="k rd">No cover</span>','<span class="k bl">Covered</span><br>if it\'s an eligible purchase','<span class="k bl">Covered</span><br>if it\'s an eligible purchase','<span class="k rd">No refund promise</span><br>on payments to people')),
('',('<b>What to pick when you pay</b>','Nothing to pick','A business profile, or tag it as a purchase','Goods and services','Nothing to pick')),
('',('<b>What loses the cover</b>','Any payment you approved','Sending it as a friend','Friends and family','Any payment you approved')),
('',('<b>Time to file</b>','Tell your bank right away','180 days','180 days. If it\'s not as described, 30 after delivery','Report it right away')),
('r',('<b>Sent it to the wrong person</b>','Can\'t be reversed once they\'re enrolled','Can\'t be canceled. Request it back','Cancel only if it\'s unclaimed','Usually can\'t be canceled')),
('',('<b>Instant cash-out fee</b>','None','1.75%, $25 most','1.75%, $25 most','0.5% to 2.5%, $75 most'))])
+pn('The rule that covers all four','Buying from a stranger? Use a <b>credit card,</b> or mark it as a purchase. A seller who asks for &ldquo;friends and family&rdquo; is asking you to drop your protection.')
+fn('Money taken without your permission is different: report it at once, because federal law limits your loss. Some Zelle imposter scams qualify for a refund through your bank. Sources: Zelle, Venmo, PayPal, and Cash App terms and help pages. Checked Dec. 23, 2026.'),'.rw{column-gap:14px;padding:7px 18px;font-size:22px;line-height:1.18}.hd{column-gap:14px;padding:12px 18px;font-size:19px;letter-spacing:.4px;text-transform:none}.rw .k{font-size:25px}')
# 14 wedding
def wb(l,v,t,c,k=''): return (k,(l,f'<div class="bar" style="width:{v*2.45}px;background:{c}"></div>',f'<b style="font-family:Lora,serif;font-size:27px;color:{c if c!="#cdd3df" else "#5b6478"}">{t}</b>'))
B,Nn,R_,G='#3e74b4','#293352','#A51C30','#cdd3df'
rj('RJ-20261223-RER-WEDDING','rj-rer-wedding-cost-divorce-risk-'+D,'What Your Wedding Cost, and the Divorce Risk Linked to It','Everyday money',
H(62,'What Your Wedding Cost, and','the Divorce Risk Linked to It')+
fr('3,151 Americans who had married. <b>A link, not proof.</b> Results account for income, age, education, religion, and children.')+
T('300px 1fr 250px',['Wedding cost, 2026 dollars','','vs. $7,100 to $14,200'],[wb('<b>Under $1,400</b>',64,'36% lower',B,'b'),wb('$1,400 to $7,100',85,'No clear difference',G),wb('$7,100 to $14,200',100,'Comparison point',Nn),wb('$14,200 to $28,400',105,'No clear difference',G),wb('<b>$28,400 or more</b>',132,'32% higher',R_,'r')])
+'<div style="height:14px;flex:0 0 auto"></div>'+
T('300px 1fr 250px',['Guests','','vs. just the couple'],[wb('Just the couple',100,'Comparison point',Nn),wb('1 to 10',83,'No clear difference',G),wb('11 to 50',65,'35% lower',B),wb('51 to 100',52,'48% lower',B),wb('101 to 200',42,'58% lower',B),wb('More than 200',48,'52% lower',B)])
+pn('What to take from it','Nothing here says you have to spend more to start well. <b>Invite the people you love, and skip the loan.</b>')
+fn('The 32% figure is weaker evidence and was strongest among women. Taking a honeymoon was linked to about 13% lower risk, a weaker result. 2014 survey brackets ($1,000, $5,000, $10,000, $20,000) converted to 2026 dollars with the CPI. Source: Francis-Tan and Mialon, Economic Inquiry, 2015. Checked Dec. 23, 2026.'),'.rw .k{font-size:24px}.hd{letter-spacing:.8px}')
# 15 credit
rj('RJ-20261223-CHT-SPOUSECREDIT','rj-cht-spouse-bad-credit-affect-yours-'+D,"Does a Spouse's Bad Credit Score Affect Yours?",'Credit',
H(66,"Does a Spouse's Bad Credit",'Score Affect Yours?')+
hero('No.','You each keep your own credit report and your own score. <b>Getting married doesn\'t combine them.</b>','font-size:120px;color:#3e74b4')+
T('1fr',['4 ways their credit can still reach you'],[
('',('<span class="k">A joint card or loan</span><br>It shows up on both reports. One late payment can hurt you both, whoever forgot it.',)),
('',('<span class="k">A card you\'re an authorized user on</span><br>Its history can land on your report too. If the balance or late payments are hurting you, ask to be removed.',)),
('',('<span class="k">A loan you co-sign</span><br>You owe it if they don\'t pay, and it counts as your debt when you apply for something else.',)),
('r',('<span class="k">A mortgage you apply for together</span><br>The lender looks at both of you. The weaker score can mean a higher rate, or a no.',))])
+pn('Before you apply together','If one income is enough, <b>get a quote in the stronger score\'s name alone.</b> The title is a separate decision. In community property states, some loans still count both spouses\' debts.')
+fn('Debts taken on during marriage can be shared in community property states, even when the score isn\'t. Sources: CFPB, &ldquo;If my spouse has a bad credit score, does it affect my credit score?&rdquo; and joint accounts page; Experian. Checked Dec. 23, 2026.'))
# 16 appraisal
rj('RJ-20261223-CHT-APPRAISAL','rj-cht-appraisal-below-sale-price-'+D,'What Happens if the Appraisal Comes in Below the Sale Price?','Home buying',
H(62,'What Happens if the Appraisal','Comes in Below the Sale Price?')+
fr('Your lender uses the lower number. Here is a <b>$400,000</b> home that appraises at <b>$380,000,</b> with 10% down.')+
T('1fr 210px 210px',['','You planned','Now'],[('',('<span class="k">The lender\'s 90% loan</span>','<span class="v">$360,000</span>','<span class="v">$342,000</span>')),('r',('<span class="k">Cash you bring for the price</span>','<span class="v">$40,000</span>','<span class="v rd" style="font-size:40px">$58,000</span>'))],'fx')
+'<div style="height:14px;flex:0 0 auto"></div>'+
T('42px 1fr',['','Your 4 options for the missing $18,000'],[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(['<span class="k">Ask the seller to lower the price</span><br>The appraisal is your evidence. You can also offer to split the gap.',
'<span class="k">Ask the lender to take another look</span><br>It\'s called a reconsideration of value. Send errors you found and recent nearby sales the appraiser missed.',
'<span class="k">Pay the gap in cash</span><br>You\'d own a home for more than it appraised at, so keep an emergency fund after closing.',
'<span class="k">Walk away</span><br>With an appraisal contingency in the contract, you can usually leave and keep your deposit. Check its deadline.'],1)])
+pn('Do this first','Get your <b>copy of the appraisal</b> and check the square footage, bedrooms, and the sales it was compared with.')
+fn('Example only; assumes the loan stays at 90% of value and leaves out closing costs. The CFPB calls paying more than the appraised value very risky. Sources: CFPB, &ldquo;My appraisal is less than the sale price&rdquo; and reconsideration of value guidance; Fannie Mae loan-to-value rules. Checked Dec. 23, 2026.'))
# 17 closing
rj('RJ-20261223-CHT-CLOSING','rj-cht-negotiate-mortgage-terms-at-closing-'+D,'Can You Still Negotiate Mortgage Terms at Closing?','Home buying',
H(66,'Can You Still Negotiate','Mortgage Terms at Closing?')+
hero('Yes, but','you have the least room that day. <b>The time to push is before you lock the rate,</b> with a competing offer in hand.','font-size:76px')+
T('250px 1fr',['When','What you can still do'],[
('b',('<span class="k">Shopping</span><br>before you commit','<b>Your best shot.</b> Get Loan Estimates from several lenders and ask yours to beat the rate or the lender fees.')),
('',('<span class="k">3 business days before closing</span>','<b>Your Closing Disclosure arrives.</b> Compare it line by line with your Loan Estimate, and question every charge that grew.')),
('',('<span class="k">At the table</span>','<b>Ask about errors and higher fees.</b> A lower rate means new paperwork, but it doesn\'t restart the 3-day wait by itself.'))])
+'<div style="height:14px;flex:0 0 auto"></div>'+
T('250px 1fr',['How much a fee can grow','from your Loan Estimate'],[('',('<span class="v bl">Not at all</span>','The lender\'s own fees and required services you couldn\'t shop for, unless something changed or your rate wasn\'t locked')),('',('<span class="v">10% in total</span>','Recording fees, and services from the lender\'s list')),('',('<span class="v rd">No limit</span>','Prepaid interest, home insurance, and companies you found yourself'))])
+pn('You can say &ldquo;not today&rdquo;','A higher APR, a different loan type, or a new prepayment penalty generally restarts the <b>3-day wait.</b> Until you sign, you don\'t have the loan.')
+fn('Walking away can cost you your deposit, depending on your purchase contract. Small APR changes don\'t restart the wait. Source: CFPB, Regulation Z, 12 CFR 1026.19(e) and (f). Checked Dec. 23, 2026.'))
# 18 IRS interest
i=3000*((1+.08/365)**76-1); print('interest',i)
rj('RJ-20261223-CHT-IRSINTEREST','rj-cht-irs-pay-interest-late-refund-'+D,'Does the IRS Pay Interest on a Late Refund?','Taxes',
H(66,'Does the IRS Pay Interest','on a Late Refund?')+
hero('Yes, at 8%','a year from January 1 to March 31, 2027, up from 7%. <b>But only if your refund takes more than 45 days past the filing deadline.</b>','font-size:70px;color:#3e74b4')+
T('330px 1fr',['Your 2026 return','When the 45 days run out'],[
('',('<span class="k">Any day up to April 15, 2027</span>','<span class="v">May 30, 2027</span><br>The clock starts at the deadline. Filing in February doesn\'t start it sooner.')),
('',('<span class="k">After April 15</span>','<span class="v">45 days after you file</span><br>Interest then counts from the day you filed, or from April 15 if you had an extension.')),
('b',('<span class="k">What it adds up to</span>','<span class="v">About $50</span><br>on a $3,000 refund that arrives June 30, if the 8% rate holds. Interest counts back to April 15.')),
('r',('<span class="k">The catch</span>','<span class="v rd">It\'s taxable</span><br>The refund isn\'t income, but the interest is. Report it on your next return.'))])
+pn('Don\'t ask for it','The IRS adds the interest <b>by itself.</b> A text or email about &ldquo;refund interest&rdquo; with a link to click is a scam.')
+fn('The rate resets every quarter and compounds daily. The return has to be complete enough to process. Sources: IRS news release IR-2026-144; Publication 17; 26 U.S.C. 6611 and 6621. Checked Dec. 23, 2026.'))
# 19 hobby
rj('RJ-20261223-CHT-HOBBYLOSS','rj-cht-deduct-loss-hobby-collection-'+D,'Can You Deduct a Loss on a Hobby or Collection?','Taxes',
H(66,'Can You Deduct a Loss on','a Hobby or Collection?')+
hero('Usually no.','The IRS taxes your gains, but <b>it doesn\'t share your losses</b> on things you owned for fun.','font-size:76px;color:#A51C30')+
T('1fr 150px 1fr',['What you had','Deduct it?','Why'],[
('',('<span class="k">A collection you enjoyed</span><br>cards, coins, dolls, guitars','<span class="v rd">No</span>','It\'s personal property, the same as your couch or your car.')),
('',('<span class="k">A hobby that cost more than it made</span>','<span class="v rd">No</span>','You can subtract what sold items cost you, but not other expenses.')),
('b',('<span class="k">Collectibles held as an investment</span>','<span class="v bl">Yes</span>','A capital loss, if your records show you bought to make a profit.')),
('b',('<span class="k">A real business that lost money</span>','<span class="v bl">Yes</span>','With books and a plan to profit, losses go on Schedule C.'))])
+'<div style="height:14px;flex:0 0 auto"></div>'+
T('1fr 1fr',None,[('',('<span class="k">Bought for $2,000, sold for $1,400</span><br>The $600 loss does nothing for you.','<span class="k">Bought for $1,400, sold for $2,000</span><br>The $600 gain is taxed.'))],'fx')
+pn('Before you sell online','<b>Find what you paid.</b> A 1099-K shows only your sales. Your receipts prove there wasn\'t a profit.')
+fn('Collectibles held over a year can be taxed at up to 28%. Capital losses offset gains, then up to $3,000 of other income a year ($1,500 if married filing separately). A loss on one personal item can\'t offset a gain on another. Sources: IRS Topic 409; Publication 529 (Dec. 2026); Publication 544; IRS losses FAQ. Checked Dec. 23, 2026.'))
# 20 state refund
rj('RJ-20261223-CHT-STATEREFUND','rj-cht-state-tax-refund-taxable-federal-'+D,'Is a State Income Tax Refund Taxable on Your Federal Return?','Taxes',
H(60,'Is a State Income Tax Refund','Taxable on Your Federal Return?')+
hero('Only if','you itemized the year before, and <b>deducting that state tax lowered your federal bill.</b>','font-size:84px')+
T('1fr 230px',['How you filed your 2025 federal return','Your 2025 state refund is'],[
('b',('<span class="k">You took the standard deduction</span><br>No deduction for state tax, so nothing to pay back.','<span class="v bl">Not taxable</span>')),
('b',('<span class="k">You itemized, and deducted sales tax</span><br>You never deducted the income tax you got back.','<span class="v bl">Not taxable</span>')),
('r',('<span class="k">You itemized, and deducted state income tax</span><br>The refund returns money you already wrote off.','<span class="v rd">Taxable,</span> all or part')),
('',('<span class="k">You itemized, and were over the state tax cap</span><br>Part of what you paid never got deducted.','<span class="v">Often less,</span> maybe $0'))])
+'<div style="height:14px;flex:0 0 auto"></div>'+
T('1fr 230px',['Example: single, under 65, $2,000 state refund',''],[('',('Itemized $17,000 in 2025. The standard deduction was $15,750.','<span class="v">$1,250</span> more')),('hi',('<b>Taxable on the 2026 return</b> (the smaller of the two numbers)','<span class="v" style="font-size:38px">$1,250</span>'))],'fx')
+pn('When the 1099-G shows up','<b>The form doesn\'t mean you owe tax.</b> Pull out last year\'s return first and look for a Schedule A.')
+fn('For state refunds you got in 2026, reported on the return you file in 2027. Sources: IRS 1099-G FAQ; Publication 525, Worksheet 2; Topic 503. Checked Dec. 23, 2026.'))
import json; json.dump(OUT,open('out.json','w'))
