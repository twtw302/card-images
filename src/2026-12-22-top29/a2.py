# 9 debit v credit
C='1fr 1.15fr 1.15fr'
def dc(a,b,c): return row(C,[f'<div class="lo" style="font-size:25px;line-height:1.14">{a}</div>',b,c],None)
tw('debit-vs-credit-card-fraud','Debit Card vs. Credit Card Fraud','SAVINGS','.gr{font-size:23.5px;line-height:1.28;padding-top:13px!important;padding-bottom:13px!important}.gr.hd{padding-top:10px!important;padding-bottom:10px!important}.gr.hd div{font-size:20px!important;letter-spacing:.6px}.big{font-family:var(--font-display);font-weight:700;font-size:38px;line-height:1.05;display:block}',
H('Debit Card vs. Credit Card Fraud,','and Whose Money Is Gone First',s=60)+fr('The same stolen card number, under two different federal laws.')
+gt(row(C,['','Debit card','Credit card'],None,'hd'),
dc('Whose money is missing','<b class="red">Yours.</b> It leaves your checking account right away.','<b class="blu">The bank\'s.</b> You dispute a bill you have not paid yet.'),
dc('The most you can owe if a lost or stolen card is used','<span class="big">$50</span>Told the bank within 2 business days of learning.<span class="big red" style="margin-top:6px">$500</span>Told it later than that.','<span class="big blu">$50</span>That is the federal limit. Most major card networks set it at $0.'),
dc('If you miss it on your statement','After 60 days, new transfers can be <b class="red">unlimited</b> losses.','Send a billing error notice within 60 days of the statement.'),
dc('While the bank looks into it','Generally 10 business days. If it needs longer, it must credit you while it investigates.','You can hold back the disputed amount while it investigates.'))
+pay('Where a debit card can hurt','Rent and autopay can bounce while your own money is missing.')
+tk('A simple split','Use the debit card at your own bank\'s ATM. Use a credit card, paid in full each month, for gas, online orders, and restaurants. If a credit card means carrying a balance, debit is still the cheaper choice.')
+sr('Regulation E (12 CFR 1005.6 and 1005.11) and Regulation Z (12 CFR 1026.12 and 1026.13). Networks such as Visa and Mastercard also offer zero-liability policies on many debit purchases, with exceptions. New accounts can take longer.'))
# 10 SSA claim ages
A=[('62','Earliest age, smallest check',22.1,'#A51C30'),('63','',6.5,'#8a94ad'),('64','',6.8,'#8a94ad'),('65 up to full retirement age','Medicare starts at 65',17.0,'#8a94ad'),('At full retirement age, by choice','',12.9,'#3e74b4'),('Moved over from disability','Automatic at full retirement age',11.7,'#8a94ad'),('After full retirement age, before 70','',14.5,'#3e74b4'),('70 or later','Largest check',8.4,'#3e74b4')]
br=lambda a: f'<div class="ba"><div><div class="nm" style="font-size:24.5px;line-height:1.16">{a[0]}</div>'+(f'<div style="font-size:18px;color:#5b6478">{a[1]}</div>' if a[1] else '')+f'</div><div class="tr"><i style="width:{a[2]/22.1*100:.0f}%;background:{a[3]}"></i></div><div class="lo" style="font-size:32px;text-align:right">{a[2]}%</div></div>'
tw('when-americans-claim-social-security','When Americans Actually Claim Social Security','SOCIAL SECURITY','.ba{display:grid;grid-template-columns:440px 1fr 104px;gap:16px;align-items:center;height:70px;padding:0 20px;border-top:1px solid #ebe8e2}.ba:first-child{border:none}.tr{height:34px;background:#f3f5f9;border-radius:5px}.tr i{display:block;height:100%;border-radius:5px}',
H('When Americans Actually Claim','Social Security, From 62 to 70',s=64)+fr('Retirement benefits that started in 2025. <b class="b">About 1 in 12</b> waited to 70.')
+gt(*[br(a) for a in A])
+pay('What waiting is worth','For anyone born in 1960 or later, a claim at 70 pays <b>77% more a month</b> than a claim at 62.')
+tk('Waiting is not always the better choice','Poor health, no other income, or a spouse who needs a check now can all favor claiming earlier. If you are the higher earner, a later claim also raises what a survivor can receive.')
+sr('SSA Annual Statistical Supplement 2026, Table 6.B5, 3.92 million awards in 2025. Full retirement age was between 66 and 67 for people reaching it in 2025.'))
# 11 nursing home
def dy(a,b,c,d,col): return f'<div class="dy"><div class="dl"><div class="lo" style="font-size:31px;line-height:1.1">{a}</div><div style="font-size:19px;color:#5b6478">{b}</div></div><div class="lo" style="font-size:66px;line-height:1;color:{col}">{c}</div><p>{d}</p></div>'
tw('nursing-home-day-1-21-101','What You Pay on Day 1, Day 21, and Day 101 of a Nursing Home Stay','MEDICARE','.dy{display:grid;grid-template-columns:232px 170px 1fr;gap:14px;align-items:center;background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:19px 22px;margin-bottom:12px;box-shadow:0 8px 20px rgba(41,51,82,.06)}.dy p{font-size:22.5px;line-height:1.3;color:#3f4a64;margin:0}',
H('What You Pay on Day 1, Day 21, and','Day 101 of a Nursing Home Stay',s=57)+fr('Original Medicare in 2027, after a hospital stay, when skilled care is still needed.')
+dy('Days 1 to 20','You pay nothing','$0','You need 3 days in a row as a hospital <b class="b">inpatient</b> first. Observation and ER time do not count.','#3e74b4')
+dy('Days 21 to 100','You pay a daily share','$222','A day. Use all 80 days and it comes to <b class="b">$17,760</b>. Medigap Plans C, D, F, G, M, and N cover it.','#293352')
+dy('Day 101 on','Medicare stops','$355','A day, the national median for a private room in 2025. It is <b class="b">all yours</b> unless Medicaid or insurance pays.','#A51C30')
+pay('100 days is the most, not a promise','Coverage can end sooner if daily skilled care is no longer needed. Help with bathing and dressing alone is not covered at all.')
+tk('If the coverage notice comes too early','You should get it in writing at least 2 days ahead. Ask for a fast appeal by noon the day before the end date on it. Skilled care that keeps someone from getting worse can still count.')
+tk('Ask at the hospital, every day','"Is my mother admitted as an inpatient, or is she here for observation?"')
+sr('CMS 2027 Part A amounts (Nov. 2026), Medicare.gov, and the CareScout 2025 Cost of Care Survey ($129,575 a year). Medicare Advantage plans set their own copays, may need approval, and may waive the 3-day rule.'))
# 12 will
tw('5-things-will-not-protect','5 Things a Will Does Not Protect Your Family From','ESTATE','.gr{font-size:23px;line-height:1.28;padding-top:12px!important;padding-bottom:12px!important}',
H('5 Things a Will Does Not Protect','Your Family From',s=65)+fr('A will says who gets what. These need something more.')
+gt(step(1,'Probate','Property that passes by will generally goes through the court process first. Beneficiary forms, joint ownership, and a funded living trust can skip it.'),
step(2,'A child\'s divorce','An inheritance often starts out as your child\'s own. Mixed into a joint account or the family house, it can be argued over. A trust can keep it separate.'),
step(3,'Lawsuits and creditors','Left outright, the money is theirs, and so it can be reached. Many trusts with spendthrift terms put it out of reach.'),
step(4,'The cost of a nursing home','A will does nothing until you die. Planning for Medicaid generally has to start 5 years ahead, with an elder law attorney.'),
step(5,'An heir who is not ready','A simple will hands an adult child everything at once. A trust can pay it out over time, or for school, a home, or health care.'))
+pay('A will still has jobs nothing else does','It names a <b>guardian</b> for young children and an <b>executor</b>, and it catches whatever you forgot.')
+tk('Where to start','Check the beneficiary on every retirement account and life insurance policy. Those forms override the will, and changing one takes a few minutes.')
+sr('General rules. Probate, marital property, creditor, and Medicaid rules vary by state. A trust protects only what has been moved into it.'))
# 13 27 percent
tw('10000-ira-withdrawal-costs-2700','How a $10,000 IRA Withdrawal Can Cost $2,700','TAXES','.fl{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:18px 24px;margin-bottom:14px;box-shadow:0 8px 20px rgba(41,51,82,.06)}.fl .l{font-size:16px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase;color:#5b6478;margin-bottom:10px}.sb{display:flex;height:88px;border-radius:8px;overflow:hidden;font-size:21px;color:#fff;font-weight:600;line-height:1.2}.sb div{display:flex;flex-direction:column;justify-content:center;padding:0 12px}.gr{font-size:25px}.num{font-size:29px}',
H('How a $10,000 IRA Withdrawal Can','Cost a Low-Bracket Couple $2,700',s=57)+fr('A married couple in the 12% bracket in 2027. Their stock gains are taxed at 0%, for now.')
+'<div class="fl"><div class="l">Before the withdrawal, $102,100 of taxable income</div><div class="sb"><div style="width:61%;background:#293352">$62,100 ordinary income<span style="font-weight:400">pension, IRA, taxable Social Security</span></div><div style="width:39%;background:#3e74b4">$40,000 gains<span style="font-weight:400">all taxed at 0%</span></div></div></div>'
+'<div class="fl"><div class="l">After it, ordinary income fills the bottom and pushes gains up</div><div class="sb"><div style="width:64.3%;background:#293352">$72,100 ordinary income<span style="font-weight:400">$10,000 more, taxed at 12%</span></div><div style="width:26.8%;background:#3e74b4">$30,000 at 0%</div><div style="width:8.9%;background:#A51C30;padding:0 6px;font-size:16px">$10,000 at 15%</div></div></div>'
+gt(row('1fr auto',['Tax on the $10,000 withdrawal at 12%',n('$1,200')],62),row('1fr auto',['Tax on $10,000 of gains pushed over the line, at 15%',n('$1,500','red')],62),row('1fr auto',['<b class="b">Total federal tax caused by the withdrawal</b>',n('$2,700')],66,'').replace('class="gr "','class="gr tot"'))
+pay('The line to know in 2027','Gains are taxed at 0% until taxable income reaches <b>$102,100</b> for a couple or <b>$51,050</b> for a single filer.')
+tk('Before a big withdrawal or Roth conversion','Run the return twice, once with it and once without. The difference is the real cost.')
+sr('IRS Rev. Proc. 2026-35. Taxable income is after deductions, and gains here are long-term. The 12% bracket for a couple tops out at $104,050. If more Social Security becomes taxable, the cost can be higher.'))
# 14 mortgage years
Y={1971:7.54,1972:7.38,1973:8.04,1974:9.19,1975:9.05,1976:8.87,1977:8.85,1978:9.64,1979:11.20,1980:13.74,1981:16.64,1982:16.04,1983:13.24,1984:13.88,1985:12.43,1986:10.19,1987:10.21,1988:10.34,1989:10.32,1990:10.13,1991:9.25,1992:8.39,1993:7.31,1994:8.38,1995:7.93,1996:7.81,1997:7.60,1998:6.94,1999:7.44,2000:8.05,2001:6.97,2002:6.54,2003:5.83,2004:5.84,2005:5.87,2006:6.41,2007:6.34,2008:6.03,2009:5.04,2010:4.69,2011:4.45,2012:3.66,2013:3.98,2014:4.17,2015:3.85,2016:3.65,2017:3.99,2018:4.54,2019:3.94,2020:3.11,2021:2.96,2022:5.34,2023:6.81,2024:6.72,2025:6.60}
wk=[7.40,7.40,7.32,7.24,7.18,7.11,7.28,7.21,7.21,7.23,7.15]; Y[2026]=round((6.43*39+sum(wk))/(39+len(wk)),2); assert Y[2026]==6.61
def pm(r,L=300000): i=r/1200; return L*i/(1-(1+i)**-360)
def cell(y):
    if y not in Y: return '<div class="ce"></div>'
    v=Y[y]; c='#b9cfec' if v<4 else '#e3ecf5' if v<6 else '#fff' if v<8 else '#fbeef0' if v<10 else '#f1d3d8'
    t={1981:'<i style="color:#A51C30">HIGHEST</i>',2021:'<i style="color:#2f5f98">LOWEST</i>',2026:'<i>TO DEC. 17</i>'}.get(y,'')
    return f'<div class="ce" style="background:{c}"><span>{y}</span><b>{v:.2f}</b>{t}</div>'
