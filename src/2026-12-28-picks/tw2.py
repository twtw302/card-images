exec(open('base.py').read())
# TAX8
q=lambda i,a,b_,d,tag,red,k='':(k,(f'<div class="n" style="background:{BL if k=="b" else NV}">{i}</div>',f'<b style="font-family:Lora,serif;font-size:27px">{a}</b><br><span style="font-size:21px">{b_}</span>',f'<div style="text-align:right"><b class="v" style="font-size:33px">{d}</b><br>'+(chip(tag,RD,'#FAF9F7',16) if red else f'<span style="font-size:17px;font-weight:600;color:#5b6478">{tag}</span>')+'</div>'))
g='42px 1fr 190px'
tw(P+'TAX8','twtw-rer-8-tax-changes-2026-over-55-'+D,'8 Tax Changes in 2026 for Filers Over 55','TAXES',
H(78,'8 Tax Changes in 2026','for Filers Over 55')+fr("They're on the return you file this spring. <b class=\"rd\">Red</b> tags mark the ones that end.")+
cd(sec('These depend on your age','',NV,'#FAF9F7')+rows(g,[
q(1,'Senior deduction','For each person 65+. Shrinks over $75,000 ($150,000 joint).','$6,000','Ends after 2028',1,'b'),
q(2,'Bigger 401(k) limit at 60 to 63','$24,500 plus $11,250. At 50 to 59 or 64+, the extra is $8,000.','$35,750','401(k) total',0,'b'),
q(3,'Catch-ups that must be Roth','If your 2025 wages from that job topped $150,000.','$150,000','Pay line',0,'b')])+
sec('These are for every filer','',NV,'#FAF9F7')+rows(g,[
q(4,'Standard deduction','$16,100 if single. Up $700 joint and $350 single.','$32,200','Joint',0),
q(5,'State and local tax cap','Was $10,000 in 2024. Shrinks over $505,000 of income.','$40,400','Ends after 2029',1),
q(6,'Car loan interest','New U.S.-built cars. Shrinks over $100,000 ($200,000 joint).','$10,000','Ends after 2028',1),
q(7,'Tips and overtime','Tips to $25,000. Overtime to $12,500, or $25,000 joint.','$25,000','Ends after 2028',1),
q(8,'Charity without itemizing','Cash gifts made in 2026. $1,000 if single.','$2,000','Joint',0)]))+
pn("What didn't change",'<b>Social Security is taxed the same way it was.</b> The $6,000 deduction is what Congress passed instead.')+
fn("The senior deduction is on top of the extra standard deduction for being 65 ($2,050 single, $1,650 per married spouse). Tips and overtime deductions shrink over $150,000 of income ($300,000 joint). Numbers 1, 5, 6, and 7 started with 2025 returns. Gifts to donor-advised funds don't count for number 8. Sources: IRS Rev. Proc. 2025-32 and Notice 2025-67; 26 U.S.C. 151(d)(5)(C), 163(h)(4), 164(b)(7), 170(p). Checked Dec. 28, 2026."),'.rw{padding:4px 22px;line-height:1.22}.pn{padding:11px 24px 12px;margin-top:12px}.pn .x{font-size:25px}.fn{font-size:14px;margin:8px 4px 5px}')
# ST13
ST='''Alabama|p|$6,000 at 65+
Alaska|n|No income tax
Arizona|t|Taxed like wages
Arkansas|p|$6,000 from 59½
California|t|Taxed like wages
Colorado|p|$24,000 at 65+
Connecticut|p|Full, income limit
Delaware|p|$12,500 at 60+
Florida|n|No income tax
Georgia|p|$65,000 at 65+
Hawaii|p|Job pensions only
Idaho|t|Taxed like wages
Illinois|n|Not taxed
Indiana|t|Taxed like wages
Iowa|n|Not taxed at 55+
Kansas|t|Taxed like wages
Kentucky|p|Up to $31,110
Louisiana|p|$12,000 at 65+
Maine|p|Capped, less Soc. Sec.
Maryland|p|65+, 401(k) not IRA
Massachusetts|t|Taxed like wages
Michigan|p|Full, with a cap
Minnesota|t|Taxed like wages
Mississippi|n|Not taxed if retired
Missouri|p|$6,000, income limit
Montana|t|Taxed like wages
Nebraska|t|Taxed like wages
Nevada|n|No income tax
New Hampshire|n|No income tax
New Jersey|p|62+, under $150,000
New Mexico|t|Taxed like wages
New York|p|$20,000 at 59½+
North Carolina|t|Taxed like wages
North Dakota|t|Taxed like wages
Ohio|p|Up to $200 credit
Oklahoma|p|$10,000 per person
Oregon|p|Low-income credit
Pennsylvania|n|Not taxed if retired
Rhode Island|p|$50,000, not IRAs
South Carolina|p|$10,000 at 65+
South Dakota|n|No income tax
Tennessee|n|No income tax
Texas|n|No income tax
Utah|t|Taxed like wages
Vermont|t|Taxed like wages
Virginia|t|Taxed like wages
Washington|n|No income tax
West Virginia|t|Taxed like wages
Wisconsin|p|$24,000 at 67+
Wyoming|n|No income tax'''
ST=[l.split('|') for l in ST.split('\n')];n=lambda k:sum(s[1]==k for s in ST);assert len(ST)==50 and (n('n'),n('p'),n('t'))==(13,21,16),(n('n'),n('p'),n('t'))
CO={'n':('#5b95d8','#a9ccf5'),'p':('#aab2c8','#d5d9e4'),'t':('#c02540','#f0a9b4')}
sr=lambda q:'<div style="flex:1">'+''.join(f'<div style="display:grid;grid-template-columns:20px 200px 1fr;align-items:center;height:28.4px;border-top:1px solid rgba(255,255,255,.09);font-size:20px"><i style="width:15px;height:15px;border-radius:4px;background:{CO[k][0]}"></i><b style="color:#FAF9F7">{a}</b><span style="color:{CO[k][1]}">{t}</span></div>' for a,k,t in q)+'</div>'
lg=lambda k,t:f'<span style="display:inline-flex;align-items:center;gap:10px;background:rgba(255,255,255,.09);border-radius:12px;padding:8px 18px;font-size:21px;font-weight:600;color:#FAF9F7"><i style="width:18px;height:18px;border-radius:5px;background:{CO[k][0]}"></i><b style="font-family:Lora,serif;font-size:29px">{n(k)}</b>{t}</span>'
VC='.container{background:radial-gradient(circle at 80% 12%,#2f3a66,transparent 620px),linear-gradient(180deg,#252e52,#171c33)}.top-bar{background:none;border-bottom:1px solid rgba(255,255,255,.14)}.footer-text{color:#FAF9F7}.footer-disclaimer{color:#9aa2b5}.footer::before{background:rgba(255,255,255,.25)}.fn{color:#aab2c8;font-size:14px;margin:10px 2px 4px}.fr{color:#c9cfdf;font-size:22px;margin-bottom:10px}.fr b{color:#FAF9F7}.headline{color:#FAF9F7!important}'
tw(P+'ST13','twtw-rer-13-states-dont-tax-ira-401k-'+D,"13 States That Don't Tax Your IRA and 401(k) Withdrawals",'TAXES',
f'<h1 class="headline" style="font-family:Lora,serif;font-weight:700;letter-spacing:-1.4px;margin:0 0 10px"><span class="hl" style="line-height:1"><span style="font-size:124px">13</span> <span style="font-size:62px">States That Don\'t Tax Your</span></span><span class="hl" style="font-size:62px;line-height:1.1">IRA and 401(k) Withdrawals</span></h1>'+
fr('Find your state. <b>21 more give a break with a limit,</b> like an age or an amount.')+
f'<div style="display:flex;gap:14px;margin-bottom:12px">{lg("n","Not taxed")}{lg("p","Partly taxed")}{lg("t","Taxed like wages")}</div>'+
'<div style="display:flex;gap:26px">'+sr(ST[:25])+sr(ST[25:])+'</div>'+
fn("Per person unless noted. Mississippi and Pennsylvania tax early withdrawals. Hawaii's, Maryland's, and Rhode Island's breaks skip IRAs, and Rhode Island has an income limit. Colorado and Georgia give smaller breaks earlier. Montana, New Mexico, Utah, Virginia, and West Virginia give older people a break on any income, so they're marked taxed. Louisiana's amount rises with inflation. Maine shows its 2025 rule. Social Security is a separate list. For tax year 2026, from state revenue departments. Checked Dec. 28, 2026."),VC)
# ACC9
def ar(t,c,last=0):
    f='#293352' if c=='#FCB315' else '#FAF9F7'
    return f'<div style="flex:1;background:{c};color:{f};font-size:20px;font-weight:700;line-height:1.14;display:flex;align-items:center;padding:0 10px 0 24px;clip-path:polygon(0 0,calc(100% - 16px) 0,100% 50%,calc(100% - 16px) 100%,0 100%,16px 50%);margin-right:-8px">{t}</div>'
