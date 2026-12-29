exec(open('base.py').read())
R_='style="text-align:right"'
# LOOP
bar=lambda segs:'<div style="display:flex;height:50px;border-radius:9px;overflow:hidden;background:#eef0f5;margin:8px 0 8px">'+''.join(f'<div style="width:{w}%;background:{c};color:#FAF9F7;font-size:23px;font-weight:700;display:flex;align-items:center;padding-left:{12 if t else 0}px">{t}</div>' for w,c,t in segs)+'</div>'
top=lambda a,b_:f'<div style="display:flex;justify-content:space-between;align-items:baseline"><b class="v" style="font-family:Lora,serif;font-size:36px;color:{NV}">{a}</b><span style="font-size:17px;font-weight:700;color:#5b6478">2027 MAX&nbsp; <b style="font-family:Lora,serif;font-size:50px;color:{NV}">{b_}</b></span></div>'
tx=lambda x:f'<div style="font-size:23px;line-height:1.3;color:#3f4a64">{x}</div>'
gA='1fr 220px 220px'
tw(P+'LOOP','twtw-rer-401k-loophole-75000-roth-'+D,'The 401(k) Loophole That Lets High Earners Put Up to $75,000 a Year Into a Roth','ROTH',
H(68,'The 401(k) Loophole That','Lets High Earners Put Up to','$75,000 a Year Into a Roth')+fr("It's called the <b>mega backdoor Roth.</b> A Roth IRA has an income limit. This doesn't.")+
cd('<div style="padding:16px 28px 14px">'+top('Roth IRA','$7,500')+bar([(10,NV,'')])+tx('<b class="rd">Closed</b> once your income tops $260,000 married or $173,000 single.')+'</div><div style="padding:14px 28px 16px;border-top:1px solid #e5e2dc">'+top('Your 401(k)','$75,000')+bar([(34,NV,'$25,500'),(66,'#4E84C4','$49,500')])+'<div style="display:grid;grid-template-columns:34% 66%;font-size:22px;line-height:1.25;color:#3f4a64"><span><b>Your regular 401(k),</b><br>as Roth</span><span><b class="bl">After-tax money,</b> then<br>converted to Roth</span></div></div>'+
hd(gA,['Your age in 2027','Extra you can add','Total'])+rows(gA,[('',('50 to 59, or 64 and older',v('$8,500'),v('$83,500'))),('b',('60 to 63',v('$11,750'),v('$86,750')))]),'')+
warm('Your plan has to allow both','<b>After-tax contributions,</b> and <b>a Roth conversion</b> while you still work there. Many plans don\'t. Ask your benefits line.')+
pn('Married, and both plans allow it?','<b>That\'s up to $150,000 a year for the two of you,</b> before catch-ups.')+
fn("The Roth IRA limit is $8,600 at 50 or older. A match or other employer money counts toward the $75,000. Convert soon after each deposit, because growth before then is taxed. Source: IRS Notice 2026-66, 2027 limits under sections 402(g), 414(v), and 415(c). Checked Dec. 28, 2026."),'.rw{padding:5px 28px;font-size:23px}.hd{padding:9px 28px}.pn{padding:11px 24px 13px;margin-top:12px}.pn .x{font-size:25px}.fn{font-size:14px;margin:8px 4px 6px}.warmx{}')
# LEND
g='1fr 190px 190px 200px'
tw(P+'LEND','twtw-rer-lend-your-child-mortgage-'+D,'How to Lend Your Child a Mortgage for Less Than the Bank Charges','FAMILY',
H(68,'How to Lend Your Child','a Mortgage for Less Than','the Bank Charges')+fr('Same $400,000, 30-year loan. <b>Only the lender changes.</b>')+
cd(hd(g,['','The bank','You','Your child saves'])+rows(g,[
('',('<b>Interest rate</b>',v('7.21%','',34),v('5.23%','',34,'bl'),v('1.98 points','',28))),
('',('<b>Monthly payment</b>',v('$2,718','',34),v('$2,204','',34,'bl'),v('$514 a month','',28))),
('',('<b>Interest over 30 years</b>',v('$578,000','',34),v('$393,000','',34,'bl'),v('$185,000','',28))),
('b',('<b>Who gets the interest</b>',v('The bank','',28),v('You do','',28,'bl'),''))]))+
'<div class="cd fx" style="margin-top:14px">'+sec('How to make it a real loan')+rows('42px 1fr',[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(['<b>Sign a note</b> with a set payment schedule.','<b>Charge at least the IRS rate</b> for the month you make the loan.','<b>Record it against the house,</b> so your child can deduct the interest.','<b>Report the interest</b> you get as income.'],1)])+'</div>'+
pn('The catch','<b>Your money is tied up for years,</b> and any payment you forgive counts as a gift.')+
fn("An example, principal and interest only. Bank: Freddie Mac 30-year average, Dec. 24, 2026. You: the IRS long-term rate for loans over 9 years made in January 2027, with monthly compounding (Rev. Rul. 2027-2). It changes every month. Also 26 U.S.C. 7872 and IRS Publication 936. Checked Dec. 28, 2026."),'.rw{padding:6px 24px;font-size:22px}.pn{padding:11px 24px 13px;margin-top:12px}.pn .x{font-size:25px}.fn{font-size:14px;margin:8px 4px 6px}')
# YEAR
c2=lambda h_,sub,big,bt,rs,c:f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;padding:11px 22px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-family:Lora,serif;font-size:29px">{h_}</b><span style="font-size:15px;font-weight:600">{sub}</span></div><div style="padding:12px 22px 12px"><b style="font-family:Lora,serif;font-size:58px;line-height:1.05;color:{NV}">{big}</b><div style="margin-top:10px;font-size:21px;line-height:1.28;color:#3f4a64">{bt}</div></div>'+''.join(f'<div style="flex:1;border-top:1px solid #e5e2dc;padding:9px 22px;display:flex;flex-direction:column;justify-content:center"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:20px;font-weight:700;color:{NV}">{a}</span><b style="font-family:Lora,serif;font-size:27px;color:{NV}">{b_}</b></div><div style="font-size:20px;line-height:1.26;color:#3f4a64">{d}</div></div>' for a,b_,d in rs)+'</div>'
tw(P+'YEAR','twtw-rer-year-of-work-vs-year-retired-'+D,'How to Weigh a Year of Work Against a Year Retired','RETIREMENT',
H(70,'How to Weigh a Year of Work','Against a Year Retired')+fr('An example for a couple with $1 million saved. <b>One more year has a price, too.</b>')+
'<div style="flex:1;display:flex;gap:18px;min-height:0">'+c2('What it adds','the money','+$90,000','more than you have today, if the market returns 5% and you put in $40,000.',[
('New savings','$40,000','Your contributions, the match, and any bonus you save.'),
('Growth','$50,000','A 5% return on $1 million, with nothing taken out.'),
('To spend','$300 a month','That\'s 4% a year of the extra $90,000.'),
('Health plan','To age 65','Your job\'s coverage can last until Medicare starts.')],NV)+
c2('What it costs','the time','One year','of the healthy years you were saving for in the first place.',[
('Good health','No promise','It gets harder to predict with every year you wait.'),
('Big trips','Later','The plans that take the most energy wait the longest.'),
('Next year','Same choice','A bad market or one more bonus can make you wait again.'),
('Your spouse','Same clock','Their health and their time count, too.')],BL)+'</div>'+
pn('What decides it',"<b>Would $300 more a month change your life?</b> If you're short on savings, or need the health plan until 65, another year can be the right call.")+
fn("A made-up example, not a forecast. The 4% is a common starting point for spending, not a promise. Checked Dec. 28, 2026."),'')
# SSINC
import math
def pia(y):
    a=min(int(y/12),14966);p=.9*min(a,1340)+.32*max(0,min(a,8077)-1340)+.15*max(0,a-8077);return math.floor(p*10)/10
