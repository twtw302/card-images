import re,json
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
DC="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def end(b,tag,ig=False): return b.strip()+'\n\n#thewaystowealth'+tag+('' if ig else '\n\n'+PS)+'\n\nR.J. Weiss, CFP®\n\n'+DC
def sec(doc,cid):
    t=open(doc).read(); b=t[t.index('## '+cid):]; m=re.search(r'\n## ',b[5:]); b=b[:m.start()+5] if m else b
    hs=[(m.group(1),m.start(),m.end()) for m in re.finditer(r'^(CAPTION|FIRST COMMENT|AUTHOR REPLIES|IG CAPTION)[^\n]*$',b,re.M)]
    return {k:b[e:hs[i+1][1] if i+1<len(hs) else None].strip() for i,(k,s,e) in enumerate(hs)}
def norm(c,ig=False):
    p=[x.strip() for x in c.split('\n\n')]; tag=[x for x in p if re.fullmatch(r'#thewaystowealth\w+',x)]; assert len(tag)==1,tag
    k=min(i for i,x in enumerate(p) if x==tag[0] or x.startswith('P.S.') or x.startswith('R.J. Weiss, CFP') or x.startswith('The content shared'))
    return end('\n\n'.join(p[:k]),tag[0][len('#thewaystowealth'):],ig)
C={}
def add(cid,page,h,head,cap,fc,rep,ig,alt): C[cid]=dict(page=page,file=h,head=head,cap=cap,fc=fc,rep=rep,ig=ig,alt=alt)
A='../2026-12-22-c/rer-captions-2026-12-22-c.md';B='../2026-12-23-b/rer-captions-2026-12-23-b.md'
def rp(s,*subs):
    for a,b in subs: assert a in s,a; s=s.replace(a,b)
    return s