Y='#FCB315'
def ac(nm,a,b_,c_,e,hi=0): return f'<div style="flex:1;display:grid;grid-template-columns:168px 1fr 188px;column-gap:14px;align-items:stretch;min-height:0;{"background:#e3ecf5;border-radius:12px;" if hi else ""}padding:3px 0"><b style="font-family:Lora,serif;font-size:27px;color:{NV};align-self:center;padding-left:6px">{nm}</b><div style="display:flex">{ar(*a)}{ar(*b_)}{ar(*c_)}</div><span style="font-size:19px;line-height:1.2;color:#3f4a64;align-self:center">{e}</span></div>'
hh=f'<div style="display:grid;grid-template-columns:168px 1fr 188px;column-gap:14px;font-size:17px;font-weight:700;color:#5b6478;padding-bottom:4px"><span></span><div style="display:flex">'+''.join(f'<span style="flex:1;padding-left:24px">{x}</span>' for x in('Going in','While it grows','Coming out'))+'</div><span>If you take it early</span></div>'
tw(P+'ACC9','twtw-rer-9-accounts-taxed-in-and-out-'+D,'How 9 Accounts Get Taxed Going In and Coming Out','TAXES',
H(74,'How 9 Accounts Get Taxed','Going In and Coming Out')+fr(f'<b class="bl">Blue</b> means no tax. <b class="rd">Red</b> means you pay tax. <b>Yellow</b> means it depends.')+
'<div style="flex:1;display:flex;flex-direction:column;min-height:0">'+hh+
ac('401(k)',('Before tax',BL),('Not taxed yet',BL),('Taxed as income',RD),'<b>10% + tax</b> before 59½')+
ac('Roth 401(k)',('After tax',RD),('Not taxed',BL),('Tax-free',BL),'<b>10% + tax</b> on the growth')+
ac('IRA',('Before tax, if you qualify',Y),('Not taxed yet',BL),('Taxed as income',RD),'<b>10% + tax</b> before 59½')+
ac('Roth IRA',('After tax',RD),('Not taxed',BL),('Tax-free',BL),'<b>10% + tax</b> on the growth')+
ac('Spousal IRA',('Same as the IRA you pick',Y),('Same as the IRA you pick',BL),('Same as the IRA you pick',Y),'Same as the IRA you pick')+
ac('HSA',('Before tax',BL),('Not taxed',BL),('Tax-free for medical bills',BL),'<b>20% + tax</b> if not medical',1)+
ac('529 plan',('After tax',RD),('Not taxed',BL),('Tax-free for school',BL),'<b>10% + tax</b> on the growth')+
ac('Trump Acct.',('Depends who puts it in',Y),('Not taxed yet',BL),('Partly taxed',Y),'<b>Locked</b> until the year they turn 18')+
ac('Brokerage',('After tax',RD),('Dividends taxed yearly',RD),('Growth taxed when you sell',RD),'<b>No penalty</b> at any age')+'</div>'+
pn('The only row with no tax at any step','<b>The HSA, when you spend it on medical bills.</b> After 65, the 20% penalty ends, and other spending is taxed as income.')+
fn("Roth money is tax-free after 59½ and five years, and Roth IRA deposits come out anytime. The 10% has exceptions, like leaving your job in or after the year you turn 55 (401(k) only). In a Trump Account, family deposits come back tax-free, and employer money, the government's $1,000, and growth are taxed. Many states let you deduct 529 deposits. Sources: IRS Publications 590-A, 590-B, 969, and 970; Notice 2025-68. Checked Dec. 28, 2026."),'.pn{padding:11px 24px 12px;margin-top:12px}.pn .x{font-size:24px}.fn{font-size:13.5px;margin:7px 4px 4px}.fr{margin-bottom:8px}')
# DIV
g='205px 1fr 1fr'
d=lambda a,b_,c_,k='':(k,(f'<b>{a}</b>',b_,c_))
tw(P+'DIV','twtw-rer-divorced-spousal-vs-survivor-'+D,'Divorced Spousal vs. Survivor Benefits','SOCIAL SECURITY',
H(82,'Divorced Spousal vs.','Survivor Benefits')+fr('You need a marriage that lasted <b>10 years or more</b> for either one. After that, the rules change when your ex dies.')+
cd(hd(g,['','Your ex is alive','Your ex has died'],20)+rows(g,[
d('Earliest age',v('62','Your ex has to be 62, too',40),v('60','50 if you\'re disabled',40)),
d('The most it pays',v('$1,300 a month','Half of your ex\'s $2,600',32),v('$2,600 a month','All of your ex\'s $2,600',32,'bl'),'b'),
d('If you start early',v('$845 a month','At 62',32),v('$1,859 a month','At 60',32)),
d('If you remarry','<b class="rd">You usually lose it</b>','<b class="bl">At 60 or later, you keep it.</b> Before 60, you usually lose it'),
d("If your ex hasn't filed",'<b>You can still claim</b> once you\'ve been divorced 2 years','Doesn\'t matter'),
d('If you wait past full age','It doesn\'t grow','It doesn\'t grow'),
d('Your own check','You get the higher amount','<b>You can take this first,</b> then switch to your own at 70')]))+
pn("Will it cut your ex's check?","<b>No.</b> And it doesn't change what a new husband or wife can get, either.")+
fn("Example: your ex's full benefit is $2,600 a month, and your full retirement age is 67. If your ex claimed early, the survivor amount can be lower. You have to be unmarried to claim on a living ex. Source: Social Security Administration, retirement and survivor benefit rules. Checked Dec. 28, 2026."),'.rw{padding:7px 22px}.hd{padding:11px 22px;letter-spacing:0;text-transform:none}')
# CHILD
g='1fr 1fr'
x=lambda a,b_:('',(f'<span style="font-size:24px">{a}</span>',f'<span style="font-size:24px">{b_}</span>'))
tw(P+'CHILD','twtw-rer-why-one-child-bank-account-overrides-will-'+D,'Why Putting One Child on Your Bank Account Overrides Your Will','ESTATE',
H(78,'Why Putting One Child','on Your Bank Account','Overrides Your Will')+fr('You wanted help with the bills. <b>The bank sees a second owner.</b>')+
f'<div class="cd"><div style="display:grid;grid-template-columns:1fr 1fr;font-family:Lora,serif;font-size:28px;font-weight:700;color:#FAF9F7"><div style="background:{NV};padding:12px 22px">What you wanted</div><div style="background:{RD};padding:12px 22px">What a joint account does</div></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;border-top:1px solid #e5e2dc;font-size:24px;line-height:1.26;color:#3f4a64"><div style="padding:8px 22px;display:flex;align-items:center">{a}</div><div style="padding:8px 22px;background:#fcf2f3;display:flex;align-items:center"><span>{b_}</span></div></div>' for a,b_ in [
('Help paying the bills','Your child <b class="rd">owns it with you</b> and can spend it today'),
('The money split among all your kids','<b class="rd">All of it goes to that one child</b> when you die'),
('Your will in charge','<b class="rd">The will never touches</b> this account'),
('Something simple','Your child\'s <b class="rd">debts or divorce</b> can reach the money')])+'</div>'+
'<div class="cd fx" style="margin-top:14px">'+sec('Do this instead','','#e3ecf5',BL)+rows('250px 1fr',[('',('<b class="bl" style="font-size:25px">While you\'re alive</b>','<b>A durable power of attorney.</b> Your child can pay the bills, and the money stays yours.')),('',('<b class="bl" style="font-size:25px">When you die</b>','<b>A payable-on-death form at the bank.</b> You can name all your kids in equal shares, with no probate.'))])+'</div>'+
pn('Already added a child?','<b>Call the bank and ask if they\'re an owner or a signer.</b> A signer can pay bills but doesn\'t inherit.')+
fn("This is for a joint account with survivorship rights, which is the usual kind. State law and the bank's form decide. Medicaid usually counts the whole account as yours. Sources: Consumer Financial Protection Bureau; FDIC. Checked Dec. 28, 2026."),'.rw{padding:9px 22px;font-size:23px}.fn{font-size:14px;margin:8px 4px 6px}')
# MCAID
g='235px 190px 1fr'
m=lambda a,b_,c_,d_,k='':(k,(f'<b>{a}</b>',f'<span style="color:#5b6478">{b_}</span>',f'<b class="v {"rd" if k=="r" else ""}" style="font-size:30px">{c_}</b><br>{d_}'))
tw(P+'MCAID','twtw-rer-medicaid-2026-vs-2027-adults-'+D,'Medicaid in 2026 vs. 2027, and What Changes for Adults 19 to 64','MEDICAID',
H(68,'Medicaid in 2026 vs. 2027,','and What Changes for','Adults 19 to 64')+fr('For adults who got Medicaid when their state expanded it. <b>Medicare and people 65 or older aren\'t affected.</b>')+
cd(hd(g,['','2026','2027'],20)+rows(g,[
m('Monthly hours','No rule','80 hours','Work, job training, volunteering, or a mix. Half-time school counts, too'),
m('Or a paycheck','No rule','$580 a month','That\'s 80 hours at $7.25'),
m('New applicants','No rule','1 to 3 months','Of hours from before you apply. Your state picks'),
m('When they check','Once a year','Every 6 months','For most people, plus when you apply'),
m('If they can\'t confirm it','No rule','30 days to answer','After you get a notice. Then coverage can end','r'),
('b',('<b>Who doesn\'t have to</b>','<span style="color:#5b6478">No rule</span>','Parents of a child 13 or younger, caregivers for a disabled person, people with a serious health problem or disability, pregnant women, veterans rated totally disabled, and others'))]))+
pn('Open the mail from your state','<b>States can wait until July to end coverage over the hours. Ask if yours is.</b> If you lose it, you can reapply, but you\'ll need the hours or an exemption.')+
fn("The rule covers states that expanded Medicaid or run a similar program, and most had to start January 1, 2027. Nebraska started May 1, 2026. A state that gets a delay has until December 31, 2028. Source: CMS rule CMS-2454-IFC, June 3, 2026. Checked Dec. 28, 2026."),'.rw{padding:6px 22px;font-size:21px}.hd{padding:9px 22px;letter-spacing:0;text-transform:none}.fr{font-size:22px}.fn{font-size:14px;margin:8px 4px 6px}.pn .x{font-size:24px}')
# SP
A_='''1945 97,200 540 65.1M
1946 96,000 519 57.8M
1947 94,800 499 51.4M
1948 93,600 481 44.8M
1949 92,400 465 38.6M
1950 91,200 449 33.0M
1951 90,000 433 28.5M
1952 88,800 418 24.9M
1953 87,600 404 22.0M
1954 86,400 389 19.3M
1955 85,200 375 17.1M
1956 84,000 360 15.5M
1957 82,800 346 14.2M
1958 81,600 332 12.9M
1959 80,400 319 11.7M
1960 79,200 306 10.8M
1961 78,000 293 9.93M
1962 76,800 280 9.15M
1963 75,600 267 8.45M
1964 74,400 254 7.77M
1965 73,200 242 7.20M
1966 72,000 230 6.70M
1967 70,800 218 6.22M
1968 69,600 206 5.75M
1969 68,400 195 5.35M
1970 67,200 185 4.96M
1971 66,000 175 4.56M
1972 64,800 165 4.18M
1973 63,600 156 3.86M
1974 62,400 147 3.55M
1975 61,200 139 3.16M
1976 60,000 132 2.76M
1977 58,800 125 2.45M
1978 57,600 119 2.18M
1979 56,400 113 1.89M
1980 55,200 108 1.64M
1981 54,000 103 1.44M
1982 52,800 99 1.26M
1983 51,600 95 1.09M
1984 50,400 91 948K
1985 49,200 87 827K
1986 48,000 84 723K
1987 46,800 80 640K
1988 45,600 77 567K
1989 44,400 73 500K
1990 43,200 70 446K'''
A_=[l.split() for l in A_.split('\n')]
for y,p_,_,_ in A_: assert int(p_.replace(',',''))==(2026-int(y))*1200,y
gs='84px 116px 104px 1fr'
def col(q): return '<div class="cd" style="flex:1 1 0">'+f'<div style="display:grid;grid-template-columns:{gs};background:{NV};color:#FAF9F7;font-size:15px;font-weight:700;line-height:1.2;padding:8px 16px;align-items:end"><span>Born</span><span style="text-align:right">Put in</span><span style="text-align:right">In 2025 dollars</span><span style="text-align:right">Worth at the end of 2025</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{gs};align-items:center;padding:0 16px;border-top:1px solid #eeece7;line-height:1.05;font-size:19px;color:#3f4a64;{"background:#fcf2f3" if 1954<=int(y)<=1957 else "background:#e3ecf5" if 1977<=int(y)<=1979 else ""}"><b style="color:{NV};font-size:20px">{y}</b><span style="text-align:right">${p_}</span><span style="text-align:right">${r_}K</span><b style="text-align:right;font-family:Lora,serif;font-size:21px;line-height:1.05;color:{NV}">{'$'+w}</b></div>' for y,p_,r_,w in q)+'</div>'
tw(P+'SP','twtw-rer-100-month-sp500-year-born-'+D,'What If Someone Had Put $100 a Month in the S&P 500 for You the Year You Were Born?','INVESTING',
H(62,'What If Someone Had Put','$100 a Month in the S&amp;P 500','for You the Year You Were Born?')+'<p class="fr" style="margin-bottom:10px"><b class="rd">A backtest, not a forecast. Past results do not predict future results.</b></p>'+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+col(A_[:23])+col(A_[23:])+'</div>'+
pn('When you were born still mattered','<b>Mid-1950s births did the worst after inflation,</b> about 6.9% a year. Late-1970s births did the best, about 8.5%.')+
fn("$100 added at the start of every month from January of the birth year through December 2025, at S&P 500 returns with dividends, with no fees or taxes. Each year's return is spread evenly over its 12 months. Sources: Aswath Damodaran, NYU Stern, annual returns through 2025; BLS CPI-U. Checked Dec. 28, 2026."),'.pn{padding:9px 24px 11px;margin-top:11px}.pn .x{font-size:23px}.fn{font-size:14px;margin:8px 4px 5px}')
# RMD (new)
g='1fr 150px 1fr'
yn=lambda t,c:chip(t,c,'#FAF9F7',19)
tw(S+'RMD','twtw-slt-first-rmd-april-1-2027-'+D,'Who Must Take a First RMD by April 1, 2027 (and the Catch)','RETIREMENT',
H(66,'Who Must Take a First RMD by','April 1, 2027 (and the Catch)')+
hero('Born in 1953',"<b>You turned 73 in 2026.</b> If you haven't taken money out for 2026 yet, April 1 is your last day.",'font-size:58px')+
cd(hd(g,['What you have','Due April 1?',''])+rows(g,[
('',('<b>A traditional, SEP, or SIMPLE IRA</b>',yn('Yes',RD),'Add up all your IRAs. You can take it from one.')),
('',('<b>A 401(k) from an old job</b>',yn('Yes',RD),'Each 401(k) needs its own withdrawal.')),
('',('<b>A 401(k) where you still work</b>',yn('Usually no',BL),'Most plans let you wait until you retire, unless you own over 5% of the company.')),
('',('<b>A Roth IRA or Roth 401(k)</b>',yn('No',BL),'Not while you\'re alive.'))])+
sec('The catch, with $500,000 in an IRA','',NV,'#FAF9F7')+rows('1fr 240px 190px',[
('',('<b>Your first one,</b> for 2026','By April 1, 2027',v('$18,868','',31))),
('',('<b>Your second one,</b> for 2027','By December 31, 2027',v('$19,608','',31))),
('hi',('<b>Both count as 2027 income</b>','',f'<b class="v rd" style="font-size:36px">$38,476</b>'))]))+
pn('Why it matters','<b>Two in one year can make more of your Social Security taxable,</b> and it can raise your Medicare premium in 2029.')+
fn("If you're past 73 and retired in 2026, that job's 401(k) has the same April 1 deadline. The example uses a $500,000 balance at the end of both 2025 and 2026, and the IRS Uniform Lifetime Table (26.5 at 73, 25.5 at 74). A spouse more than 10 years younger who is your only beneficiary changes the number. Miss it, and the penalty is 25% of what you didn't take, or 10% if you fix it in time. Sources: IRS Publication 590-B; IRS RMD FAQs. Checked Dec. 28, 2026."),'.rw{padding:7px 22px;font-size:21px}.pn .x{font-size:25px}.fn{font-size:14px;margin:8px 4px 6px}')
# KID (new)
g='245px 1fr 185px'
k_=lambda a,yy,c,b_,d_,cl='':(cl,(f'<b class="k" style="font-size:31px">{a}</b>',yn(yy,c)+f'<div style="margin-top:5px;font-size:22px">{b_}</div>',v(d_,'credit',40)))
tw(S+'KID','twtw-slt-claim-a-kid-18-21-24-'+D,'Can You Still Claim a Kid at 18, 21, or 24 on 2026 Taxes?','FAMILY',
H(74,'Can You Still Claim a Kid','at 18, 21, or 24','on 2026 Taxes?')+fr('Go by how old they were on <b>December 31, 2026.</b>')+
cd(hd(g,['Your kid\'s age','Can you claim them?','Worth up to'])+rows(g,[
k_('16 or younger','Yes',BL,'They lived with you more than half the year.','$2,200'),
k_('17 or 18','Yes',BL,'Same test. The bigger credit stops the year they turn 17.','$500'),
k_('19 to 23,<br>in school','Yes, if full-time',BL,'For any part of 5 months in 2026. Living at college counts as living with you.','$500','b'),
k_('24 or older,<br>or not in school','Only if they made little',RD,'Under $5,300 for the year, and you paid more than half of their costs.','$500'),
k_('Any age,<br>disabled','Yes',BL,'Same test as 17 or 18, but no age limit if they\'re permanently and totally disabled.','$500')]))+
pn('If your kid files a return, too','<b>They need to check the box that says someone can claim them.</b> If they don\'t, the IRS can reject yours.')+
fn("Your kid can't have paid more than half of their own costs, and usually can't file jointly with a spouse. The $2,200 needs a Social Security number that's good for work. Credits shrink above $200,000 of income, or $400,000 joint. Divorced parents have extra rules. Sources: IRS Publication 501; Schedule 8812 instructions; Rev. Proc. 2025-32. Checked Dec. 28, 2026."),'.rw{padding:8px 22px}.fn{font-size:14px;margin:8px 4px 6px}.pn .x{font-size:25px}')
# SNAP (new)
g='42px 1fr 1fr'
s=lambda i,a,b_:('',(f'<div class="n">{i}</div>',f'<b style="font-size:22px">{a}</b>',f'<span style="font-size:20px">{b_}</span>'))
tw(S+'SNAP','twtw-slt-snap-work-rule-exempt-after-55-'+D,"Who Is Exempt From SNAP's Work Rule After 55 (and How to Prove It)",'SNAP',
H(70,"Who Is Exempt From SNAP's",'Work Rule After 55','(and How to Prove It)')+fr('From 55 to 64, you now need <b>80 hours a month</b> of work, training, or volunteering to keep SNAP past 3 months. Unless one of these is you.')+
cd(hd(g,['','You\'re exempt if you','Proof that can work'])+rows(g,[
s(1,'Have a health problem that keeps you from working','A disability award letter, or a note from a doctor, nurse, or social worker'),
s(2,'Live with a child under 14 on your SNAP case','Your case file, a birth certificate, or a school record'),
s(3,'Take care of someone who can\'t care for themselves','A note from their doctor'),
s(4,'Work 30 hours a week, or earn at least $217.50 a week','Pay stubs, or a letter from your boss'),
s(5,'Get unemployment, or have applied','Your award letter or application'),
s(6,'Are in a drug or alcohol treatment program','A letter from the program'),
s(7,'Are in school or training at least half-time','A letter from the school'),
s(8,'Are a member of a tribe, or an Urban Indian','A tribal ID card or Indian Health Service papers')]))+
pn('No longer on the list','<b>Being a veteran or being homeless doesn\'t exempt you by itself anymore.</b> At 65, the rule stops for good.')+
fn("Without the hours or an exemption, you get 3 months of SNAP in 3 years. Your state decides what proof it takes, and a few areas with high unemployment are waived. Sources: USDA work requirement page and time limit Q&A, June 11, 2026; 7 CFR 273.7 and 273.24; Public Law 119-21. Checked Dec. 28, 2026."),'.rw{padding:5px 22px;line-height:1.22}.fr{font-size:22px;margin-bottom:10px}.fn{font-size:14px;margin:8px 4px 6px}.pn .x{font-size:24px}')
json.dump(OUT,open('out_tw2.json','w'),indent=1)
