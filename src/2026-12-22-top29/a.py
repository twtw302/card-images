from lib import *
from rvb import run
def step(i,a,b,h=None,w=300,f=27): return row(f'54px {w}px 1fr',[f'<div class="lo" style="font-size:40px;color:#A51C30">{i}</div>',f'<div class="lo" style="font-size:{f}px;line-height:1.14">{a}</div>',b],h)
# 1 SHIP
P='''Alabama|SHIP|800-243-5463;Alaska|SHIP|800-478-6065;Arizona|SHIP|800-432-4040;Arkansas|SHIIP|800-224-6330;California|HICAP|800-434-0222;Colorado|SHIP|888-696-7213;Connecticut|CHOICES|800-994-9422;Delaware|DMAB|800-336-9500;Dist. of Columbia|SHIP|202-727-8370;Florida|SHINE|800-963-5337;Georgia|SHIP|866-552-4464;Guam|MAP|671-735-7415;Hawaii|SHIP|888-875-9229;Idaho|SHIBA|800-247-4422;Illinois|SHIP|800-252-8966;Indiana|SHIP|800-452-4800;Iowa|SHIIP|800-351-4664;Kansas|SHICK|800-860-5260;Kentucky|SHIP|877-293-7447;Louisiana|LaSHIP|800-259-5300;Maine|SHIP|877-353-3771;Maryland|SHIP|800-243-3425;Massachusetts|SHINE|800-243-4636;Michigan|SHIP|800-803-7174;Minnesota|Aging Pathways|800-333-2433;Mississippi|SHIP|844-822-4622;Missouri|SHIP|800-390-3330;Montana|SHIP|800-551-3191;Nebraska|SHIP|800-234-7119;Nevada|MAP|800-307-4444;New Hampshire|SHIP|866-634-9412;New Jersey|SHIP|800-792-8820;New Mexico|SHIP|800-432-2080;New York|HIICAP|800-701-0501;North Carolina|SHIIP|855-408-1212;North Dakota|SHIP|888-575-6611;Ohio|OSHIIP|800-686-1578;Oklahoma|MAP|800-763-2828;Oregon|SHIBA|800-722-4134;Pennsylvania|PA MEDI|800-783-7067;Puerto Rico|SHIP|877-725-4300;Rhode Island|SHIP|888-884-8721;South Carolina|SHIP|800-868-9095;South Dakota|SHIINE|888-854-5321;Tennessee|SHIP|877-801-0044;Texas|HICAP|800-252-9240;Utah|SHIP|800-541-7735;Vermont|SHIP|800-642-5119;Virgin Islands|SHIP|340-774-2991;Virginia|VICAP|800-552-3402;Washington|SHIBA|800-562-6900;West Virginia|SHIP|877-987-4463;Wisconsin|SHIP|800-242-1060;Wyoming|WSHIIP|800-856-4398'''
P=[x.split('|') for x in P.split(';')]; assert len(P)==54
pr=lambda x: row('1fr auto',[f'<div class="nm">{x[0]} <span class="pg">{x[1]}</span></div>',n(x[2])],26.6)
hh=row('1fr auto',['State and program',n('Call')],32,'hd')
tw('ship-counselor-every-state','The Medicare Counselor Who Sells You Nothing','MEDICARE','.gr{font-size:21.5px;padding:0 14px}.num{font-size:21.5px}.pg{font-size:12.5px;letter-spacing:.8px;color:#5b6478;font-weight:700}.gt{margin-bottom:8px}.pay{margin-bottom:8px;padding:11px 22px;font-size:25px}',
H('The Medicare Counselor Who Sells','You Nothing, and Your State\'s Number',s=55)+fr('It is called <b class="b">SHIP</b>. One-on-one help, no fee, no commission.')+'<div class="c2">'+gt(hh,*[pr(x) for x in P[:27]])+gt(hh,*[pr(x) for x in P[27:]])+'</div>'
+pay('Unhappy with a Medicare Advantage plan?','You can switch once from <b>January 1 to March 31</b>. Ask SHIP before you do.')
+sr('Helping a parent? Call the state where they live. Numbers: federal SHIP locator and state program pages, checked Nov. 19, 2026. Medicare.gov for the switch window. Virgin Islands also has a second island office.'.replace(' Virgin Islands also has a second island office.','')))
# 2 worst states
W='''31|Nebraska|49.10|38|28|19;32|Tennessee|49.02|4|47|44;33|Texas|48.54|25|38|39;34|Connecticut|48.50|44|23|6;35|New Jersey|47.33|45|30|9;36|Maryland|47.05|41|20|22;37|Alabama|46.85|8|43|48;38|Illinois|46.78|42|14|30;39|Louisiana|46.65|12|46|46;40|Oregon|46.24|43|27|24;41|New Mexico|46.18|30|44|36;42|Rhode Island|45.98|40|39|21;43|Washington|45.63|46|17|17;44|Arkansas|45.34|11|50|45;45|New York|45.34|50|12|12;46|Hawaii|45.27|49|21|11;47|West Virginia|45.24|18|41|50;48|Mississippi|44.60|9|49|49;49|Oklahoma|42.59|31|48|43;50|Kentucky|41.83|34|42|47'''
W=[x.split('|') for x in W.split(';')][::-1]
C='56px 1.5fr 1fr 1fr 1fr 1fr'
def ws(x):
    v=[int(a) for a in x[3:]]; m=max(v)
    return row(C,[f'<div class="lo">{x[0]}</div>',nm(x[1]),n(x[2])]+[n(str(a),'red' if a==m else 'blu' if a<=12 else '') for a in v],36.5)
