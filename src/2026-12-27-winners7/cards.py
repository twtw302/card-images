exec(open('head.py').read())
import json
P='TW-20261227-RER-';J='RJ-20261227-RER-'
sec=lambda x,c='#293352',n='':f'<div style="background:{c};color:#FAF9F7;font-size:18px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:8px 22px;flex:0 0 auto;display:flex;justify-content:space-between"><span>{x}</span><span>{n}</span></div>'
def rows(cols,rs): return ''.join(f'<div class="rw {k}" style="grid-template-columns:{cols}">'+''.join(f'<div>{x}</div>' for x in q)+'</div>' for k,q in rs)
chip=lambda t,c:f'<span style="display:inline-block;background:{c};color:#FAF9F7;font-weight:700;font-size:20px;border-radius:99px;padding:4px 14px;white-space:nowrap">{t}</span>'
v=lambda t,s='',sz=30,c='':f'<b class="v {c}" style="font-size:{sz}px">{t}</b>'+(f'<br>{s}' if s else '')
# 1 Medicare vs Medicaid
tw(P+'MVSM','twtw-rer-medicare-vs-medicaid-2027-'+D,'Medicare vs. Medicaid in 2027','MEDICARE',
H(76,'Medicare vs. Medicaid','in 2027')+fr('One goes by your <b>age.</b> The other goes by your <b>income.</b>')+
T('190px 1fr 1fr',['','Medicare','Medicaid'],[
('',('<b>Who gets it</b>',v('65 and older','Some younger people with a disability, too'),v('Low income, any age','Children, parents, older adults. Limits vary by state'))),
('',('<b>What you pay</b>',v('$209.40 a month','Standard Part B in 2027, plus deductibles and 20% of most doctor bills'),v('Little or nothing','Small copays in some states'))),
('b',('<b>A nursing home</b>',v('Up to 100 days','Skilled care after a hospital stay. $222 a day from day 21'),v('Covers long stays','Once you meet your state\'s income and asset limits','30','bl'))),
('',('<b>Help at home</b>',v('Part-time only','Skilled nursing or therapy, if you\'re homebound'),v('Daily help','Bathing, dressing, meals. Most states have waiting lists'))),
('hi',('<b>New for 2027</b>',v('$2,400 drug cap','The most you pay for covered drugs, up from $2,100'),v('An 80-hour rule','Work or school each month for many adults 19 to 64')))])+
pn('You can have both','<b>About 12 million people do.</b> For them, Medicaid can pay the Medicare premium and help with other costs.')+
fn("The skilled nursing rule needs a 3-day inpatient hospital stay first in Original Medicare. In a nursing home, Medicaid patients usually put most of their income toward the bill. The 80-hour rule covers adults in states that expanded Medicaid, with many exemptions, and most of those states are holding off on cutoffs until July. Medicaid may seek repayment from your estate for long-term care. Sources: Medicare.gov; CMS 2027 fact sheet and rule CMS-2454-IFC; MedPAC, 2026. Checked Dec. 27, 2026."),'.rw{padding:8px 22px;font-size:21px;line-height:1.2}.fn{font-size:14px}')
# 2 Senior deduction
m=lambda t,c='':f'<b class="v {c}" style="font-size:34px">{t}</b>'
S=[(75,150),(100,175),(125,200),(150,225),(175,250)]
f1=lambda x:max(0,6000-60*max(0,x-75));f2=lambda x:2*max(0,6000-60*max(0,x-150))
g='1fr 250px 250px'
half=lambda q,h,fn_:'<div style="flex:1;display:flex;flex-direction:column">'+f'<div style="background:#e9ecf3;color:#293352;font-size:17px;font-weight:700;padding:7px 20px;display:flex;justify-content:space-between"><span>{h}</span><span>Deduction</span></div>'+''.join(f'<div style="flex:1;display:flex;justify-content:space-between;align-items:center;padding:3px 20px;border-top:1px solid #e5e2dc;font-size:22px;color:#3f4a64"><span>{lab}</span><b class="v" style="font-family:Lora,serif;font-size:27px;color:{"#A51C30" if d==0 else "#293352"}">${d:,}</b></div>' for lab,d in q)+'</div>'
L1=[('$75,000 or less',f1(75))]+[(f'${a},000',f1(a)) for a,_ in S[1:4]]+[('$175,000 or more',0)]
L2=[('$150,000 or less',f2(150))]+[(f'${b_},000',f2(b_)) for _,b_ in S[1:4]]+[('$250,000 or more',0)]
print(L1,L2)
tw(P+'SENIOR','twtw-rer-6000-senior-deduction-not-automatic-'+D,'The $6,000 Senior Deduction Is Not Automatic','TAXES',
H(76,'The $6,000 Senior','Deduction Is Not Automatic')+fr("You claim it on <b>Schedule 1-A.</b> No form, no deduction.")+
'<div class="cd">'+f'<div class="hd" style="grid-template-columns:{g}"><span>65 or older, 2026 return</span><span>Single</span><span>Married, both 65+</span></div>'+rows(g,[
('',('Standard deduction',m('$16,100'),m('$32,200'))),
('',('Extra for being 65',m('$2,050'),m('$3,300'))),
('b',('<b class="bl">Senior deduction</b>',m('$6,000','bl'),m('$12,000','bl'))),
('',('<b>No income tax on the first</b>',f'<b class="v" style="font-size:44px">$24,150</b>',f'<b class="v" style="font-size:44px">$47,500</b>'))])+
sec('It shrinks as income goes up')+'<div style="flex:1.7;display:flex">'+half(L1,'Single, income of',0)+'<div style="width:1px;background:#e5e2dc"></div>'+half(L2,'Both 65+, income of',0)+'</div></div>'+
pn('Before you file','<b>Look for Schedule 1-A in your return, and check your date of birth.</b> A wrong birth date can cost you the deduction.')+
fn("For people born before January 2, 1962, with a valid Social Security number. You can take it even if you itemize. Married couples have to file jointly. Income is modified AGI. It doesn't change how much of your Social Security is taxable. Runs through the 2028 tax year. Sources: IRS Rev. Proc. 2025-32; 2026 Schedule 1-A, Part V. Checked Dec. 27, 2026."),'.rw{padding:5px 22px;font-size:24px}.pn .x{font-size:25px}')
# 3 Child care credit
q=lambda a,b_,p1,c_,p2:('',(f'<b style="font-size:24px">{a}</b>',f'<span class="v" style="font-family:Lora,serif;font-size:31px;color:#5b6478">{b_}</span> <span style="font-size:18px">{p1}</span>',f'<b class="v bl" style="font-size:35px">{c_}</b> <span style="font-size:18px">{p2}</span>',(lambda d:f'<b class="bl" style="font-size:24px">+${d:,}</b>' if d else 'Same')(int(c_[1:].replace(',',''))-int(b_[1:].replace(',','')))))
gc='1fr 235px 235px 130px'
tw(P+'CHILDCARE','twtw-rer-child-care-credit-before-after-'+D,'The Child Care Tax Credit, Before and After the One Big Beautiful Bill','TAXES',
H(66,'The Child Care Tax Credit,','Before and After the','One Big Beautiful Bill')+fr('The credit for daycare, a sitter, or day camp while you work.')+
'<div class="cd">'+f'<div class="hd" style="grid-template-columns:{gc}"><span>Your income</span><span>2025 return</span><span>2026 return</span><span>Change</span></div>'+
sec('Married couple','#3e74b4','Two or more kids, $6,000 of care')+rows(gc,[q('$100,000','$1,200','20%','$2,100','35%'),q('$150,000','$1,200','20%','$2,100','35%'),q('$190,000','$1,200','20%','$1,500','25%'),q('$210,000 or more','$1,200','20%','$1,200','20%')])+
sec('Single parent','#3e74b4','One child, $3,000 of care')+rows(gc,[q('$60,000','$600','20%','$1,050','35%'),q('$85,000','$600','20%','$900','30%'),q('$105,000 or more','$600','20%','$600','20%')])+'</div>'+
pn('Have an account at work?','<b>A dependent care account can now hold up to $7,500, if your employer allows it.</b> Money you use from it lowers the costs you can count here.')+
fn("The percentage is the share of your costs you get back, on up to $3,000 for one person and $6,000 for two or more. The child has to be under 13. Married couples generally have to file jointly. Lower incomes can have a rate up to 50%, but the credit can't be more than the tax you owe. Income is adjusted gross income. Sources: 26 U.S.C. 21 and 129; Public Law 119-21; IRS Form 2441. Checked Dec. 27, 2026."),'.rw{padding:4px 22px}.pn{padding:13px 26px 15px;margin-top:12px}.pn .x{font-size:25px}')
# 4 Trump account steps
sp=lambda a,b_:f'<b style="font-size:27px">{a}</b><br>{b_}'
rj(J+'TRUMP5','rj-rer-5-steps-childs-trump-account-'+D,"5 Steps to Set Up Your Child's Trump Account",'FAMILY',
H(64,'5 Steps to Set Up Your',"Child's Trump Account")+fr("The Treasury has opened accounts for most kids under 18.<br><b>Family can't add money until a parent or guardian claims it.</b>")+
'<div class="cd">'+rows('46px 1fr',[
('',('<div class="n">1</div>',sp('Get the official Trump Accounts app','Search for it in the Apple or Google app store. Don\'t use a link from a text or email.'))),
('',('<div class="n">2</div>',sp('Prove who you are','Then show that you\'re the parent or guardian.'))),
('',('<div class="n">3</div>',sp('Claim the account for your child','The name, birth date, and Social Security number have to match Social Security\'s records.'))),
('b',('<div class="n" style="background:#3e74b4">4</div>',sp('Ask for the $1,000, if your child was born in 2025 or later','<b>It\'s a separate request, on Form 4547.</b> You can send it in the app. For U.S. citizens born through 2028.'))),
('',('<div class="n">5</div>',sp('Add money only if you want to','Up to $5,000 a year from family, friends, and employers combined. You can leave it at $0.')))])+'</div>'+
pn('When they can use it','<b>The money stays put until January 1 of the year your child turns 18.</b> After that, taking it out early can mean taxes and a 10% penalty.')+
fn("No account in the app? You can open one there if your child won't turn 18 by the end of the year. If you already asked for the $1,000, you don't need to do it again. Sources: IRS Trump Accounts page and FAQs; Form 4547 instructions; 26 U.S.C. 530A. Checked Dec. 27, 2026."),'.rw{padding:9px 24px;font-size:22px}')
# 5 Trip delay
c6=chip('6 hours','#3e74b4');c12=chip('12 hours','#5b6478');ov=' <span style="font-size:18px">or overnight</span>'
ro=lambda n,f,s,p,k='':(k,(f'<b style="font-size:23px">{n}</b>',f,s,f'<b>{p}</b>'))
gt='1fr 100px 265px 210px'
rj(J+'TDELAY','rj-rer-8-cards-pay-flight-delayed-2-dont-'+D,"8 Credit Cards That Pay When Your Flight Is Delayed, and 2 That Don't",'TRAVEL',
H(56,'8 Credit Cards That Pay When','Your Flight Is Delayed,',"and 2 That Don't")+
'<div class="cd">'+f'<div class="hd" style="grid-template-columns:{gt}"><span>Card</span><span>Fee</span><span>Delay of more than</span><span>Pays up to</span></div>'+rows(gt,[
ro('Citi Strata Premier','$95',c6,'$500 a trip'),
ro('Capital One Venture X','$395',c6+ov,'$500 a ticket'),
ro('Delta Reserve (Amex)','$650',c6,'$500 a trip'),
ro('Chase Sapphire Reserve','$795',c6+ov,'$500 a traveler'),
ro('Amex Platinum','$895',c6,'$500 a trip'),
ro('Chase Sapphire Preferred','$95',c12+ov,'$500 a traveler'),
ro('United Explorer','$150',c12+ov,'$500 a traveler'),
ro('Amex Gold','$325',c12,'$300 a trip'),
ro('Capital One Venture','$95',chip('None','#A51C30'),'<span class="rd">Nothing</span>','r'),
ro('Southwest Priority','$229',chip('None','#A51C30'),'<span class="rd">Nothing</span>','r')])+'</div>'+
pn('What it covers','<b>Your hotel, meals, and basics like toiletries.</b> You have to pay for the ticket with the card, and keep every receipt.')+
fn("The delay has to be for a reason the card lists, like bad weather or a broken plane. None of these cards lists air traffic control. Amex and Citi want the whole round trip on the card. They also allow two claims a year. The United card is $0 the first year. Sources: each card's guide to benefits and fee page. Checked Dec. 27, 2026."),'.rw{padding:4px 22px;font-size:22px}.hd{font-size:16px}.pn .x{font-size:25px}')
# 6 States
A='Idaho 10,New Jersey 49,Wisconsin 30,Massachusetts 44,New Hampshire 40,Wyoming 13,Utah 8,Minnesota 14,Pennsylvania 29,Florida 32,Iowa 22,New York 47,Virginia 15,Montana 26,Maine 34,North Dakota 31,South Dakota 21,Illinois 37,Vermont 42,Nebraska 33,Colorado 28,Connecticut 46,Rhode Island 45,Kansas 27,Indiana 4,North Carolina 16,Georgia 17,Ohio 24,Michigan 12,Missouri 5,California 50,Delaware 18,Washington 36,Arizona 23,Maryland 38,Texas 35,Hawaii 48,South Carolina 9,Alabama 2,Tennessee 7,Kentucky 11,Oregon 41,West Virginia 1,Oklahoma 19,Nevada 39,Arkansas 3,Alaska 43,Mississippi 6,Louisiana 20,New Mexico 25'.split(',')
A=[a.rsplit(' ',1) for a in A];assert sorted(int(b_) for _,b_ in A)==list(range(1,51)) and len({a for a,_ in A})==50
def col(q,o):
    s='grid-template-columns:44px 1fr 74px;column-gap:8px'
    return '<div style="flex:1;display:flex;flex-direction:column;border-right:1px solid #e5e2dc">'+f'<div style="display:grid;{s};background:#293352;color:#FAF9F7;font-size:16px;font-weight:700;padding:8px 18px"><span>Rank</span><span></span><span style="text-align:center">Cost</span></div>'+''.join(f'<div style="display:grid;{s};flex:1;align-items:center;padding:0 18px;font-size:20px;line-height:1.15;border-top:1px solid #eeece7;{"background:#e3ecf5" if i+o<10 else "background:#fcf2f3" if i+o>=40 else ""}"><b style="font-family:Lora,serif;color:#293352">{i+o+1}</b><b style="color:#293352">{n}</b><span style="text-align:center;font-weight:700;border-radius:6px;{"background:#3e74b4;color:#fff" if int(c_)<=10 else "background:#A51C30;color:#fff" if int(c_)>40 else "color:#3f4a64"}">{c_}</span></div>' for i,(n,c_) in enumerate(q))+'</div>'