s=sec(A,'TW-20261222-RER-20')
f=("At this week's average rates,","At Freddie Mac's December 17 average rates,")
add('TW-20261222-RER-20','TW','twtw-rer-mortgage-15-vs-30-principal-2026-12-22','15-Year vs. 30-Year Mortgage, and When Your Payment Turns to Principal',norm(rp(s['CAPTION'],f)),s['FIRST COMMENT'],s['AUTHOR REPLIES'].replace("At this week's averages","At the December 17 averages"),norm(rp(s['IG CAPTION'],f),True),"A $400,000 mortgage at Freddie Mac's December 17, 2026 average rates. 15-year at 6.55%: $3,495 a month and $229,178 in total interest, with more going to principal from payment 54. 30-year at 7.15%: $2,702 a month and $572,586 in interest, with more going to principal from payment 245.")
s=sec(A,'TW-20261222-RER-21')
add('TW-20261222-RER-21','TW','twtw-rer-my-social-security-12-things-2026-12-22','12 Things You Can Do in my Social Security, Before and After You Claim',norm(s['CAPTION']),s['FIRST COMMENT'],s['AUTHOR REPLIES'],'',"12 things you can do in a my Social Security account. Before you collect: see your Statement, earnings history, and estimates by claiming age, apply for benefits, check an application or appeal, and replace your card. Once you collect: print proof of benefits and your SSA-1099, change direct deposit or address, replace a Medicare card, and watch for unusual activity.")
s=sec(A,'TW-20261222-RER-23')
add('TW-20261222-RER-23','TW','twtw-rer-spouse-dies-13-money-deadlines-2026-12-22','When a Spouse Dies, These 13 Money Deadlines Follow',norm(s['CAPTION']),s['FIRST COMMENT'],s['AUTHOR REPLIES'],'',"13 federal money deadlines after a spouse dies. First weeks: call Social Security and apply for survivor benefits. 9 months: disclaim an inheritance or file Form 706. April 15 next year: the final Form 1040. 2 years: the $255 death payment and the $500,000 home sale rule. 5 years: keep a spouse's unused estate tax exemption.")
s=sec(A,'TW-20261222-RER-22')
add('TW-20261222-RER-22','TW','twtw-rer-revocable-trust-what-goes-in-10-assets-2026-12-22','What Goes in Your Revocable Trust, and What Stays Out',norm(rp(s['CAPTION'],("are the usual ones to retitle, since they have no built-in way to pass outside court.","are the usual ones to retitle. Left in your name alone, with no TOD form where the law allows one, they go through probate."))),s['FIRST COMMENT'],s['AUTHOR REPLIES'],'',"10 common assets and a revocable trust. Retitle into the trust: home, brokerage accounts, business interests, personal property. Either way works: bank accounts and cars. Name a beneficiary instead: IRAs, 401(k)s, HSAs, life insurance and annuities.")
s=sec(A,'RJ-20261222-RER-04')
add('RJ-20261222-RER-04','RJ','rj-rer-amazon-commingling-7-checks-2026-12-22',"Amazon Stopped Mixing Sellers' Stock, and 7 Ways to Check What You Buy",norm(s['CAPTION']),s['FIRST COMMENT'],s['AUTHOR REPLIES'],norm(s['IG CAPTION'],True),"Amazon ended commingling on March 31, 2026, so your order comes from the seller you chose. 7 checks: read Sold by and Ships from, compare every seller, check your invoice, know who fixes problems, return a suspected fake within 30 days, file an A-to-z claim after 48 hours, and never pay a seller directly.")
s=sec(B,'TW-20261223-RER-08')
add('TW-20261223-RER-08','TW','twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23','Your Car Insurance vs. a Lawsuit, and 8 Rules That Protect Your Savings',norm(rp(s['CAPTION'],('The insurer will require you','The insurer will usually require you'))),s['FIRST COMMENT'],s['AUTHOR REPLIES'],'',"Minimum bodily injury coverage in four states: California and Texas $30,000 per person, New York $25,000, Florida none. Then 8 rules on what a lawsuit can reach, including federal protection for 401(k)s, state rules for IRAs, a $1,711,975 bankruptcy cap, and what an umbrella policy adds.")
s=sec(B,'RJ-20261223-RER-02')
rep=s['AUTHOR REPLIES']; i=rep.index('2. (To'); rep=rep[:i]+'2. (To "Should I press 1 to be removed?") No. The FTC\'s advice on an illegal robocall is to hang up and not press buttons to be taken off a list or to talk to a live person. A legitimate recorded sales call must already have your written permission and must offer a way to opt out, but if you don\'t recognize the company, just hang up.'
add('RJ-20261223-RER-02','RJ','rj-rer-do-not-call-6-calls-2026-12-23',"Join the Do Not Call Registry Once, and 6 Calls It Still Won't Stop",norm(s['CAPTION']),s['FIRST COMMENT'],rep,norm(s['IG CAPTION'],True),"The Do Not Call Registry never expires, sellers have up to 31 days to drop your number, and sales calls are allowed only 8am to 9pm. 6 calls it won't stop: political, charities, debt collectors, surveys, companies you bought from within 18 months, and companies you agreed to in writing. Say: Put me on your do-not-call list.")
add('TW-20261223-RER-01','TW','twtw-rer-roth-401k-no-rmds-3-changes-2027-2026-12-23','Your Roth 401(k) No Longer Has RMDs, and 3 More Rules for 2027',end('''⏳ For 2027, the most you can give straight from an IRA to charity rises to $114,000, up from $111,000 this year. That is one of four RMD rules on this card that changed after SECURE 2.0, and the Roth 401(k) change is the one many savers still have not heard about.

Before 2024, a Roth 401(k), 403(b), or 457(b) forced yearly RMDs once you reached RMD age, even though a Roth IRA never did. The usual fix was rolling the balance into a Roth IRA before withdrawals had to start.

That rollover is no longer needed for that reason. Since 2024, Roth money in a 401(k), 403(b), or governmental 457(b), and in the Roth TSP, has no required withdrawals while you are alive.

RMDs also start later. The age is 73 for most people taking them now, and 75 if you were born in 1960 or later.

The penalty for a missed RMD fell from 50% of the amount not taken to 25%, and to 10% if you correct it within two years. It is reported on Form 5329.

The QCD limit sat at $100,000 for years. Now it rises with inflation: $111,000 in 2026 and $114,000 in 2027, open to IRA owners 70½ or older.

Traditional accounts did not change. 401(k)s, 403(b)s, and IRAs still require yearly withdrawals once RMDs begin, taxed as ordinary income. A plan at the job you still work at can usually wait until April 1 after the year you retire, unless you own more than 5% of the company.

The Roth exemption ends at death. Most heirs other than a spouse must empty an inherited Roth account within 10 years, which makes the beneficiary form the decision that matters most.''','rmd'),"If your Roth 401(k) is still sitting at a job you left, the RMD rule is no longer a reason to move it. You can leave it in the plan with no required withdrawals during your life, or roll it to a Roth IRA for other reasons, like more investment choices or fewer accounts for your family to track. The traditional side of that same 401(k) still has RMDs. Do you have Roth money sitting in an old employer plan right now?",'see claude/factcheck-fixes-2026-12-23-b1.md','',"RMD rules before SECURE 2.0 and now. Roth 401(k)s, 403(b)s, 457(b)s and the Roth TSP have no RMDs while you are alive. RMDs start at 73, or 75 if born in 1960 or later. The missed-RMD penalty is 25%, down from 50%. The 2027 IRA gift to charity limit is $114,000.")
CT='''👶 The Child Tax Credit on the return you file in early 2027 is worth up to $2,200 per child, the same as last year. What decides whether you get it is a set of 8 tests, and the card lists every one the IRS uses for 2026.

The first test is the one that catches people off guard: Social Security numbers. You, or at least one spouse on a joint return, and each child need a number that is valid for work and issued by the due date of the return, extensions included.'''
add('TW-20261223-RER-05','TW','twtw-rer-child-tax-credit-2026-8-tests-2026-12-23','The $2,200 Child Tax Credit on Your 2026 Taxes, and the 8 Tests to Qualify',end(CT+''' An ITIN does not count for this credit.

Age is measured on December 31. A child who turns 17 on or before December 31, 2026 does not count for the $2,200, even if they were 16 for most of the year.

The child must have lived with you more than half the year, cannot have paid more than half of their own support, and has to be claimed as your dependent.

Grandchildren, nieces, nephews, siblings, and stepchildren can all qualify under the relationship test, not only your own sons and daughters.

Up to $1,700 per child is refundable, so it can come back to you even if you owe little or no federal income tax. You generally need at least $2,500 of earned income for that part, unless you have three or more qualifying children.

The full credit applies up to $200,000 of modified adjusted gross income for single filers and $400,000 for married couples filing jointly. Above that it drops $50 for every $1,000 over, so with one child it is gone at $244,000 single or $444,000 joint.

If a child misses a test but is still your dependent, the $500 credit for other dependents may apply instead. That can cover a child who is 17 or 18, a full-time student under 24, or a parent you can claim as a dependent.

One timing note: if you claim the refundable part, the IRS cannot release any of your refund before mid-February.

For 2027 returns, the credit rises to $2,300 per child, with up to $1,800 refundable.''','taxes'),"The test that surprises families most this year is the first one. If a parent files with an ITIN, a married couple filing jointly still qualifies as long as one spouse has a Social Security number valid for work, and the child has one too. Single filers need their own. For a child born late in the year, the number has to be issued by the return's due date, so apply for it with the birth registration. Which of the 8 tests is the one you were unsure about for your family?",'see claude/factcheck-fixes-2026-12-23-b5.md',end(CT+'''

Age is measured on December 31. A child who turns 17 on or before December 31, 2026 does not count for the $2,200.

The child must have lived with you more than half the year, cannot have paid more than half of their own support, and has to be claimed as your dependent.

Up to $1,700 per child is refundable. You generally need at least $2,500 of earned income for that part, unless you have three or more qualifying children.

The full credit applies up to $200,000 of income for single filers and $400,000 joint, then drops $50 for every $1,000 over.

If a child misses a test but is still your dependent, the $500 credit for other dependents may apply instead.

For 2027 returns, the credit rises to $2,300 per child, with up to $1,800 refundable.''','taxes',True),"The 2026 Child Tax Credit: $2,200 per child, up to $1,700 refundable, full credit up to $200,000 of income single or $400,000 joint. The 8 tests are Social Security numbers, age under 17, relationship, residence, support, dependent, joint return, and citizenship. Miss one and the $500 credit for other dependents may apply.")
add('TW-20261223-RER-04','TW','twtw-rer-original-medicare-leaves-you-paying-2027-2026-12-23','What Original Medicare Leaves You Paying in 2027, and 2 Ways to Cover It',end('''🩺 Every amount on this card is now a 2027 number from CMS, and the card starts with what Original Medicare leaves you paying before it gets to the choice. In January the Part B premium goes to $209.40 a month, the Part B deductible to $292, and the hospital deductible to $1,776.

Original Medicare has no yearly limit on what you pay out of pocket. After the $292 deductible you generally owe 20% of the Medicare-approved amount for doctor visits, outpatient care, and medical equipment, and that 20% has no cap.

The hospital side runs on benefit periods, not calendar years. The $1,776 deductible covers days 1 to 60. Days 61 to 90 cost $444 a day, and after that you pay $888 a day on lifetime reserve days, of which you get 60 in your whole life.

A benefit period ends after you have been out of the hospital for 60 days in a row. Go back in after that and a new one starts, with a new $1,776 deductible, so a bad year can bring it twice.

Skilled nursing care after a hospital stay costs $0 for days 1 to 20 and $222 a day for days 21 to 100.

Most drugs you fill at a pharmacy are not covered by Part A or Part B. A separate Part D plan covers them, and in 2027 it caps your out-of-pocket drug costs at $2,400, up from $2,100.

That missing yearly limit is why most people add coverage at 65, and there are two main ways to do it.

Medigap works alongside Original Medicare. Plan G pays the hospital deductible, the hospital and nursing coinsurance, and the 20% on Part B bills, leaving you your premiums and the $292 Part B deductible. You can see any doctor in the U.S. who takes Medicare, and you add a separate Part D plan for drugs.

Medicare Advantage replaces Original Medicare with a private plan. It has a yearly cap on in-network costs, which can be as high as $9,850 in 2027, and you may need to use the plan's network and get referrals.

One choice is harder to undo than the other. Your 6-month Medigap Open Enrollment Period starts the first month you are 65 and have Part B, and it happens only once. After it ends, you may not be able to buy a Medigap policy, or it may cost more.''','medicare'),"The Part B premium on this card is the standard amount. If your 2025 income was over $112,000 on a single return or $224,000 on a joint return, CMS adds a surcharge in 2027: the next tier up is $293.10 a month instead of $209.40, and it climbs from there. Drug plans carry their own surcharge at the same income lines. When you add up a year on Original Medicare, which row on this card worries you most?",'see claude/rer-captions-2026-12-23.md','',"What Original Medicare leaves you paying in 2027: Part B premium $209.40 a month, deductible $292, 20% of outpatient bills, $1,776 per hospital stay, $444 a day for days 61 to 90, $222 a day for skilled nursing days 21 to 100, and no yearly cap. Two ways to cover it: Medigap or Medicare Advantage.")
add('TW-20261223-RER-02','TW','twtw-rer-spousal-vs-survivor-switch-70-2026-12-23','Spousal vs. Survivor Benefits, and the One That Lets You Switch at 70',end('''👥 If you work before full retirement age in 2027, Social Security holds back $1 of a spousal or survivor check for every $2 you earn over $25,560. That is the one new figure on this card; the rest are the rules that decide which of the two checks you can take, and when you can change your mind.

Both benefits are paid from your husband's or wife's work record. They split in six places.

A spousal benefit tops out at half of your spouse's full retirement age benefit. It does not stack on top of your own: Social Security pays your own benefit first, then adds only enough to reach that half.

A survivor benefit can be as much as 100% of what your spouse was getting, or was owed, including delayed retirement credits. So a spouse who waited until 70 can leave a survivor check bigger than their full retirement age amount.

The earliest ages differ: 62 for a spousal check, 60 for a survivor check, and 50 for a survivor with a disability. Either can start at any age while you care for the worker's child under 16.

Taken at the earliest age, a spousal check is 32.5% of the worker's full benefit when your own full retirement age is 67. A survivor check at 60 is 71.5% of the full survivor amount.

The biggest split is the switch. A survivor can take the survivor check at 60, let their own retirement benefit grow, and switch at 70, or start their own first and move to the survivor check later. A spouse born January 2, 1954 or later can't: filing for either the spousal benefit or their own counts as filing for both.

Remarrying at 60 or later, or at 50 or later with a disability, does not end a survivor benefit. A divorced spouse who remarries loses the spousal benefit on the ex's record.

Divorced? Both benefits require a marriage that lasted at least 10 years.''','socialsecurity'),"The order of a survivor's switch depends on which check is bigger. If your own benefit at 70 would beat the survivor amount, take the survivor check first and let yours grow. If the survivor amount is bigger, you can start your own reduced benefit first and move to the full survivor check at your full retirement age. Your Social Security statement shows your own estimate at 62, at full retirement age, and at 70. For you, which is bigger: your own estimate at 70, or the survivor amount?",'see claude/factcheck-fixes-2026-12-23-b8.md','',"Spousal and survivor Social Security benefits compared. Earliest age 62 vs. 60. Most it pays 50% vs. 100%. At the earliest age 32.5% vs. 71.5%. Marriage needed 1 year vs. 9 months, 10 years if divorced. Only a survivor can take one check now and switch to the other as late as 70.")
add('RJ-20261222-CHT-POINTS12','RJ','rj-cht-points-miles-12-changes-2027-2026-12-22','12 Travel Rewards Changes Coming in 2027',end('''✈️ If you collect airline miles, hotel points, or credit card rewards, there are a few things I'd check before December 31.

Some of the biggest travel rewards programs in the country are changing their rules in 2027.

A few that caught my attention:

• American Airlines is cutting what travelers without status earn by 40%, on tickets bought from February 16 for travel from May 4. If you're the main holder of an AAdvantage card, you get a new status level in May and earn 6 miles per dollar instead of 3.

• Bilt points will turn into 25% fewer Hyatt points. A transfer of 40,000 gets you 40,000 today and 30,000 on January 1.

• Amex Platinum and Business Platinum cardholders will need to book at least two nights at a Fine Hotels + Resorts property to use the hotel credit.

• Southwest is changing how you earn its Companion Pass. Points from opening a new card stop counting, and card spending earns one tier point per dollar.

There are some improvements, too. Chase is doubling the hotel credit on its Sapphire Reserve business card, and JetBlue is adding first-class upgrades for every member with Mosaic status.

Two of the December moves go by the day you book, not the day you travel. The Amex credit and the $250 Chase credit both need a prepaid booking by December 31, and the stay can be in 2027.

My general rule with travel rewards is to earn them with a plan to use them.

I've seen enough programs change their rules over the years that I don't like accumulating points indefinitely.

And if you have a credit card with an annual fee, December is a good time to look back at which benefits you actually used and whether the card still makes sense heading into next year.

Which airline or hotel rewards program do you use the most?''','savings'),"On the $250 Chase credit, the hotel has to be on Chase's list. That's IHG, Omni, Virgin, Montage, Pendry, Pan Pacific, and Minor Hotels, booked prepaid through Chase Travel for at least two nights. It works once, on either Sapphire Reserve card. Book a few days before the 31st so the charge has time to go through.",'see claude/chat-captions-2026-12-22-points-miles-12.md','',"12 travel rewards changes coming in 2027 at American, Southwest, Amex Platinum, United, Chase Sapphire Reserve, Bilt, Hyatt, JetBlue, Alaska, Chase Reserve for Business, Citi AAdvantage, and Best Western, with the date of each and five things to do by December 31.")
add('RJ-20261223-CHT-INVOP13','RJ','rj-cht-13-investing-opinions-2026-12-23','13 Opinions I Have On Investing',end('''📈 Most of my opinions on investing come back to one idea: find the simplest strategy you can, then leave it alone.

These are the 13 I'd stand behind today.

A single low-cost target-date fund can do the whole job. An expert might do a little better with more research, but I don't think anything is light-years ahead of it.

I look at the fee before I look at the label. The average index stock ETF charged 0.14% in 2025, according to the Investment Company Institute. That's $14 a year on $10,000. A fund charging 0.70% to do the same job costs you $70, and you pay it every year whether the market goes up or down.

Number 3 comes with a big condition. Three finance professors used data from 39 developed countries and found that holding all stocks, about a third at home and two-thirds international, beat a typical target-date fund. But their model assumes you never bail out. On average, that portfolio fell about 55% at its worst point during the working years. If you know you'd sell, own some bonds.

On number 5, say you put in $500 a month for 10 years and earn 7% a year. You'd have about $86,500, and $60,000 of that is money you put in. That's a made-up example, not a forecast. It's also why I like raising your contribution 1% every quarter more than spending another weekend comparing funds.

Number 7 takes two minutes to check. Vanguard looked at people who put money straight into its IRAs in 2022. A year later, 55% of them were still in cash. Log in and look for the name of a fund you chose, not only a balance.

Number 8 is for anyone trying to hit the 401(k) limit early. Many plans figure the match one paycheck at a time. If you hit the limit in August, there's nothing to match from September on. A true-up is when the plan goes back and makes up the difference, and not every plan has one.

On Roth or traditional, my starting point is Roth below the 22% bracket and traditional above it. It's fluid, though. If nearly everything you've saved is pre-tax, more Roth can make sense even in a higher bracket, because all of that pre-tax money gets taxed on the way out.

On dividends, take a $100 stock that pays $3. The price drops to about $97, so you still have $100. In a regular brokerage account, you may owe tax on the $3.

On prediction markets, the only ones I see coming out ahead are the most advanced traders and the platforms themselves.

Investing is one of the few places where doing less tends to work better. The more you trade and switch funds, the more you can lose to costs and taxes, and the easier it is to interrupt compounding.

Pick something simple, automate it, and give it decades.''','savings'),"Number 3 is for someone with decades to go. Close to retirement, some bonds or cash can keep a bad year from forcing you to sell stocks to pay the bills. Which of the 13 would you argue with?",'see claude/chat-captions-2026-12-23-investing-opinions-13.md','',"13 Opinions I Have On Investing, by R.J. Weiss, CFP. What to own: 1 one or two funds is enough, 2 the fee matters more than the word index, 3 all stocks can be fine decades from retiring, 4 100 minus your age is too cautious for most 30-year-olds. How to do it: 5 savings rate beats fund picks early on, 6 automate it, 7 check that your Roth IRA is invested, 8 maxing a 401(k) early can cost part of the match, 9 Roth or traditional depends on more than this year's bracket. What to skip: 10 timing an AI bubble, 11 treating dividends as extra money, 12 prediction markets, 13 shortcuts.")
bad=re.compile(r"[\u2013\u2014]|free money|free cash|claim your|you're owed|\b\d{3}-\d{3}-\d{4}|quietly|crucial|dive into|unlock|navigate|nobody tells|\beveryone\b",re.I)
import hashlib,html
for k,v in C.items():
    v['tl']=len(v['cap']); h=re.sub(r'<style.*?</style>|<[^>]+>',' ',html.unescape(open('h/'+v['file']+'.html').read()),flags=re.S)
    for n,x in (('cap',v['cap']),('fc',v['fc']),('ig',v['ig']),('card',h),('rep',v['rep'])):
        for m in bad.finditer(x): print('HIT',k,n,x[max(0,m.start()-30):m.end()+20])
    if len(v['ig'])>2200: print('IG LONG',k,len(v['ig']))
    print(k,len(v['cap']),len(v['ig']),repr(v['fc'][-60:]))
    open(f't/{k}.txt','w').write(v['cap'])
    if v['ig']: open(f't/{k}.ig.txt','w').write(v['ig'])
json.dump(C,open('caps.json','w'),ensure_ascii=False,indent=1)