tw('20-worst-states-retire','The 20 Worst States to Retire In','RETIREMENT','.gr{font-size:24px}.num{font-size:24px;font-weight:600}.num.red,.num.blu{font-weight:700}',
H('The 20 Worst States to Retire In,','and What Pulls Each One Down',s=61)+fr('<b class="red">Red</b> is each state\'s weakest area. <b class="blu">Blue</b> is a top-12 finish.')
+gt(row(C,['Rank','State',n('Score'),n('Cost'),n('Quality'),n('Health')],36,'hd'),*[ws(x) for x in W])
+tk('Read the column that matters to you','Mississippi is 9th for cost and 49th for health care. New York is the reverse, 50th for cost and 12th for health care.')
+sr('WalletHub, Best States to Retire, Jan. 26, 2026, its latest edition. Ranks run from 1 (best) to 50.'))
# 3 rules
def old(i,t,o,nw): return f'<div class="rl"><div class="lo rn">{i}</div><div><div class="lo rt">{t}</div><div class="ro"><b>The old rule</b> {o}</div><div class="rw"><b>Use this instead</b> {nw}</div></div></div>'
tw('4-retirement-rules-update','4 Retirement Rules to Update for 2027','RETIREMENT','''.rl{display:grid;grid-template-columns:62px 1fr;background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:14px 22px 15px;margin-bottom:12px;box-shadow:0 8px 20px rgba(41,51,82,.06)}
.rn{font-size:52px;color:#A51C30;line-height:1}.rt{font-size:31px;margin-bottom:4px}.ro{font-size:22.5px;color:#5b6478;line-height:1.3}.rw{font-size:24.5px;color:#293352;line-height:1.3;margin-top:4px}.ro b,.rw b{font-size:14.5px;letter-spacing:1.3px;text-transform:uppercase;margin-right:6px}.rw b{color:#3e74b4}''',
H('4 Retirement Rules to Update for','2027, and What to Use Instead',s=60)+
old(1,'Save 15% every year','Start at 25 and never miss.','Treat 15% as the average over a career. Save more in the good years to make up for the lean ones.')
+old(2,'100 minus your age in stocks','At 65, that is 35% in stocks.','Many planners start from 120, which puts a 65-year-old at 55%. Your income needs and nerves still decide.')
+old(3,'Save 10 times your salary','The same target for the same pay.','Start from what you <b style="all:unset;font-weight:700">spend</b>. If $70,000 a year goes out and $40,000 comes in from Social Security and pensions, savings only has to cover $30,000.')
+old(4,'Withdraw 4% the first year','Then raise it with inflation.','Bill Bengen, who created the rule, moved his figure to 4.7% in 2025. On $500,000, that is $23,500 instead of $20,000.')
+pay('Do this one first','Add up what you spent last year. It sets the savings target and the withdrawal rate.')
+sr('Bill Bengen, A Richer Retirement (2025), for a tax-advantaged account over 30 years. The rest are planning guidelines, not guarantees. Withdrawal rates come from past markets and are not a forecast.'))
# 4 rent v buy
A=run(g=.03);B=run(g=.04);k=lambda v:f'${round(v,-3):,.0f}'
def rb(y):
    a,b=A[y],B[y]
    f=lambda v,o:n(k(v),'blu' if v>o else '')
    return row('1fr 1.1fr 1.1fr 1.1fr 1.1fr',[f'<div class="lo" style="font-size:31px">{y} years</div>',f(a[0],a[1]),f(a[1],a[0]),f(b[0],b[1]),f(b[1],b[0])],76)
