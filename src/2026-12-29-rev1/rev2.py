src=open('rev.py').read(); exec(src[:src.index('# 2 LOOP')])
import re
stp=lambda cols,rs,st='':cd(rows(cols,rs),st)
# 11 W12
W=[('12 to 10','months out',['<b>Set a budget</b> and pick a last day.','<b>Price health coverage</b> for any gap.','<b>Check your Medicare dates now.</b> If you have an HSA, find out when deposits have to stop.']),
('9 to 7','months out',['<b>Compare Social Security start dates,</b> and pension choices that keep paying your spouse.','<b>Subtract your steady income from your bills.</b> Decide how much cash you want for what\'s left.']),
('6 to 4','months out',['<b>Live on the budget</b> for a month.','<b>Check your debt, will, beneficiaries,</b> and power of attorney.']),
('Last 3','months',['<b>Confirm your bonus date</b> and when each benefit starts.','<b>Set up withdrawals</b> and tax withholding.'])]
tw(P+'W12','twtw-rer-retiring-next-12-months-start-here-'+D,'Retiring in the Next 12 Months? Start Here','RETIREMENT',
H(80,'Retiring in the Next','12 Months? Start Here')+fr('Count back from <b>your own last day.</b>')+
cd(''.join(f'<div class="rw" style="grid-template-columns:196px 1fr;padding:9px 22px;flex:{len(c)+.3} 1 auto"><div style="border-right:3px solid {LB};padding-right:10px;align-self:stretch;display:flex;flex-direction:column;justify-content:center">{LF(a,36)}<span style="font-size:20px;color:#5b6478;font-weight:600">{b_}</span></div><div style="font-size:23px;line-height:1.27">'+''.join(f'<div style="padding:4px 0 4px 22px;position:relative"><span style="position:absolute;left:0;color:{BL};font-weight:700">&bull;</span>{x}</div>' for x in c)+'</div></div>' for a,b_,c in W))+
pn('Paying extra for Medicare?','<b>If retiring cuts your income, ask Social Security about Form SSA-44.</b> It can lower a surcharge based on your income two years ago.')+
fn("Turning 65, losing your job's coverage, and retiring can be three different dates. If your employer has fewer than 20 workers, you may need Medicare at 65 even while you work. Part A can reach back up to six months, so HSA deposits may need to stop early, your employer's included. You can apply for Social Security up to four months before you want it to start. Sources: Medicare.gov; SSA; IRS Publication 969. Checked Dec. 29, 2026."),FNC)
# 12 TAX8
def grp(t,n,rs): return sec(t,n,NV,'#FAF9F7')+rows('1fr 210px',[('',(f'<b style="font-family:Lora,serif;font-size:27px">{a}</b><br><span style="font-size:21px">{b_}</span>',f'<div style="text-align:right">{LF(c,36)}'+(f'<br><span style="font-size:18px;font-weight:600;color:#5b6478">{e}</span>' if e else '')+'</div>')) for a,b_,c,e in rs])
tw(P+'TAX8','twtw-rer-check-before-you-file-2026-return-'+D,'What to Check Before You File Your 2026 Tax Return','TAXES',
H(76,'What to Check Before You','File Your 2026 Tax Return')+fr('For the return you file in <b>early 2027.</b>')+
cd(grp('If you take the standard deduction','Most people do',[
('Standard deduction','$32,200 for a couple filing together. More if you\'re 65.','$16,100','if single'),
('Cash gifts to charity, new for 2026','$2,000 for a couple. Keep your receipts.','$1,000','if single')])+
grp('If you itemize','',[('State and local taxes','The cap shrinks above $505,000 of income.','$40,400','at most')])+
grp('Either way, check these','All three end after 2028',[
('You were 65 or older in 2026','For each person. Shrinks above $75,000, or $150,000 joint.','$6,000','each'),
('You paid interest on a new car loan','For a new car put together in the U.S. Shrinks above $100,000, or $200,000 joint.','$10,000','at most'),
('You earned tips or overtime','Tips up to $25,000. For overtime, only the extra half, up to $12,500, or $25,000 joint.','$25,000','at most')]))+
pn("What didn't change",'<b>The rule for taxing Social Security is the same.</b> The $6,000 deduction can still lower the tax you owe.')+
fn("Federal rules for tax year 2026. Married couples have to file together for the $6,000, tips, and overtime deductions. Tips and overtime shrink above $150,000 of income, or $300,000 joint. The car loan has to be from after 2024, for personal use. Gifts to donor-advised funds don't count. Sources: IRS Rev. Proc. 2025-32; 26 U.S.C. 151(d)(5)(C), 163(h)(4), 164(b)(7), 170(p), 224, 225. Checked Dec. 29, 2026."),FNC+'.rw{padding:5px 22px;line-height:1.22}.pn{padding:11px 24px 13px;margin-top:12px}')
# 13 ST13
tile=lambda s:f'<div style="background:{BL};color:#FAF9F7;border-radius:10px;font-family:Lora,serif;font-weight:700;font-size:29px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.08">{s}</div>'
tw(P+'ST13','twtw-rer-13-states-dont-tax-ira-401k-'+D,"13 States That Don't Tax Your IRA and 401(k) Withdrawals",'TAXES',
H(74,"13 States That Don't Tax",'Your IRA and 401(k)','Withdrawals')+fr('This is <b>state income tax</b> for 2026. Federal tax can still apply.')+
cd(f'<div style="padding:12px 22px 8px;display:flex;align-items:center;gap:18px;flex:0 0 auto">{LF("9",76,BL)}<span style="font-size:26px;line-height:1.25;color:#3f4a64"><b style="color:{NV}">leave them alone at any age.</b><br>They don\'t tax this kind of income.</span></div><div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:4px 22px 18px">'+''.join(tile(s) for s in ['Alaska','Florida','Nevada','New Hampshire','South Dakota','Tennessee','Texas','Washington','Wyoming'])+'</div>','margin-bottom:14px')+
cd(f'<div style="padding:12px 22px 8px;display:flex;align-items:center;gap:18px;flex:0 0 auto">{LF("4",76,NV)}<span style="font-size:26px;line-height:1.25;color:#3f4a64"><b style="color:{NV}">tax paychecks, but not retirement.</b><br>Each one has its own rule.</span></div>'+rows('210px 1fr',[
('',(LF('Illinois',30),'Generally leaves out all of it from your IRA or 401(k).')),
('',(LF('Iowa',30),'From age 55, or if you\'re disabled.')),
('',(LF('Mississippi',30),'Once you\'re retired. Early withdrawals can be taxed.')),
('',(LF('Pennsylvania',30),'IRAs from 59½. 401(k)s once you retire under the plan. Early withdrawals can be taxed.'))]))+
pn('Before you move for this','<b>Look at property and sales taxes, too.</b> They can cost you more than the income tax you\'d save.')+
fn("For traditional IRA and 401(k) withdrawals. Many other states give a partial break. Washington taxes some large capital gains, and a new tax on income above $1 million starts in 2028. Sources: state revenue departments, including Illinois, Iowa, Mississippi, and Pennsylvania. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px;font-size:23px}')
# 14 ACC9
def two(t,sub,segs,tax,txt,c):
    return f'<div class="cd" style="flex:1;margin-bottom:14px"><div style="background:{NV};color:#FAF9F7;padding:9px 22px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-family:Lora,serif;font-size:31px">{t}</b><span style="font-size:20px;font-weight:600">You take out $4,000</span></div><div style="padding:14px 22px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:9px"><div style="display:flex;height:62px;border-radius:10px;overflow:hidden;gap:3px">{segs}</div><div style="display:flex;align-items:center;gap:20px">{LF(tax,60,c)}<span style="font-size:24px;line-height:1.27;color:#3f4a64">{txt}</span></div></div></div>'
sg=lambda w,c,t:f'<div style="width:{w}%;background:{c};color:#FAF9F7;font-size:22px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.1">{t}</div>'
tw(P+'ACC9','twtw-rer-two-roth-accounts-early-money-'+D,'Need Money Early? Your Two Roth Accounts Work Differently','ROTH',
H(72,'Need Money Early?','Your Two Roth Accounts','Work Differently')+fr('Say you\'re <b>45.</b> You put $30,000 in, and it grew to <b>$40,000.</b>')+
two('Roth IRA','',sg(100,LB,'$4,000 of what you put in'),'$0','<b style="color:#293352">is taxed.</b> What you put in comes out first, so all $4,000 is your own money.',BL)+
two('Roth 401(k)','',sg(75,LB,'$3,000 of what you put in')+sg(25,RD,'$1,000<br>of growth'),'$1,000','<b style="color:#293352">is taxed as income.</b> A quarter of the account is growth, so a quarter of what you take out is, too.',RD)+
f'<div style="flex:0 0 auto;background:#efece7;border-left:5px solid {NV};border-radius:12px;padding:12px 22px;font-size:24px;line-height:1.3;color:#3f4a64"><b style="color:{NV}">That $1,000 could also cost $100 more</b> in early withdrawal tax, unless you have an exception.</div>'+
pn('Before you take anything out','<b>Look up how much you\'ve put into your Roth IRA,</b> and what you\'ve already taken out. Your balance won\'t tell you.')+
fn("An example of a withdrawal before 59½ that doesn't meet the rules for a tax-free payout, with no rollovers, conversions, or earlier withdrawals. Your 401(k) plan has to allow it, and many don't while you still work there. Sources: IRS Publication 590-B; IRS, designated Roth accounts. Checked Dec. 29, 2026."),FNC)
# 15 DIV
g='1fr'
def dv(t,c,a1,m1,a2,m2,bl): return f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;padding:11px 22px"><b style="font-family:Lora,serif;font-size:31px">{t}</b></div><div style="padding:12px 22px;border-bottom:1px solid #e5e2dc;display:grid;grid-template-columns:1fr 1fr;gap:10px"><div><span style="font-size:21px;color:#3f4a64">{a1}</span><br>{LF(m1,45,c)}</div><div><span style="font-size:21px;color:#3f4a64">{a2}</span><br>{LF(m2,45,c)}</div></div>'+''.join(f'<div style="flex:1;border-top:1px solid #e5e2dc;padding:8px 22px;display:flex;align-items:center;font-size:23px;line-height:1.27;color:#3f4a64"><span>{x}</span></div>' for x in bl)+'</div>'
tw(P+'DIV','twtw-rer-social-security-when-your-ex-dies-'+D,'What Changes for Social Security When Your Ex Dies?','SOCIAL SECURITY',
H(68,'What Changes for Social','Security When Your Ex Dies?')+fr('Say you were married <b>10 years or more,</b> and your ex\'s full benefit was <b>$2,600.</b>')+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+dv('While your ex is alive',NV,'At 62','$845','At 67','$1,300',[
'<b style="color:#293352">Up to half</b> of your ex\'s full benefit.','<b style="color:#293352">You generally have to be unmarried.</b>','<b style="color:#293352">Your ex hasn\'t filed?</b> You can still claim once they\'re 62 and you\'ve been divorced 2 years.'])+
dv('After your ex dies',BL,'At 60','$1,859','At 67','$2,600',[
'<b style="color:#293352">Up to all</b> of what your ex got.','<b style="color:#293352">Remarrying at 60 or later</b> generally doesn\'t cost you this one.','<b style="color:#293352">You can start at 50</b> if you\'re disabled.'])+'</div>'+
warm('If you have your own benefit, too','After your ex dies, you may be able to <b>take one first and switch to the other later.</b> Ask Social Security to compare both orders.')+
pn('Will it cut your ex\'s check?','<b>No.</b> And it doesn\'t change what a new husband or wife can get, either.')+
fn("The example assumes your full retirement age is 67 for both benefits, no benefit of your own, and an ex who started at full retirement age. If your ex started early or waited, the survivor amount changes. A surviving ex caring for your ex's child under 16 can qualify under other rules. Source: Social Security Administration. Checked Dec. 29, 2026."),FNC+'.pn{padding:11px 24px 13px;margin-top:12px}')
# 16 CHILD
g='300px 1fr 1fr'
yn2=lambda t,c,x:chip(t,c,'#FAF9F7',21)+f'<div style="font-size:21px;line-height:1.25;margin-top:6px">{x}</div>'
tw(P+'CHILD','twtw-rer-added-one-child-pay-bills-who-gets-money-'+D,'You Added One Child to Help Pay Bills. Who Gets the Money?','ESTATE',
H(74,'You Added One Child','to Help Pay Bills.','Who Gets the Money?')+fr('Ask your bank <b>which role your child has.</b> The answer is on the form you signed.')+
cd(f'<div class="hd" style="grid-template-columns:{g};font-size:20px;letter-spacing:.4px;text-transform:none"><span>Your child is</span><span>Can they use it now?</span><span>And when you die?</span></div>'+rows(g,[
('',(LF('An authorized signer',29).replace('white-space:nowrap;',''),yn2('Yes, for your bills',BL,'It\'s still your money.'),yn2('No',BL,'Signing alone gives them no right to it.'))),
('r',(LF('A joint owner with survivorship',29).replace('white-space:nowrap;',''),yn2('Yes',RD,'They can generally take it out today.'),yn2('Usually all of it',RD,'Even if your will says to split it.'))),
('',(LF('A payable-on-death beneficiary',29).replace('white-space:nowrap;',''),yn2('No',BL,'Being named gives them no access.'),yn2('Yes, their share',BL,'You can name all your kids.')))]))+
f'<div class="cd fx" style="margin-top:14px">'+sec('Want help now and an equal split later?')+rows('46px 1fr',[('',('<div class="n">1</div>','<b>A durable financial power of attorney</b> lets one child pay the bills while you\'re alive. It ends when you die.')),('',('<div class="n">2</div>','<b>A payable-on-death form</b> at the bank can name every child, in equal shares.'))])+'</div>'+
pn('Two questions for the bank','<b>Who can take money out today? And who gets the balance when I die?</b>')+
fn("Some joint accounts don't have survivorship rights, and then your share can go through your estate. The bank's form and your state's law decide. Sources: Consumer Financial Protection Bureau; FDIC. Checked Dec. 29, 2026."),FNC+'.rw{padding:10px 22px;font-size:23px}')
# 17 KID
g='250px 1fr'
tw(S+'KID','twtw-slt-claim-a-kid-18-21-24-'+D,'Can You Still Claim a Kid at 18, 21, or 24 on 2026 Taxes?','FAMILY',
H(74,'Can You Still Claim a Kid','at 18, 21, or 24','on 2026 Taxes?')+fr('Start with their age on <b>December 31, 2026.</b>')+
cd(sec('Try this first','',NV,'#FAF9F7')+rows(g,[
('',(LF('18 or younger',32),chip('Usually yes',BL,'#FAF9F7',21)+'<div style="margin-top:6px">School doesn\'t matter.</div>')),
('',(LF('19 to 23',32),chip('Yes, if a full-time student',BL,'#FAF9F7',21)+'<div style="margin-top:6px">For some part of 5 months in 2026.</div>')),
('',(LF('Any age',32),chip('Yes, if disabled',BL,'#FAF9F7',21)+'<div style="margin-top:6px">Permanently and totally.</div>'))])+
f'<div style="background:#e3ecf5;padding:11px 22px;font-size:23px;line-height:1.28;color:#3f4a64;border-top:1px solid #e5e2dc"><b style="color:{NV}">For all three:</b> they lived with you more than half the year, and <b style="color:{BL}">they</b> didn\'t pay more than half of their own costs.</div>'+
sec('24 or older, or didn\'t fit above?','',NV,'#FAF9F7')+rows('1fr 1fr',[('',(chip('They made under $5,300',RD,'#FAF9F7',21)+'<div style="margin-top:6px">Before taxes, in all of 2026.</div>',chip('You paid over half',RD,'#FAF9F7',21)+'<div style="margin-top:6px">Of what it cost to support them.</div>'))])+
f'<div style="background:#fcf2f3;padding:9px 22px;font-size:22px;color:#3f4a64;border-top:1px solid #e5e2dc"><b style="color:{NV}">You need both,</b> and nobody else can claim them under the first test.</div>')+
f'<div style="flex:0 0 auto;display:flex;gap:16px;margin-top:14px"><div class="cd" style="flex:1;padding:10px 22px;display:block">{LF("$2,200",42)}<span style="font-size:21px;color:#3f4a64"> &nbsp;credit, under 17</span></div><div class="cd" style="flex:1;padding:10px 22px;display:block">{LF("$500",42)}<span style="font-size:21px;color:#3f4a64"> &nbsp;credit, 17 and up</span></div></div>'+
pn('If your kid files a return, too','<b>They need to check the box that says someone can claim them.</b> If they don\'t, the IRS can reject yours.')+
fn("Credits are the most you can get. They shrink above $200,000 of income, or $400,000 joint. Living at college counts as living with you. They usually can't file jointly with a spouse. The $2,200 needs a Social Security number that's good for work. Divorced parents have extra rules. Sources: IRS Publication 501; Schedule 8812 instructions; Rev. Proc. 2025-32. Checked Dec. 29, 2026."),FNC+'.rw{padding:7px 22px;font-size:22px}.pn{padding:10px 24px 12px;margin-top:12px}.pn .x{font-size:24px}')
# 18 MCAID
tw(P+'MCAID','twtw-rer-medicaid-work-rules-30-day-deadline-'+D,'Medicaid Work Rules and Your 30-Day Deadline','MEDICAID',
H(78,'Medicaid Work Rules','and Your 30-Day Deadline')+fr('For some adults <b>19 to 64</b> who got Medicaid when their state expanded it. It isn\'t for Medicare or people 65 and older.')+
f'<div class="hero" style="padding:14px 26px;gap:24px"><div style="text-align:center">{LF("30",104,RD)}<div style="font-size:23px;font-weight:700;color:{RD};margin-top:-2px">days</div></div><div class="w" style="font-size:26px"><b>To answer, once you get a notice</b> that your state can\'t confirm you meet the rule. If you\'re covered now, you stay covered while you answer.</div></div>'+
cd(sec('1. First, ask if you\'re exempt','',NV,'#FAF9F7')+f'<div style="flex:1.1;display:grid;grid-template-columns:1fr 1fr;column-gap:22px;align-items:center;padding:8px 22px;font-size:23px;line-height:1.25;color:#3f4a64">'+''.join(f'<div style="padding-left:22px;position:relative"><span style="position:absolute;left:0;color:{BL};font-weight:700">&bull;</span>{x}</div>' for x in ['Pregnant','A serious health problem or disability','Caring for a child 13 or younger','Caring for someone who\'s disabled'])+'</div>'+
sec('2. If not, any one of these counts','For a month your state picks',NV,'#FAF9F7')+rows('200px 1fr',[
('',(LF('80 hours',33),'A month of work, job training, or volunteering, or a mix.')),
('',(LF('$580',33),'Earned in a month. That\'s 80 hours at $7.25.')),
('',(LF('School',33),'At least half-time.'))])+
sec('3. Answer the notice','',NV,'#FAF9F7')+f'<div style="flex:.8;display:flex;align-items:center;padding:9px 22px;font-size:23px;line-height:1.27;color:#3f4a64"><span><b style="color:{NV}">Even if your state has put off enforcing it.</b> Keep a copy of what you sent and the date.</span></div>')+
pn('Do this today','<b>Make sure your state has the right address.</b> The 30 days usually start 5 days after the date on the letter.')+
fn("Other exemptions apply. The federal start is January 1, 2027, and Nebraska started May 1, 2026. States can choose to hold off on denying or ending coverage through June 30, 2027, but not all will. New applicants show one to three months before they apply. Sources: CMS rule CMS-2454-IFC and letter SMD 26-006. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px;font-size:23px}.pn{padding:11px 24px 13px;margin-top:12px}.fr{font-size:23px}')
# 19 SP
o2=open('../2026-12-28-picks/tw2.py').read(); a=o2.index("A_='''"); b=o2.index("tw(P+'SP'"); exec(o2[a:b].replace('>Put in<','>Total put in<').replace('In 2025 dollars','Deposits in 2025 dollars').replace('>Born<','>Year<').replace('1954<=int(y)<=1957','1955<=int(y)<=1958').replace('1977<=int(y)<=1979','1978<=int(y)<=1980'))
tw(P+'SP','twtw-rer-100-month-since-birth-year-'+D,"What If You'd Invested $100 a Month Since Your Birth Year?",'INVESTING',
H(66,"What If You'd Invested $100",'a Month Since Your Birth Year?')+'<p class="fr" style="margin-bottom:10px">$100 <b>every month,</b> from January of that year through December 2025. <b class="rd">A backtest, not a forecast.</b></p>'+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+col(A_[:23])+col(A_[23:])+'</div>'+
pn('When you were born still mattered','<b>People born in the mid-1950s did the worst after inflation,</b> about 6.9% a year. Those born in the late 1970s did the best, about 8.5%.')+
fn("At S&P 500 returns with dividends reinvested, with no fees or taxes. Each year's return is spread evenly over its 12 months. The S&P 500 as we know it began in 1957, and earlier years use older index data. You couldn't buy a fund like this for much of that time. Past results do not predict future results. Sources: Aswath Damodaran, NYU Stern; BLS CPI-U. Checked Dec. 29, 2026."),'.pn{padding:9px 24px 11px;margin-top:11px}.pn .x{font-size:23px}.fn{font-size:14px;margin:8px 4px 5px}.fr{font-size:23px}')
# 20 SNAP
g='42px 1fr 1fr'
s=lambda i,a,b_:('',(f'<div class="n">{i}</div>',f'<b style="font-size:23px">{a}</b>',f'<span style="font-size:22px">{b_}</span>'))
tw(S+'SNAP','twtw-slt-snap-work-rule-exempt-after-55-'+D,"Who Is Exempt From SNAP's Work Rule After 55 (and How to Prove It)",'SNAP',
H(70,"Who Is Exempt From SNAP's",'Work Rule After 55','(and How to Prove It)')+
f'<div class="hero" style="padding:12px 26px;gap:22px;margin-bottom:12px"><div style="text-align:center">{LF("3",84,RD)}<div style="font-size:20px;font-weight:700;color:{RD};margin-top:-4px">months</div></div><div class="w" style="font-size:24px"><b>That\'s all you get in 3 years</b> from 55 to 64, unless you\'re exempt or have <b>80 hours a month</b> of work, training, or volunteering.</div></div>'+
cd(hd(g,['','You\'re exempt if you','Proof that may help'],17)+rows(g,[
s(1,'Can\'t work because of your health','A disability letter, or a note from a doctor, nurse, or social worker'),
s(2,'Have a child under 14 in your SNAP household','Your case file may already show it'),
s(3,'Work 30 hours a week, or earn at least $217.50 a week','Pay stubs, or a letter from your boss'),
s(4,'Take care of someone who can\'t care for themselves','A note from their doctor')])+
sec('Also exempt')+f'<div style="flex:0 0 auto;padding:10px 22px 12px;font-size:22px;line-height:1.32;color:#3f4a64">If you\'re pregnant, in school or training at least half-time, in a drug or alcohol treatment program, or meeting the rules for unemployment. Members of a tribe, Urban Indians, and California Indians are, too.</div>')+
pn('No longer on the list','<b>Being a veteran or being homeless doesn\'t exempt you by itself anymore.</b> At 65, the limit stops.')+
fn("Your state decides what proof it takes, and a few areas with high unemployment are waived. From 60 to 64, you don't have to register for work, but the three-month limit still applies. Sources: Public Law 119-21; 7 U.S.C. 2015(o); 7 CFR 273.7 and 273.24; USDA time limit Q&A, June 11, 2026. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px;line-height:1.24}.pn{padding:11px 24px 13px;margin-top:12px}')
# 1 EBIKE
XB='''Alabama|None|16|Under 16|All ages
Alaska|14*|14*|None|None
Arizona|None|None|None|None
Arkansas|None|16|None|Under 21
California|None|16|Under 18|All ages
Colorado|None|16|None|Under 18
Connecticut|None|16|All ages|All ages
Delaware|None|16|Under 18|All ages
Florida|None|None|Under 16|Under 16
Georgia|None|15|Under 16|All ages
Hawaii|None*|16*|Under 18|Under 18
Idaho|None|None|None|None
Illinois|15|16|None|None
Indiana|None|15|None|Under 18
Iowa|None|16|None|None
Kansas|None|16|None|None
Kentucky|None|None|None|None
Louisiana|None|12|Under 12|All ages
Maine|None*|16|Under 16|Under 16
Maryland|None|16|Under 16|Under 16
Massachusetts|None|16|Under 17|All ages
Michigan|None|14|None|Under 18
Minnesota|15|15|None|None
Mississippi|None|16|None|None
Missouri|None|16|None|None
Montana|None|None|None|None
Nebraska|None|None|None|None
Nevada|None|None|None|None
New Hampshire|None|16|Under 16|Under 18
New Jersey|15*|15*|All ages|All ages
New Mexico|None|16|Under 18|Under 18
New York|16|16*|Under 14|All ages
North Carolina|None|None|Under 16|Under 18
North Dakota|None|None|None|Under 18
Ohio|None|16|None|All ages
Oklahoma|None|16|None|None
Oregon|14*|16|Under 16|Under 16
Pennsylvania|16|16*|Under 12|Under 12
Rhode Island|16|16|Under 21|Under 21
South Carolina|None|None|None|None
South Dakota|None|16|None|Under 18
Tennessee|None|16|Under 16|All ages
Texas|None|15|None|None
Utah|8*|16|Under 21|Under 21
Vermont|None|16|None|None
Virginia|None|14*|None|All ages
Washington|None|16|None|None
West Virginia|None|None|Under 15|Under 15
Wisconsin|None|16|None|None
Wyoming|None|None|None|None'''
XB=[l.split('|') for l in XB.split('\n')];assert len(XB)==50

Y={}
for st,sl,fa,h1,h3 in XB:
    a1=a2=sl;a3=fa
    if st=='Hawaii':a1,a2,a3='None','16*','16*'
    if st=='Maine':a1,a2='None','16'
    if st=='Oregon':a1,a2='14','16'
    if st=='Alaska':a1=a2=a3='*';h1=h3='None'
    if st=='Utah':a1=a2='8*';a3='16*'
    if st in('Kentucky','Montana','South Carolina','Massachusetts','Pennsylvania'):a3='n/a';h3='n/a'
    if st=='New Jersey':a3='15*'
    if st=='New York':h1='Under 14*'
    if st=='South Dakota':h3='Under 18*'
    Y[st]=(a1,a2,a3,h1,h3)
print('C1 none',sum(v[0]=='None' for v in Y.values()),'C2 none',sum(v[1]=='None' for v in Y.values()),'C3 16',sum(v[2].startswith('16') for v in Y.values()),'C3 none',sum(v[2]=='None' for v in Y.values()))
gs2='166px 1fr 1fr 1fr 10px 1fr 1fr'
def cc(t):
    t=t.replace('Under ','').replace('All ages','All').replace('None','No')
    c=RD if t=='No' else '#8a8f9c' if t=='n/a' else NV
    return f'<span style="text-align:center;color:{c};font-weight:{500 if t in("No","n/a") else 700}">{t}</span>'
def ecol(q): return '<div class="cd" style="flex:1 1 0">'+f'<div style="display:grid;grid-template-columns:{gs2};background:{NV};color:#FAF9F7;font-size:17px;font-weight:700;line-height:1.2;padding:7px 12px 1px"><span></span><span style="grid-column:span 3;text-align:center">Youngest age</span><span></span><span style="grid-column:span 2;text-align:center">Helmet under</span></div><div style="display:grid;grid-template-columns:{gs2};background:{NV};color:#c9cfdf;font-size:16px;font-weight:600;padding:0 12px 6px"><span>Class</span><span style="text-align:center">1</span><span style="text-align:center">2</span><span style="text-align:center">3</span><span></span><span style="text-align:center">1, 2</span><span style="text-align:center">3</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{gs2};align-items:center;padding:0 12px;border-top:1px solid #eeece7;font-size:20px;line-height:1.05;white-space:nowrap"><b style="color:{NV};font-size:20px;letter-spacing:-0.4px">{x}</b>'+cc(v[0])+cc(v[1])+cc(v[2])+'<span></span>'+cc(v[3])+cc(v[4])+'</div>' for x,v in q)+'</div>'
yl=list(Y.items())
ck=lambda n,a,b_:f'<div style="flex:1;background:#e9ecf3;border-radius:10px;padding:7px 12px;font-size:18.5px;line-height:1.22;color:#3f4a64"><b style="color:{NV}">Class {n}, {a}</b><br>{b_}</div>'
tw('TW-20261228-CHT-EBIKE','twtw-cht-e-bike-laws-every-state-2027-'+D,'E-Bike Laws in Every State for 2027, and How Old Your Kid Has to Be','FAMILY',
H(56,'E-Bike Laws in Every State for 2027,','and How Old Your Kid Has to Be')+
f'<div style="display:flex;gap:10px;margin:2px 0 9px;flex:0 0 auto">{ck(1,"pedal assist","Helps only when you pedal, up to 20 mph")}{ck(2,"throttle","Can go without pedaling, up to 20 mph")}{ck(3,"fast pedal assist","Helps only when you pedal, up to 28 mph")}</div>'+
'<div style="flex:1;display:flex;gap:14px;min-height:0">'+ecol(yl[:25])+ecol(yl[25:])+'</div>'+
pn('Before you buy','<b>Look for the class on the label.</b> Two bikes can look the same and have different rules. ERs treated about 59,200 e-bike injuries in 2024, up from 26,800 in 2022, all ages.')+
fn("<b>No</b> means no state rule. <b>n/a</b> means the state has no Class 3. *Alaska has no e-bike law, so a license can apply. Hawaii: under 16 needs an adult right there. New Jersey: its own categories; you need a license and registration, plus insurance for Class 2 and 3 types. New York: Class 3 tops out at 25 mph and is legal only in New York City; 14 is for passengers. South Dakota: every Class 3 passenger, too. Utah: under 14 needs a parent; from May 5, 2027, ages 8 to 15 can ride any class with an adult or a safety certificate. Virginia: younger with an adult. For public roads. Cities can add rules. Sources: state laws in effect January 1, 2027; CPSC, April 2026. Checked Dec. 29, 2026."),'.pn{padding:9px 24px 10px;margin-top:9px}.pn .x{font-size:21.5px}.fn{font-size:13.3px;line-height:1.27;margin:6px 4px 4px}.hl{letter-spacing:-1.4px}')
json.dump(OUT,open('out2.json','w'),indent=1)