rj(J+'STATES','rj-rer-best-worst-states-to-live-all-50-'+D,'The Best and Worst States to Live In, All 50 Ranked','EVERYDAY MONEY',
H(56,'The Best and Worst States','to Live In, All 50 Ranked')+fr('Cost is how the state ranks for <b>affordability.</b> 1 is the most affordable.')+
'<div class="cd" style="flex-direction:row">'+col(A[:25],0)+col(A[25:],25)+'</div>'+
pn('The trade-off','<b>New Jersey is 2nd overall, but 49th for cost.</b> West Virginia is 43rd and 1st.')+
fn("Blue is a top 10 rank and red is a bottom 10 rank, overall or for cost. The ranking is WalletHub's opinion, from 51 measures in five equal groups: affordability, the economy, education and health, quality of life, and safety. Source: WalletHub, 2026's Best and Worst States to Live In (August 2026). Checked Dec. 27, 2026."),'.pn{padding:9px 26px 10px;margin-top:10px}.pn .x{font-size:23px}.fr{margin-bottom:9px;font-size:22px}.fn{font-size:14px;margin:8px 4px 6px}')
# 7 Pay online
pr=lambda i,a,b_,yn,c_,d,k='':(k,(f'<div class="n">{i}</div>',f'<b class="k" style="font-size:28px">{a}</b>'+(f'<br><span style="font-size:20px">{b_}</span>' if b_ else ''),chip(yn,'#3e74b4' if yn=='No' else '#A51C30')+(f'<br><span style="font-size:18px">{c_}</span>' if c_ else ''),d))
gp='42px 260px 190px 1fr'
rj(J+'PAYONLINE','rj-rer-5-ways-pay-online-credit-card-ranked-'+D,'5 Ways to Pay Online With a Credit Card, Ranked Safest to Riskiest','CARD SECURITY',
H(58,'5 Ways to Pay Online','With a Credit Card, Ranked','Safest to Riskiest')+
'<div class="cd">'+f'<div class="hd" style="grid-template-columns:{gp};font-size:16px"><span></span><span>How you pay</span><span>Store gets your number?</span><span>What to know</span></div>'+rows(gp,[
pr(1,'Apple Pay','','No','a one-time code','You approve each purchase with your face, finger, or passcode. Not every store takes it.','b'),
pr(2,'A virtual number','from your card\'s app','No','a stand-in','If it\'s stolen, you can turn it off and keep your real card. Not every card has one.','b'),
pr(3,'PayPal or Amazon Pay','','No','','That password now guards every card inside. Turn on two-step login.','b'),
pr(4,'A card saved at the store','','Yes','kept on file','Anyone who gets into your account there can often shop with it.'),
pr(5,'Typing in the number','','Yes','every time','A hacked checkout page can copy it as you type.','rr')])+'</div>'+
pn('Why credit beats debit','<b>If your credit card number is stolen, you owe $0.</b> With debit, it\'s $0 only if you report it within 60 days of the statement, and the cash is gone until the bank fixes it.')+
fn("That's federal law when only the number is stolen and you still have the card. The order is our own, based on who gets your number. Google Pay on an Android phone can also send a stand-in number if the card is set up there. Sources: Apple, Google, PayPal, and Amazon Pay help pages; CISA; FTC; 15 U.S.C. 1643 and 1693g. Checked Dec. 27, 2026."),'.rw{padding:8px 22px;font-size:21px}.pn .x{font-size:24px}.rw.rr{background:#fcf2f3}')
json.dump(OUT,open('out.json','w'),indent=1)