G=''.join(f'<div class="de">{d}s</div>'+''.join(cell(y) for y in range(d,d+10)) for d in range(1970,2030,10))
tw('mortgage-rate-year-you-bought','The Average Mortgage Rate the Year You Bought Your Home','HOUSING','.mg{display:grid;grid-template-columns:92px repeat(10,1fr);background:#e5e2dc;gap:1px;border:1px solid #e5e2dc;border-radius:14px;overflow:hidden;margin-bottom:12px}.ce{background:#fdfcfa;height:90px;text-align:center;padding-top:12px}.ce span{display:block;font-size:16px;font-weight:600;color:#5b6478}.ce b{font-family:var(--font-display);font-size:26px;color:#293352;display:block;line-height:1.15}.ce i{font-style:normal;font-size:11.5px;font-weight:700;display:block}.de{background:#e9ecf3;display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-weight:700;font-size:26px;color:#293352}.lg{display:flex;justify-content:center;gap:22px;font-size:18px;color:#3f4a64;font-weight:600;margin-bottom:12px}.lg i{display:inline-block;width:20px;height:16px;border:1px solid #c9ced9;border-radius:4px;margin-right:7px;vertical-align:-2px}',
H('The Average Mortgage Rate','the Year You Bought Your Home',s=65)+fr('30-year fixed loan, in percent. Find the year you bought or refinanced.')
+f'<div class="mg">{G}</div><div class="lg">'+''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c,t in [('#b9cfec','Under 4'),('#e3ecf5','4 to 5.99'),('#fff','6 to 7.99'),('#fbeef0','8 to 9.99'),('#f1d3d8','10 or more')])+'</div>'
+pay('What the rate does to a $300,000 loan',f'<b>${pm(2.96):,.0f} a month</b> at 2021\'s average, <b>${pm(6.61):,.0f}</b> at 2026\'s, and <b>${pm(16.64):,.0f}</b> at 1981\'s. Principal and interest only.')
+tk('If you bought in 2023, 2024, or 2025','The weekly average dipped to 5.98% in February 2026 and was 7.15% on December 17. Compare your own rate with a real quote before paying to refinance.')
+sr('Freddie Mac Primary Mortgage Market Survey, average of the weekly rates in each year. The survey began in April 1971. 2026 runs through Dec. 17. Your rate also depended on credit, points, and loan type.'))
# 15 mortgage at death
tw('mortgage-when-homeowner-dies','What Happens to the Mortgage When the Homeowner Dies','ESTATE','.gr{font-size:23.5px;line-height:1.3;padding-top:12px!important;padding-bottom:12px!important}',
H('What Happens to the Mortgage','When the Homeowner Dies',s=66)+fr('The loan stays. Federal rules protect the family member who takes over the house.')
+gt(step(1,'The debt stays with the house','You do not owe it personally just because you inherited the home. You do if you co-signed, and some states treat spouses differently.'),
step(2,'The loan is usually not called due','Federal law blocks that when a home of fewer than 5 units passes at death to a relative who will live there.'),
step(3,'The rate can stay the same','You can keep making the same payments on the same loan. A 3% mortgage is worth keeping.'),
step(4,'You can become the contact','Ask to be confirmed as the <b class="b">successor in interest</b>. The servicer then has to deal with you, including about help with payments.'),
step(5,'Payments still have to be made','Foreclosure generally cannot start until the loan is more than 120 days behind. Late fees can start much sooner.'))
+pay('The family\'s choices','<b>Keep</b> the loan and the house. <b>Refinance</b> in your own name. Or <b>sell</b>, pay it off, and keep what is left.')
+tk('The first call','Tell the servicer about the death and ask, in writing, what it needs to confirm you as successor in interest. Keep the homeowners insurance paid.')
+sr('Garn-St Germain Act (12 U.S.C. 1701j-3) and CFPB Regulation X (12 CFR 1024.30 to 1024.41). A reverse mortgage is different. It generally comes due when the last borrower dies, with protections for some spouses.'))
# 16 medicaid
tw('medicaid-long-term-care-plan-6','If Medicaid Is Your Long-Term Care Plan, Do These 6 Things Now','MEDICAID','.gr{font-size:22.5px;line-height:1.28;padding-top:11px!important;padding-bottom:11px!important}',
H('If Medicaid Is Your Long-Term Care','Plan, Do These 6 Things Now',s=56)+fr('It can pay for a nursing home, but the rules look back <b class="b">5 years</b>.')
+gt(step(1,'Know the asset limit','About <b class="b">$2,000</b> for one person in most states. A few allow much more. A home, one car, and personal belongings often do not count.'),
step(2,'Know what a spouse keeps','In 2027, between <b class="b">$33,744 and $168,720</b> of savings, plus $2,705 to $4,218 of income a month. Your state sets the figure.'),
step(3,'Stop giving money away','Every gift in the 5 years before you apply can delay coverage. The gift tax exclusion does not protect you here.'),
step(4,'Decide about the house early','States can seek repayment from your estate after death. Moving a home to a trust generally has to happen 5 years ahead and has real costs.'),
step(5,'Put family care in writing','Paying a daughter to help? Sign an agreement first, with duties, hours, and a fair rate. Without one, it can look like a gift.'),
step(6,'Prepay the funeral','An irrevocable burial contract is generally not counted, within your state\'s limits.'))
+pay('The best time to call','While you are healthy. An <b>elder law attorney</b> has more ways to help with 5 years than with 5 weeks.')
+tk('This is not a loophole','Medicaid is for people who have spent down what they can. It may also limit which homes will take you.')
+sr('CMS 2027 SSI and spousal impoverishment standards (Nov. 24, 2026) and 42 U.S.C. 1396p. Income floor runs through June 2027 and is higher in Alaska and Hawaii. Rules vary by state.'))
