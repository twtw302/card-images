exec(open('base.py').read())
D='2026-12-29';LB='#4E84C4'
LF=lambda t,sz,c=NV,x='':f'<b style="font-family:Lora,serif;font-size:{sz}px;line-height:1.08;color:{c};white-space:nowrap;letter-spacing:-.3px;{x}">{t}</b>'
FNC='.fn{font-size:14px;margin:8px 4px 6px}.pn .x{font-size:25px}'
# 2 LOOP
g='190px 1fr'
seg=lambda w,c,t:f'<div style="width:{w}%;background:{c};color:#FAF9F7;font-size:24px;font-weight:700;display:flex;align-items:center;justify-content:center">{t}</div>'
lab=lambda w,a,c:f'<div style="width:{w}%;font-size:20px;line-height:1.2;font-weight:700;color:{c};text-align:center;padding:0 4px">{a}</div>'
tw(P+'LOOP','twtw-rer-mega-backdoor-roth-room-2027-'+D,'Maxed Out Your 401(k)? You May Still Have Room for Roth Savings','ROTH',
H(66,'Maxed Out Your 401(k)?','You May Still Have Room','for Roth Savings')+fr("It's called the <b>mega backdoor Roth.</b> One 2027 example, for someone under 50.")+
cd('<div style="padding:16px 22px 12px;flex:0 0 auto"><div style="display:flex;height:56px;border-radius:10px;overflow:hidden;gap:3px">'+seg(34,NV,'$25,500')+seg(13.4,'#8a93a8','$10,000')+seg(52.6,LB,'$39,500')+'</div><div style="display:flex;gap:3px;margin-top:7px">'+lab(34,'You',NV)+lab(13.4,'Your job','#5b6478')+lab(52.6,'Room left','#3e74b4')+'</div></div>'+
rows(g,[('',(LF('$75,000',38),'<b>The 2027 limit</b> for you and your employer combined.')),
('',(LF('&minus; $25,500',38),'<b>You put in</b> the regular limit, from your pay.')),
('',(LF('&minus; $10,000',38),'<b>Your employer puts in</b> a match.')),
('b',(LF('= $39,500',42,BL),'<b>What you may be able to add as after-tax money,</b> then convert to Roth. This is separate from your regular Roth 401(k) contributions.'))])+
sec('Ask your benefits line both of these','',NV,'#FAF9F7')+rows('46px 1fr',[('',('<div class="n">1</div>','Can I make <b>after-tax contributions</b> past the regular limit?')),('',('<div class="n">2</div>','Can I <b>convert them to Roth,</b> in the plan or in a Roth IRA, while I still work here?'))]))+
pn('What can shrink it','<b>Your plan can set a lower limit or not allow it at all.</b> And any growth you convert is usually taxed.')+
fn("The total can't be more than your pay for the year. The regular limit covers pretax and Roth contributions combined. At 50 to 59, or 64 and older, you can add $8,500. At 60 to 63, it's $11,750. Sources: IRS Notice 2026-66; IRS, rollovers of after-tax contributions. Checked Dec. 29, 2026."),FNC+'.rw{padding:5px 22px;font-size:22px;line-height:1.22}.pn{padding:11px 24px 13px;margin-top:12px}')
# 3 LEND
g='290px 1fr 1fr 170px'
hh=lambda a,b_:f'<span style="letter-spacing:.4px;text-transform:none;font-size:19px;line-height:1.2">{a}<br><span style="font-weight:500;font-size:17px">{b_}</span></span>'
tw(P+'LEND','twtw-rer-family-mortgage-514-a-month-'+D,'How a Family Mortgage Could Save Your Child $514 a Month','FAMILY',
H(74,'How a Family Mortgage','Could Save Your Child','$514 a Month')+fr('A <b>$400,000</b> loan to buy a home, fixed for 30 years.')+
cd(f'<div class="hd" style="grid-template-columns:{g};padding:9px 24px">'+'<span></span>'+hh('A bank loan','Dec. 24 market average')+hh('A loan from you','January family loan')+hh('The difference','')+'</div>'+rows(g,[
('b',('<b style="font-size:24px">Monthly payment</b>',v('$2,718','',38),v('$2,204','',38,'bl'),v('$514','',40))),
('',('<b>Interest rate</b>',v('7.21%','',32),v('5.23%','',32,'bl'),v('1.98 points','',26))),
('',('<b>Interest over 30 years</b>',v('$578,000','',32),v('$393,000','',32,'bl'),v('$185,000','',32))),
('',('<b>Who gets the interest</b>',v('The bank','',27),v('You do','',27,'bl'),''))]))+
'<div class="cd fx" style="margin-top:14px">'+sec('How to make it a real loan')+rows('46px 1fr',[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(['<b>Have a local attorney write the note</b> and secure it with the house.','<b>Charge at least the IRS rate</b> for the month you make the loan.','<b>Agree now</b> on what happens if a payment is missed or the house is sold.','<b>Report the interest.</b> Your child may get a deduction if they itemize.'],1)])+'</div>'+
pn('Before you lend','<b>Could you still afford retirement if the payments stopped?</b>')+
fn("An example, principal and interest only, with every payment made for 30 years. Bank rate: Freddie Mac 30-year average, Dec. 24, 2026. Family rate: the IRS long-term rate for January 2027 loans over 9 years, with monthly compounding (Rev. Rul. 2027-2). It changes every month. A payment you forgive can count as a gift. Also 26 U.S.C. 7872 and IRS Publication 936. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 24px;font-size:22px}.pn .x{font-size:27px}')
# 4 YEAR
def side(h_,sub,ln,amt,c,tot,t2):
    return f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;padding:11px 22px"><b style="font-family:Lora,serif;font-size:31px">{h_}</b></div><div style="flex:1;padding:12px 22px;display:flex;flex-direction:column;justify-content:center;border-bottom:1px solid #e5e2dc"><div style="font-size:23px;color:#3f4a64">{ln}</div>{LF(amt,44,c)}<div style="font-size:21px;color:#3f4a64;line-height:1.25">{sub}</div></div><div style="flex:1;padding:12px 22px;display:flex;flex-direction:column;justify-content:center"><div style="font-size:23px;color:#3f4a64">{t2}</div>{LF(tot,56,c)}</div></div>'
tw(P+'YEAR','twtw-rer-one-more-year-300-a-month-'+D,'Would You Work One More Year for $300 More a Month?','RETIREMENT',
H(74,'Would You Work','One More Year for','$300 More a Month?')+fr('An example: a couple with <b>$1 million invested,</b> one year from now.')+
f'<div class="cd fx" style="margin-bottom:14px"><div style="padding:13px 26px;display:flex;justify-content:space-between;align-items:center;gap:20px"><span style="font-size:25px;line-height:1.27;color:#3f4a64"><b style="color:{NV}">Either way, it grows 5%.</b><br>That\'s $50,000, working or retired.</span>{LF("$1,050,000",46)}</div></div>'+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+side('Work one more year','from your pay and your match','You save','+ $40,000',BL,'$1,090,000','You\'d have')+side('Retire now','to live on','You take out','&minus; $50,000',NV,'$1,000,000','You\'d have')+'</div>'+
f'<div style="flex:0 0 auto;background:#efece7;border-left:5px solid {NV};border-radius:12px;padding:14px 24px;margin-top:14px;display:flex;gap:26px;align-items:center">{LF("$90,000",46,RD)}<span style="font-size:25px;line-height:1.28;color:#3f4a64">is the difference. At <b style="color:{NV}">4% a year,</b> that\'s <b style="color:{NV}">$300 more a month</b> to spend, before tax.</span></div>'+
pn('What the $300 leaves out','<b>A health plan from work, if you\'re not 65 yet.</b> And what you\'d do with that year off.')+
fn("A made-up example, not a forecast. Returns vary. Both the saving and the withdrawal happen at the end of the year. If you'd take nothing from savings the first year, the difference is only the $40,000, or about $133 a month. The 4% is a common starting point for spending, not a promise. Checked Dec. 29, 2026."),FNC)
# 5 BRK
S5={'Single':[12800,52025,109125,208325,264550,661375],'Married Filing Jointly|or surviving spouse':[25600,104050,218250,416650,529100,793650],'Married Filing Separately':[12800,52025,109125,208325,264550,396825],'Head of Household':[18250,69650,109100,208300,264550,661350]}
R=['10%','12%','22%','24%','32%','35%','37%'];m=lambda n:'$'+format(n,',')
def box(t):
    b=S5[t];r=[f'$0 to {m(b[0])}']+[f'{m(b[i]+1)} to {m(b[i+1])}' for i in range(5)]+[f'Over {m(b[5])}'];a_,_,s_=t.partition('|')
    return f'<div class="cd" style="flex:1"><div style="background:#e9ecf3;border-bottom:3px solid {NV};padding:5px 18px;font-family:Lora;font-weight:700;font-size:25px;color:{NV};flex:0 0 auto;white-space:nowrap">{a_}'+(f' <span style="font-family:Poppins;font-size:15px;font-weight:600">{s_}</span>' if s_ else '')+'</div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:84px 1fr;align-items:center;padding:0 18px;border-top:1px solid #eeece7;font-size:22.5px;line-height:1.1;font-variant-numeric:tabular-nums;{"background:#efece7" if t=="Single" and a in("12%",) else ""}"><b style="color:{BL}">{a}</b><b style="color:{NV};font-weight:{700 if t=="Single" and a=="12%" else 600}">{x}</b></div>' for a,x in zip(R,r))+'</div>'
k=list(S5)
dd=lambda a,b_:f'<div style="display:flex;justify-content:space-between;gap:10px;padding:5px 18px;border-top:1px solid #eeece7;font-size:20px;line-height:1.25"><span style="color:#3f4a64;white-space:nowrap">{a}</span><b style="color:{NV}">{b_}</b></div>'
tw(P+'BRK','twtw-rer-2027-brackets-every-filing-status-'+D,'Your 2027 Federal Tax Brackets for Every Filing Status','TAXES',
H(62,'Your 2027 Federal Tax Brackets','for Every Filing Status')+fr('For <b>money you earn in 2027.</b> Use your taxable income, after deductions.')+
''.join('<div style="flex:1;display:flex;gap:14px;min-height:0;margin-bottom:12px">'+box(k[i])+box(k[i+1])+'</div>' for i in(0,2))+
f'<div class="cd" style="flex:0 0 auto"><div style="background:{NV};color:#FAF9F7;font-weight:700;font-size:20px;padding:6px 18px">2027 standard deduction</div><div style="display:grid;grid-template-columns:1fr 1fr">'+dd('Single or married separately','$16,600')+dd('Head of household','$24,925')+dd('Joint or surviving spouse','$33,200')+dd('65+, single or head of household','+$2,100')+'</div>'+dd('65+, married or surviving spouse, for each person 65 or older','+$1,700')+'</div>'+
pn('Single, with $60,000 of taxable income?','<b>Only $7,975 of it is taxed at 22%.</b> The first $12,800 is taxed at 10%, and the next $39,225 at 12%. That\'s about $7,742, or 12.9%, before credits.')+
fn('Rates for ordinary income, on the return you file in 2028. The return you file in early 2027 uses the 2026 brackets. Surviving spouse means a qualifying surviving spouse, for up to two years after the death, with a dependent child. The separate senior deduction of up to $6,000 has income limits and is not shown. Source: IRS Rev. Proc. 2026-35, secs. 3.01 and 3.15. Checked Dec. 29, 2026.'),'.pn{padding:9px 24px 11px;margin-top:12px}.pn .x{font-size:22px}.fr{font-size:22px;margin-bottom:9px}.fn{font-size:14px;margin:7px 4px 4px}')
# 6 SSINC
g='1fr 1fr 1fr 1.15fr'
rs=[(x*70//100,x,x*124//100) for x in range(1000,4201,200)]
n6=lambda t,c,sz=29:LF(t,sz,c,'font-variant-numeric:tabular-nums')
tw(P+'SSINC','twtw-rer-social-security-benefit-at-62-67-70-'+D,'What Your Social Security Benefit Pays at 62, 67, and 70','SOCIAL SECURITY',
H(72,'What Your Social Security','Benefit Pays at 62, 67, and 70')+fr('Find your <b>age-67 amount</b> on your Social Security statement. Then read across.')+
cd(f'<div class="hd" style="grid-template-columns:{g};font-size:19px;letter-spacing:.6px;text-transform:none;text-align:center">'+''.join(f'<span>{x}</span>' for x in ['Start at 62','Start at 67','Start at 70','70 vs. 62'])+'</div>'+
''.join(f'<div class="rw {"hi" if b_==2000 else ""}" style="grid-template-columns:{g};text-align:center">'+n6(f'${a:,}',RD)+n6(f'${b_:,}',NV)+n6(f'${c_:,}',BL)+f'<span style="font-size:23px;font-weight:600;color:#3f4a64">+${c_-a:,} a month</span></div>' for a,b_,c_ in rs))+
pn('The other side of waiting','On a $2,000 benefit, starting at 70 adds <b>$1,080 a month.</b> But you go <b>eight years</b> without those checks.')+
fn("Monthly, for anyone born in 1960 or later: 70% of the full benefit at 62 and 124% at 70. Before yearly raises, Medicare premiums, and taxes. The estimates on your statement may assume you keep working until you claim. Stop sooner and they can be lower. Source: Social Security Administration. Checked Dec. 29, 2026."),FNC+'.rw{padding:2px 22px}')
# 7 RMD
db=lambda a,b_,c:f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;padding:9px 22px;font-size:19px;font-weight:700">Take it by</div><div style="padding:12px 22px 14px"><div>{LF(a,43,c)}</div><div style="font-size:23px;line-height:1.28;color:#3f4a64;margin-top:5px">{b_}</div></div></div>'
g='1fr 230px 180px'
tw(S+'RMD','twtw-slt-born-in-1953-two-withdrawals-2027-'+D,'Born in 1953? You May Have Two IRA Withdrawals Due in 2027','RETIREMENT',
H(76,'Born in 1953?','You May Have Two IRA','Withdrawals Due in 2027')+fr('It happens if you didn\'t finish your <b>first required withdrawal</b> (RMD) in 2026.')+
'<div style="flex:0 0 auto;display:flex;gap:16px;margin-bottom:14px">'+db('April 1, 2027','<b>The rest of your first one</b>',RD)+db('Dec. 31, 2027','<b>All of your 2027 one, too</b>',NV)+'</div>'+
cd(sec('With $500,000 in your own IRA','If you took nothing in 2026',NV,'#FAF9F7')+rows(g,[
('',('<b>For 2026</b>','By April 1',v('$18,868','',33))),('',('<b>For 2027</b>','By December 31',v('$19,608','',33))),
('hi',('<b>Added to your 2027 income</b>','',f'<b class="v rd" style="font-size:38px">$38,476</b>'))])+
sec('Which accounts count')+rows('260px 1fr',[
('',('<b>Your IRAs</b>','Figure each one, then take the total from any of them.')),
('',('<b>An old 401(k)</b>','Each one needs its own withdrawal.')),
('',('<b>A 401(k) at work</b>','It can often wait until you retire, if the plan allows it and you don\'t own over 5% of the company.'))]))+
pn('Why it matters','<b>Two in one year can make more of your Social Security taxable,</b> and can raise your Medicare premium in 2029.')+
fn("The example is all pretax money, with $500,000 on both Dec. 31, 2025, and Dec. 31, 2026, and uses the IRS Uniform Lifetime Table (26.5 at 73, 25.5 at 74). Money you gave straight to charity or already paid tax on can lower the taxable part. Your own Roth accounts have no RMD, and inherited accounts have separate rules. The penalty for missing one is up to 25%. Sources: IRS Publication 590-B; IRS RMD FAQs. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px;font-size:22px}.fn{font-size:13.5px}')
# 8 DEBT
o=lambda n,a,b_,ch,c,w:('',(f'<b class="v" style="font-size:28px">{n}</b>',f'<b style="font-size:24px">{a}</b>'+(f'<br><span style="font-size:20px">{b_}</span>' if b_ else ''),chip(ch,c,'#FAF9F7',19)+f'<br><span style="font-size:20px">{w}</span>'))
g='34px 372px 1fr'
tw(P+'DEBT','twtw-rer-7-debts-parent-leaves-'+D,'7 Debts a Parent Leaves, and Who Still Owes Each','ESTATE',
H(74,'7 Debts a Parent Leaves,','and Who Still Owes Each')+fr("Mom's debts are generally paid from <b>what she left,</b> not your pocket.")+
cd(hd(g,['','What Mom owed','When you could owe'])+rows(g,[
o(1,'A credit card in her name','','Usually never',BL,'An authorized user generally doesn\'t owe it.'),
o(2,'A joint credit card','','You were the joint holder',RD,'It was already your debt, too.'),
o(3,'A car loan','The lender can still take the car','You co-signed or co-borrowed',RD,'If not, ask the lender if you can keep paying.'),
o(4,'A mortgage','The loan stays on the house','You co-signed or co-borrowed',RD,'If you didn\'t, call the loan servicer.'),
o(5,'Medical bills','','You\'re her spouse, in some states',RD,'Check state law before you pay.'),
o(6,'A nursing home bill','','You agreed to pay, or state law says so',RD,'Some states can make adult children help.'),
o(7,'Federal student loans','Parent PLUS loans, too','Never',BL,'Send the servicer proof that she died.')]))+
pn('If a collector calls you',"<b>Ask for the claim in writing, and why they think you personally owe it.</b> Don't pay just to end the call.")+
fn("A surviving spouse can also owe from shared property in community property states: AZ, CA, ID, LA, NV, NM, TX, WA, WI, and AK by agreement. A reverse mortgage usually comes due when the last borrower or eligible spouse dies. Sources: CFPB; FTC, Debts and Deceased Relatives; 34 CFR 685.212(a); 23 Pa.C.S. 4603. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px;line-height:1.28}')
# 9 LOAN
def b9(y,h,amt,tot,c):
    return f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end"><div style="width:176px;height:206px;display:flex;flex-direction:column;justify-content:flex-end">'+(f'<div style="flex:1;border:3px dashed {RD};border-bottom:0;border-radius:10px 10px 0 0;display:flex;align-items:center;justify-content:center;text-align:center;color:{RD};font-weight:700;font-size:23px;line-height:1.2">$15,000<br>less</div>' if h<100 else '')+f'<div style="height:{h*2.06:.0f}px;background:{c};{"border-radius:10px 10px 0 0;" if h==100 else ""}display:flex;align-items:center;justify-content:center">{LF(amt,36 if h==100 else 32,"#FAF9F7")}</div></div><div style="font-size:23px;font-weight:700;color:{NV};margin-top:8px">{y}</div><div style="font-size:19px;color:#5b6478">{tot} so far</div></div>'
tw(P+'LOAN','twtw-rer-parent-plus-5000-senior-year-'+D,'Why a $20,000 Parent PLUS Limit Can Leave Just $5,000 for Senior Year','STUDENT LOANS',
H(66,'Why a $20,000 Parent PLUS','Limit Can Leave Just $5,000','for Senior Year')+fr('The new limit is <b>$20,000 a year</b> and <b>$65,000 total</b> for each child.')+
cd('<div style="flex:1;display:flex;align-items:flex-end;padding:16px 20px 14px">'+b9('Freshman',100,'$20,000','$20,000',LB)+b9('Sophomore',100,'$20,000','$40,000',LB)+b9('Junior',100,'$20,000','$60,000',LB)+b9('Senior',25,'$5,000','$65,000',RD)+'</div>','flex:0 0 auto;margin-bottom:14px')+
cd(rows('46px 1fr',[('',('<div class="n">1</div>','<b>Two parents share one limit.</b> Switching who applies doesn\'t start it over.')),('',('<div class="n">2</div>','<b>Paying the loan down doesn\'t reset it.</b> What you\'ve paid back still counts.')),('',('<div class="n">3</div>','<b>The school can approve less</b> than the $20,000.'))]))+
warm('Who can still use the old limits','Parents of a student enrolled on <b>June 30, 2026,</b> with a federal Direct Loan already made for that program. It lasts <b>3 more school years</b> at most.')+
pn('Before you pick a school','<b>Price all four years,</b> not only the first one.')+
fn("For parents of a dependent undergraduate, from July 1, 2026. The old limits end sooner if the student transfers or has under 3 years left. The example borrows the most allowed each year. Source: Federal Student Aid Handbook 2026-27, vol. 8, ch. 4. Checked Dec. 29, 2026."),FNC+'.rw{padding:8px 22px;font-size:23px}.pn .x{font-size:27px}')
# 10 MORT
b1=lambda a,mm,t,i,c,k='':(k,(f'<b class="v" style="font-size:{33 if k else 31}px;white-space:nowrap">{a}</b>',f'<div style="display:flex;align-items:center;gap:12px"><div style="flex:0 0 auto;width:{max(7,mm*1.2):.0f}px;height:28px;background:{c};border-radius:0 7px 7px 0"></div><b style="font-size:22px;white-space:nowrap">{t}</b></div>',f'<b class="v bl" style="font-size:{35 if k else 31}px">{i}</b>'))
g='192px 1fr 150px';lt='#a9c2e4'
tw(P+'MORT','twtw-rer-10-to-250-extra-month-mortgage-'+D,'What $10 to $250 Extra a Month Does to a 30-Year Mortgage','HOMEOWNERS',
H(62,'What $10 to $250 Extra a Month','Does to a 30-Year Mortgage')+fr('A new <b>$300,000 loan at 7.21%.</b> The regular payment is about $2,038.')+
cd(sec('Add the same amount every month','Interest you never pay',NV,'#FAF9F7')+rows(g,[b1('+$10',6,'6 months sooner','$8,900',lt),b1('+$20',11,'11 months sooner','$17,400',lt),b1('+$50',28,'2 years 4 months sooner','$40,600',lt),b1('+$100',51,'4 years 3 months sooner','$73,100',LB,'hi'),b1('+$250',101,'8 years 5 months sooner','$141,800',lt)])+
sec('Or raise your monthly extra every year','Interest you never pay',NV,'#FAF9F7')+rows(g,[b1('by $25',92,'7 years 8 months sooner','$111,400',lt),b1('by $50',134,'11 years 2 months sooner','$161,700',lt),b1('by $100',177,'14 years 9 months sooner','$214,700',lt)])+
f'<div style="font-size:20px;line-height:1.3;color:#3f4a64;padding:9px 22px;border-top:1px solid #e5e2dc"><b style="color:{NV}">Raising it by $50</b> means $50 extra every month in year 1, $100 every month in year 2, $150 in year 3, and $500 by year 10.</div>')+
pn('Do these first','<b>Build an emergency fund, get your 401(k) match, and pay off costlier debt.</b> Then tell your lender the extra goes to principal.')+
fn("Principal and interest only, starting with the first payment, if you keep the loan and don't refinance. Interest is rounded to the nearest $100. Rate: Freddie Mac 30-year average, Dec. 24, 2026. Small extra payments don't normally trigger a prepayment penalty, but check your loan papers (CFPB). Checked Dec. 29, 2026."),FNC)
json.dump(OUT,open('out.json','w'),indent=1)