rs=[]
for y in list(range(30,180,10))+[180,200]:
    p=pia(y*1000);rs.append((y,int(p*.7),int(p),int(p*1.24)))
print(rs)
mx=5600;x0=900
def dots(a,b_,c_):
    f=lambda z:(z-x0)/(mx-x0)*100
    return f'<div style="position:relative;height:18px;margin:0 8px"><div style="position:absolute;left:{f(a)}%;width:{f(b_)-f(a)}%;top:7px;height:4px;background:{RD}"></div><div style="position:absolute;left:{f(b_)}%;width:{f(c_)-f(b_)}%;top:7px;height:4px;background:#4E84C4"></div>'+''.join(f'<div style="position:absolute;left:calc({f(z)}% - 9px);top:0;width:18px;height:18px;border-radius:50%;background:{k}"></div>' for z,k in((a,RD),(b_,NV),(c_,'#4E84C4')))+'</div>'
g='190px 130px 130px 130px 1fr'
num=lambda t,c,sz=26:f'<b style="font-family:Lora,serif;font-size:{sz}px;color:{c};font-variant-numeric:tabular-nums">{t}</b>'
tw(P+'SSINC','twtw-rer-social-security-check-every-income-'+D,'Your Social Security Check at Every Income From $30,000 to $200,000','SOCIAL SECURITY',
H(68,'Your Social Security Check','at Every Income From','$30,000 to $200,000')+fr('Find your average pay over your <b>35 best years.</b> Then read across.')+
cd(hd(g,['Average pay','At 62','At 67','At 70','What waiting adds'])+rows(g,[('hi' if y>=180 else '',(num(f'${y},000' if y!=180 else '$180,000+',NV) if y!=200 else '',num(f'${a:,}',RD),num(f'${b_:,}',NV),num(f'${c_:,}',BL),dots(a,b_,c_))) for y,a,b_,c_ in rs if y!=200]))+
pn('The bigger your pay, the more waiting adds','At $30,000, going from 62 to 70 adds <b>$851 a month.</b> At $170,000, it adds <b>$2,309.</b>')+
fn("Monthly, in 2027 dollars, for a worker who turns 62 in 2027 with 35 years of pay, each year adjusted for wage growth. Before yearly raises, Medicare premiums, and taxes. Social Security counts pay only up to a yearly cap ($192,300 in 2027), so checks stop rising near $180,000. Source: Social Security's 2027 benefit formula. Checked Dec. 28, 2026."),'.rw{padding:2px 22px}.fn{font-size:14px}.pn{padding:11px 24px 12px}.pn .x{font-size:25px}')
# DEBT
o=lambda n,a,b_,ch,c,w,k='':(k,(f'<b class="v" style="font-size:28px">{n}</b>',f'<b style="font-size:24px">{a}</b><br><span style="font-size:20px">{b_}</span>',chip(ch,c,'#FAF9F7',19)+f'<br><span style="font-size:20px">{w}</span>'))
g='34px 1fr 1fr'
tw(P+'DEBT','twtw-rer-7-debts-parent-leaves-'+D,'7 Debts a Parent Leaves, and Who Still Owes Each','ESTATE',
H(74,'7 Debts a Parent Leaves,','and Who Still Owes Each')+fr("Mom's debts are paid from what she left. <b>Family pays only in the red cases.</b>")+
cd(hd(g,['','The debt, and who pays first','Who can still owe it'])+rows(g,[
o(1,'A credit card in her name','Her estate','No one, in most states',BL,"Authorized users don't owe it."),
o(2,'A joint credit card','Her estate','The other holder',RD,'It was their debt, too.'),
o(3,'A car loan','Her estate, or the lender takes the car','A co-signer',RD,'Anyone who co-signed owes it.'),
o(4,'A mortgage','The house and her estate','A co-signer',RD,'An heir can keep paying, unless it\'s a reverse mortgage.'),
o(5,'Medical bills','Her estate','Her spouse, in some states',RD,'Only where state law says so.'),
o(6,'Federal student loans','Parent PLUS loans, too','No one',BL,'They\'re canceled when she dies.'),
o(7,'Community property state debts','Her estate','Her spouse, maybe',RD,'From property they held together.')]))+
pn('If a collector calls you',"<b>Don't pay to be nice.</b> If you didn't co-sign, didn't share the account, and no state rule applies, it isn't your debt.")+
fn("Estate means the money and property she left. If it runs out, most leftover debt goes unpaid. Community property states: AZ, CA, ID, LA, NV, NM, TX, WA, WI, and AK by agreement. Sources: CFPB; FTC, Debts and Deceased Relatives; 34 CFR 685.212(a). Checked Dec. 28, 2026."),'.rw{padding:7px 22px;line-height:1.3}')
# LOAN
g='312px 178px 1fr'
q=lambda a,s_,b_,c_,k='':('hi' if k=='hi' else '',(f'<b style="font-family:Lora,serif;font-size:23px">{a}</b> <span style="font-size:16px;color:#5b6478">{s_}</span>',f'<span style="font-size:20px">{b_}</span>',f'<b class="{k if k in("rd","bl") else "rd" if k=="hi" else ""}" style="font-family:Lora,serif;font-size:{24 if k=="hi" else 22}px">{c_}</b>'))
tw(P+'LOAN','twtw-rer-student-loan-rules-changed-2026-'+D,'15 Federal Student Loan Rules That Changed in 2026','STUDENT LOANS',
H(66,'15 Federal Student Loan','Rules That Changed in 2026')+fr('<b>The borrowing limits cover new loans.</b> If you had a loan for your program by June 30, 2026, the old limits last up to 3 more years.')+
cd(hd(g,['The rule','Before','From July 1, 2026'])+sec('Borrowing limits','Undergraduate yearly limits stayed the same')+rows(g,[
q('Parent PLUS','per child','Up to full cost','$20,000 a year, $65,000 total','hi'),
q('Graduate students','','Up to full cost','$20,500 a year, $100,000 total'),
q('Medicine, law, and similar','','Up to full cost','$50,000 a year, $200,000 total'),
q('Grad PLUS loans','','Up to full cost','Closed to new borrowers'),
q('Lifetime cap','','None','$257,500, without Parent PLUS'),
q('Part-time students','','Full loan','Cut to match your credits'),
q("A school's own limit",'','Case by case','Allowed for a whole program')])+
sec('Paying it back','A new loan moves your older loans to the new plans')+rows(g,[
q('Plans for a new loan','','Several','2, RAP or Tiered Standard'),
q('Tiered Standard plan','','10 years','10 to 25 years, by balance'),
q('RAP plan','','Didn\'t exist','1% to 10% of income, 30 years'),
q('New Parent PLUS loans','','ICR, if combined','Standard plan only'),
q('SAVE, PAYE, and ICR','','Open','SAVE ended. Others by July 2028')])+
sec('Taxes','Federal rules. Your state may differ')+rows(g,[
q('Income-driven forgiveness','','Tax-free to 2025','Taxable income again','rd'),
q('Death or disability','','Tax-free to 2025','Tax-free for good','bl'),
q('Help from your job','$5,250','Set to expire','Permanent, and rises from 2027','bl')])+
sec('Rates to June 30, 2027','Fixed for the life of the loan')+'<div style="flex:1;display:flex;justify-content:space-around;align-items:center;font-family:Lora,serif;font-weight:700;font-size:23px;color:#293352"><span>Undergraduate 6.52%</span><span>Graduate 8.07%</span><span>PLUS 9.07%</span></div>')+
fn("Sources: Public Law 119-21; 20 U.S.C. 1087e; Federal Student Aid notices LOANS-26-05, GEN-26-02, and GENERAL-26-33; IRS Publication 4681. Checked Dec. 28, 2026."),'.rw{padding:2px 22px;line-height:1.12}.fr{font-size:22px;margin-bottom:10px}.fn{font-size:14px;margin:8px 4px 6px}')
# MORT
b1=lambda a,m,t,i,mx,c:('',(f'<b class="v" style="font-size:31px">{a}</b>',f'<div style="display:flex;align-items:center;gap:12px"><div style="flex:0 0 auto;width:{max(7,m*1.25):.0f}px;height:28px;background:{c};border-radius:0 7px 7px 0"></div><b style="font-size:22px;white-space:nowrap">{t}</b></div>',f'<b class="v bl" style="font-size:31px">{i}</b>'))
g='192px 1fr 150px'
tw(P+'MORT','twtw-rer-10-to-250-extra-month-mortgage-'+D,'What $10 to $250 Extra a Month Does to a 30-Year Mortgage','HOMEOWNERS',
H(62,'What $10 to $250 Extra a Month','Does to a 30-Year Mortgage')+fr('One example: <b>$300,000 at 7.21%.</b> The regular payment is $2,038.')+
cd(sec('Add the same amount every month','Interest you never pay',NV,'#FAF9F7')+rows(g,[b1('+$10',6,'6 months sooner','$8,900',165,'#a9c2e4'),b1('+$20',11,'11 months sooner','$17,400',165,'#a9c2e4'),b1('+$50',28,'2 years 4 months sooner','$40,600',165,'#a9c2e4'),b1('+$100',51,'4 years 3 months sooner','$73,100',165,'#a9c2e4'),b1('+$250',101,'8 years 5 months sooner','$141,800',165,'#a9c2e4')])+
sec('Or raise it a little every year','Interest you never pay',NV,'#FAF9F7')+rows(g,[b1('+$25 a year',92,'7 years 8 months sooner','$111,400',285,'#4E84C4'),b1('+$50 a year',134,'11 years 2 months sooner','$161,700',285,'#4E84C4'),b1('+$100 a year',177,'14 years 9 months sooner','$214,700',285,'#4E84C4')])+
'<div style="font-size:19px;line-height:1.3;color:#5b6478;padding:9px 22px;border-top:1px solid #e5e2dc">+$50 a year means $50 extra a month in year 1, $100 a month in year 2, and so on.</div>')+
pn('Do these first','<b>Build an emergency fund, get your 401(k) match, and pay off costlier debt.</b> Then tell your lender the extra goes to principal.')+
fn("Principal and interest only, on a new fixed-rate loan. Interest is rounded to the nearest $100. Rate: Freddie Mac 30-year average, Dec. 24, 2026. Small extra payments don't normally trigger a prepayment penalty, but check your loan papers (CFPB). Checked Dec. 28, 2026."),'.pn .x{font-size:25px}')
# W12
M=[('Month 12','Add up what you spend, and pick a date.'),('Month 11','Price health coverage for any gap before Medicare at 65.'),('Month 10','Pay off high-rate debt. Set aside a year of cash.'),('Month 9','Check your Social Security record and your check at each age.'),('Month 8','Get your pension choices in writing. Ask what a spouse keeps.'),('Month 7','Pick which account you\'ll spend first, and plan for the tax.'),('Month 6','Live on your retirement budget for one month.'),('Month 5','Decide on the house. A mortgage is harder without a paycheck.'),('Month 4','Update your will, power of attorney, and beneficiaries.'),('Month 3','Sign up for Medicare if you\'re 65. Apply for Social Security up to 4 months early.'),('Month 2','Give notice. Ask about unused vacation, stock, and your bonus date.'),('Month 1','Set up withdrawals, tax withholding, and your first deposit.')]
def mc(q): return '<div class="cd" style="flex:1 1 0">'+''.join(f'<div style="flex:1;border-top:{"0" if i==0 else "1px solid #e5e2dc"};padding:7px 20px;display:flex;flex-direction:column;justify-content:center"><b style="font-family:Lora,serif;font-size:26px;color:{NV}">{a}<span style="font-family:Poppins;font-size:16px;color:#5b6478;font-weight:600"> before you retire</span></b><span style="font-size:22px;line-height:1.27;color:#3f4a64">{b_}</span></div>' for i,(a,b_) in enumerate(q))+'</div>'
tw(P+'W12','twtw-rer-retiring-within-12-months-'+D,'Retiring Within 12 Months, and What to Do Each Month','RETIREMENT',
H(72,'Retiring Within 12 Months,','and What to Do Each Month')+fr('Count back from <b>your own last day.</b> Start on the left and work down.')+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+mc(M[:6])+mc(M[6:])+'</div>'+
pn('The one that costs people money','<b>Medicare looks at your income from two years ago.</b> If your last working years were big, file Form SSA-44 after you stop. Retiring counts.')+
fn("If you have coverage from a current job with 20 or more employees, you can usually wait on Medicare Part B. HSA deposits have to stop when Medicare starts, and Part A can reach back up to six months. Sources: SSA, Medicare.gov, and IRS Publication 969. Checked Dec. 28, 2026."),'')
json.dump(OUT,open('out_tw1.json','w'),indent=1)