m=A['m']; assert round(m[1])==2995
tw('renting-vs-buying-400k-home','Renting vs. Buying a $400,000 Home','HOUSING','.num{font-size:29px;font-weight:600}.num.blu{font-weight:700}.gr.hd .num,.gr.x .num{font-size:16px!important}.as{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px}.as div{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:14px 20px;font-size:21.5px;line-height:1.3;color:#3f4a64}.as .lo{font-size:46px;padding:0;border:none;line-height:1.1}',
H('Renting vs. Buying a $400,000','Home, and Who Ends Up Ahead',s=64)+fr('What each household would have after selling the home or cashing in the investments. <b class="blu">Blue</b> is ahead.')
+f'<div class="as"><div><b class="b">Buying, first month</b><div class="lo">$2,995</div>20% down at 7.15%, plus tax, insurance, and upkeep</div><div><b class="b">Renting, first month</b><div class="lo">$2,300</div>Invests the down payment, closing costs, and the difference</div></div>'
+gt(row('1fr 2.3fr 2.3fr',['',n('Home gains 3% a year'),n('Home gains 4% a year')],40,'hd'),row('1fr 1.1fr 1.1fr 1.1fr 1.1fr',['Stay for',n('Buy'),n('Rent'),n('Buy'),n('Rent')],36,'sec x'),*[rb(y) for y in (5,10,20,30)])
+pay('What one point changes','Buying pulls ahead in <b>year 9</b> if the home gains 4% a year. At 3%, it takes until <b>year 25</b>.')
+tk('The part most people skip','Renting only wins here if the difference is really invested, month after month.')
+sr('Illustrative, not a forecast. Rate: Freddie Mac, Dec. 17, 2026. 30-year loan, 3% closing costs, 2.5% of home value a year for tax, insurance and upkeep, rent up 3% a year, investments 7% a year before tax, 6% cost to sell. No income taxes counted.'))
# 5 video
tw('lost-your-home-tomorrow','If You Lost Your Home Tomorrow','INSURANCE','.st{display:grid;grid-template-columns:74px 1fr;background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:18px 24px;margin-bottom:12px;box-shadow:0 8px 20px rgba(41,51,82,.06)}.st .nn{font-size:58px;color:#A51C30;line-height:1}.st .t{font-size:33px;margin-bottom:3px}.st p{font-size:24.5px;line-height:1.3;color:#3f4a64;margin:0}.q{font-family:var(--font-display);font-style:italic;font-size:26.5px;line-height:1.32;color:#293352}.qn{font-size:17px;font-weight:600;color:#5b6478;margin-top:5px}',
H('If You Lost Your Home Tomorrow,','What You\'d Wish You Had on Video',s=58)+fr('A claim goes faster when you can show what you owned.')
+''.join(f'<div class="st"><div class="lo nn">{i}</div><div><div class="lo t">{t}</div><p>{p}</p></div></div>' for i,t,p in [(1,'Open your phone camera','Record one walkthrough, room by room. Open the closets, the drawers, and the garage.'),(2,'Say what it is and what you paid','"This is our couch from Costco, about $900." Read serial numbers out loud on electronics and appliances.'),(3,'Save it somewhere other than your house','Google Drive, iCloud, or Dropbox. The phone could be lost with everything else.')])
+pay('The $100 rule','If you paid <b>$100 or more</b> for it, get it on video.')
+'<div class="c2" style="margin-bottom:12px">'+tk('Easy to forget','Attic, basement, shed, tools, holiday boxes, jewelry, and what is in the freezer.')+tk('Ask your insurer','Replacement cost or actual cash value? The second one subtracts for age.')+'</div>'
+'<div class="tk"><div class="q">"Most people forget far more than they realize. A short video today is far easier than rebuilding your life from memory."</div><div class="qn">R.J. Weiss, CFP&reg;, Founder, The Ways To Wealth</div></div>'
+sr('NAIC and Insurance Information Institute guidance on home inventories. Jewelry, art, and collectibles often have low limits unless listed separately.'))
# 6 best day
C='1fr 1.25fr 1.25fr'
def bd(a,b,c,h=None): return row(C,[f'<div class="lo" style="font-size:24px;line-height:1.15">{a}</div>',b,c],h)
tw('best-day-to-retire-2027','The Best Day of the Year to Retire','RETIREMENT','.gr{font-size:22.5px;line-height:1.28}.gr.hd div{font-size:18px!important;letter-spacing:.8px}',
H('The Best Day of the Year to Retire,','December 31 vs. Early January',s=60)+fr('Social Security and most pensions pay about the same either way. Your last paycheck and vacation payout may not.')
+gt(row(C,['','December 31','First week of January'],46,'hd'),
bd('Final pay and vacation payout','If paid in December, it lands on top of a full year\'s salary.','Lands in a year with little other pay, often in a <b class="blu">lower bracket</b>.'),
bd('401(k) room','You may have already used much of the 2026 limit.','A new limit can shelter the payout if your plan allows it. <b class="b">$25,500</b> in 2027, $34,000 at 50+, $37,250 at 60 to 63.'),
bd('Employer match','A "must be employed December 31" rule is met.','Also met. Check whether January pay gets a match.'),
bd('Year-end bonus','Often lost if you must be on the payroll the day it is paid.','Kept only if you are still there on payout day.'),
bd('Health plan','One deductible, then your new coverage starts fresh.','Many plans run through the end of the month, but a new deductible starts January 1.'))
+pay('What decides it','A big vacation payout or a bonus coming soon favors <b>January</b>. If neither applies, the date matters much less.')
+tk('Ask HR before you give notice','"If my last day is January 4, what gets paid out, on what date, and when does my health coverage end?"')
+sr('IRS Notice 2026-66 (2027 401(k) limits). Pay is generally taxed in the year you receive it, so a December 31 exit paid in January also counts as 2027 income. Payout, match, and coverage rules depend on your employer\'s plan.'))
# 7 85k
def side(y,rows,tot,ti,tx,p,c): return f'<div class="sd"><div class="lo yr">{y}</div>'+''.join(f'<div class="ln"><span>{a}</span><b>{b}</b></div>' for a,b in rows)+f'<div class="ln tt"><span>Total deductions</span><b>{tot}</b></div><div class="ln"><span>Taxable income</span><b>{ti}</b></div><div class="tx" style="color:{c}">{tx}</div><div class="pc">{p}</div></div>'
tw('85000-retirement-income-2015-2027','The Tax on $85,000 of Retirement Income, 2015 vs. 2027','TAXES','.sd{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:16px 24px 18px;box-shadow:0 10px 26px rgba(41,51,82,.07)}.yr{font-size:46px;line-height:1.1;margin-bottom:6px}.ln{display:flex;justify-content:space-between;font-size:23px;color:#3f4a64;padding:9px 0;border-top:1px solid #ebe8e2}.ln b{color:#293352}.tt{background:#f3f5f9;margin:0 -24px;padding:9px 24px}.tx{font-family:var(--font-display);font-weight:700;font-size:74px;line-height:1;margin-top:12px}.pc{font-size:22px;color:#3f4a64;margin-top:4px}.inc{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:14px}.inc div{background:#e9ecf3;border-radius:12px;padding:10px 16px;font-size:20px;color:#3f4a64}.inc b{display:block;font-family:var(--font-display);font-size:32px;color:#293352}',
H('The Tax on $85,000 of Retirement','Income, 2015 vs. 2027',s=62)+fr('One single filer, age 67, with the same three checks in both years.')
+'<div class="inc"><div><b>$36,000</b>Pension</div><div><b>$25,000</b>IRA withdrawals</div><div><b>$24,000</b>Social Security</div></div>'
+'<div class="c2" style="margin-bottom:14px">'+side('2015',[('Standard deduction','$6,300'),('Age 65+ add-on','$1,550'),('Personal exemption','$4,000'),('Senior deduction','None')],'$11,850','$69,550','$13,181','15.5% of income','#5b6478')+side('2027',[('Standard deduction','$16,600'),('Age 65+ add-on','$2,100'),('Personal exemption','None'),('Senior deduction','$5,616')],'$24,316','$57,084','$7,100','8.4% of income','#3e74b4')+'</div>'
+pay('One piece has an end date','The senior deduction runs through <b>2028</b>. Without it, this bill rises about <b>$1,235 a year</b>.')
+tk('What to do with that','If you plan to move IRA money to a Roth or take larger withdrawals, compare doing it before 2029 with waiting.')
+sr('Federal income tax before credits, in each year\'s dollars, with no adjustment for inflation. $20,400 of the Social Security is taxable in both years. IRS Rev. Proc. 2026-35 and 2014-61. The $6,000 senior deduction shrinks above $75,000 of income for a single filer.'))
# 8 VA
def hv(a,b,c): return f'<div class="hv"><div class="l">{a}</div><div class="lo">{b}</div><div class="y">{c}</div></div>'
def q(a,b): return row('250px 1fr',[f'<div class="lo" style="font-size:25px;line-height:1.14">{a}</div>',b])
tw('va-aid-attendance-assisted-living','The VA Benefit That Helps Pay for Assisted Living','VETERANS','.hg{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:14px}.hv{background:#fff;border:1px solid var(--hairline);border-top:4px solid #3e74b4;border-radius:12px;padding:14px 18px}.hv .l{font-size:19px;font-weight:600;color:#3f4a64}.hv .lo{font-size:52px;line-height:1.12}.hv .y{font-size:19px;color:#5b6478}.gr{font-size:22.5px;line-height:1.28}',
H('The VA Benefit That Helps Pay for','Assisted Living, and Who Qualifies',s=57)+fr('It is called <b class="b">Aid and Attendance</b>, an add-on to the VA pension. These are the most it can pay a month.')
+'<div class="hg">'+hv('Veteran, single','$2,511','$30,141 a year')+hv('Veteran with a spouse','$2,977','$35,730 a year')+hv('Surviving spouse','$1,614','$19,371 a year')+'</div>'
+gt(q('Wartime service','Usually 90 days of active duty, with at least one day during a wartime period. Longer service applies after September 7, 1980.'),
q('Needs daily help','Bathing, dressing, eating, a nursing home stay, or very poor eyesight. The veteran must also be 65 or older or disabled.'),
q('Income','The VA pays the gap between your countable income and the maximum. Care costs you pay yourself can lower that income.'),
q('Net worth','Under $169,593, counting income and assets. Your home and car do not count.'),
q('Gifts and transfers','The VA looks back 36 months. Giving assets away can delay the benefit up to 5 years.'))
+pay('Start here','Find the <b>DD-214</b>, then file an <b>intent to file</b>. It can hold your start date for up to a year while you gather the rest.')
+tk('Help applying costs nothing','VA-accredited service officers at the American Legion, VFW, DAV, and county veterans offices help with a first claim at no charge.')
+sr('VA.gov pension and survivors pension rates, Dec. 1, 2026 to Nov. 30, 2027. No children in these figures. Rules checked Dec. 22, 2026.'))
exec(open('a2.py').read())
