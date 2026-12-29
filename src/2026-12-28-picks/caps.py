src=open('../2026-12-23-chat20/caps.py').read(); exec(src[:src.index("add('TW-20261223")])
G=json.load(open('/home/claude/b1228/orig.json'));T='TW-20261228-RER-';S='TW-20261228-SLT-';R='RJ-20261228-RER-'
def old(k,opening,skip=1,rep=(),end=None):
    t=re.split(r'\n\n#thew|\n\nP\.S\.|\n\nR\.J\. Weiss, CFP',G[k]['text'])[0].strip().split('\n\n')[skip:]
    if end: t=t[:end]
    t='\n\n'.join(t)
    t=re.sub(r'^[^\w\s"$]+\s*','',t)
    for a,b in rep:
        assert a in t,(k,a[:50]);t=t.replace(a,b)
    return opening.strip()+'\n\n'+t.strip()
add(T+'LOOP','roth',"""💡 The new 401(k) limits start this month, and the biggest one is $75,000. That's the most that can go into one person's 401(k) in 2027, counting your money and your employer's.

Most people only know the smaller limit. You can put in $25,500 of your own pay. But some plans let you add more after that, with money you've already paid tax on.

Then you convert that extra money to Roth. People call it the mega backdoor Roth. It's how somebody who earns too much for a Roth IRA can still get a lot of money into a Roth.

In 2027, you can't put money straight into a Roth IRA once your income passes $260,000 if you're married or $173,000 if you're single. The 401(k) version has no income limit.

If you put in the full $25,500 as Roth and your employer adds nothing, there's $49,500 of room left. A match counts toward the $75,000, so it cuts that room dollar for dollar.

At 50 or older, you can add $8,500 on top. If you turn 60, 61, 62, or 63 in 2027, it's $11,750. If you made more than $155,000 at that job in 2026, those extra dollars have to go in as Roth.

Convert soon after each deposit. Any growth before you convert gets taxed.

Your plan has to allow it, and many don't. Call the benefits line and ask two things. Can I make after-tax contributions? Can I convert them to Roth while I still work here?

This comes after the basics. Get the match, pay off high-rate debt, and have an emergency fund first. And you don't have to fill it. A few thousand dollars a year in a Roth still adds up over time.""",
"One thing that surprises people: after-tax and Roth aren't the same thing in a 401(k). After-tax money isn't Roth until you convert it. Does your plan let you do both steps?",
'(To "Is this legal?") Yes. IRS rules let you split a payout so the after-tax part goes to a Roth. The plan has to allow it, and you still get a tax form for the conversion.',
'(To "My plan says highly paid workers can\'t.") That happens. Plans have to pass a yearly test so high earners don\'t get too much of the benefit, and some plans cap or return the extra. Ask HR what your limit is before you set it up.',
"The 401(k) loophole called the mega backdoor Roth, 2027. A Roth IRA tops out at $7,500 and closes above $260,000 of income married or $173,000 single. A 401(k) can take $75,000 in all: $25,500 of regular contributions and $49,500 of after-tax money converted to Roth. Age 50 and older can add $8,500, or $11,750 at 60 to 63.")
add(T+'LEND','family',"""🏡 The average 30-year mortgage was 7.21% last week. If you have savings, you can lend your child the same money at 5.36% and stay within the IRS rules.

Every month, the IRS puts out the lowest rate you can charge family without part of the loan counting as a gift. For a loan longer than nine years made in January 2027, it's 5.36%.

On a $400,000 loan over 30 years, your child would pay about $482 less a month. Over the whole loan, that's about $173,000 less in interest. And the interest they do pay goes to you, not a bank.

It has to be a real loan. You both sign a note with a payment schedule. You charge at least the IRS rate for the month you make it. You record it against the house, so your child can deduct the interest if they itemize. And you report the interest as income.

The rate you lock in stays the same for the life of the loan, even if IRS rates go up later.

There's a real trade-off. Your money is tied up for years. If your child loses a job, you're the one who decides what happens next, and that can be hard on a family. Any payment you forgive counts as a gift.

If you have more than one child, tell the others, and put in your will what happens to the loan if you die before it's paid off.

Have a real estate attorney write up the note and record it. It costs far less than fixing it later.""",
"The part families skip is recording the loan with the county. Without that, your child can't deduct the interest. If you could do this for one of your kids, would you, or would you worry about the family side of it?",
'(To "Can I just charge 0%?") You can, but on a loan this big the IRS treats the interest you skipped as a gift, and you may owe tax on interest you never got. Charging the IRS rate avoids that.',
'(To "What if my child stops paying?") You have the same rights as any lender if it\'s recorded, including foreclosure. Most parents would never do that, so only lend what you could live without.',
"How to lend your child a mortgage. On a $400,000, 30-year loan, the bank charges 7.21% and $2,718 a month. A family loan at the IRS rate of 5.36% is $2,236 a month, saving $482 a month and about $173,000 of interest. Sign a note, charge the IRS rate, record it, and report the interest.")
add(T+'YEAR','retirement',"""⏳ If you've told yourself "just one more year" more than once, it helps to put a price on both sides. One side is easy to count. The other one isn't.

Start with the money. Say you and your spouse have $1 million saved. You work one more year, put in $40,000, and your savings grow 5%. You'd end up with about $90,000 more.

What does $90,000 buy you in retirement? If you take out 4% a year, it's about $300 a month. That's real money, but for most people with $1 million, it doesn't change how they live.

Now the other side. It costs you one year, and it comes from the front of your retirement, when you're most likely to feel good and want to go places. Nobody can promise you the same health at 70 that you have at 64.

Your spouse is on the same clock. A year you wait is a year they wait, too.

There are good reasons to keep working. If you're short on savings, one more year helps in two ways, because you add money and have one less year to pay for. If you're not 65 yet, the health plan at work could be worth more than the $300 a month. And some people just like their job.

The trouble is when the reason keeps changing. The market is down, so you wait. Then there's a bonus coming, so you wait again.

Try this. Write down what would have to be true for you to stop. If it's already true, that tells you something.""",
"The health plan is the piece that changes the answer most. If you leave before 65, you pay for your own until Medicare starts, and that can cost more than the extra year brings in. Are you in a one more year loop, or did you finally call it?",
'(To "I love my job, why would I stop?") Then don\'t. This is for people who are ready to go and keep putting it off because of the number.',
'(To "We have $400,000, not $1 million.") Then another year is likely to matter more for you. The $40,000 you add is a bigger share of what you have, and it\'s one less year your savings has to cover.',
"How to weigh a year of work against a year retired. An example with $1 million saved: one more year adds about $90,000, from $40,000 of savings and $50,000 of growth, or about $300 a month to spend. It costs one year of time, when health isn't promised and big trips wait.")
add(T+'SSINC','socialsecurity',old('14SSINC',"""📊 If you turn 62 this year, this table shows about what Social Security would pay you, whether you've averaged $30,000 or $200,000. The dots show how much more you'd get by waiting.""",1,[("dots show how much claim age changes it.","")] if 0 else [("The dots also creep right more slowly as pay rises. ","Your check doesn't grow as fast as your pay. ")]),
"One thing that trips up the math: it's your 35 best years, not your last few. If you worked fewer than 35, the missing years count as zero. How many years do you have so far?",
'(To "I was born in 1958. Is this my number?") It\'ll be close, but not exact. Your formula was set the year you turned 62, and your full retirement age is a little under 67. Your Social Security statement has your real number.',
'(To "Do I have to wait until 70?") No. If you need the money, or your health isn\'t good, taking it earlier can be the right call. If you\'re married and you earned more, waiting also raises what your spouse could get after you die.',
"Your Social Security check at every income from $30,000 to $200,000, for someone turning 62 in 2027. At $30,000: $1,104 at 62, $1,577 at 67, $1,955 at 70. At $100,000: $2,380, $3,400, $4,216. Near $180,000 and up: $3,076, $4,395, $5,449.")
add(T+'DEBT','estate',old('15DEBT',"""🧾 If a bill comes in your mom's name after she dies, you probably don't owe it. There are only a few ways her debt becomes yours, and the card marks each one in red.""",1,[("A few ways a family member ends up owing, and the card marks each one in red.","")] if 0 else [("There are a few ways a family member ends up owing, and the card marks each one in red.","Here's when a family member can owe."),("the first thing to know","the first thing to know")] if 0 else [("There are a few ways a family member ends up owing, and the card marks each one in red.","So when can a family member owe?")]),
"The question I'd ask first is whose name is on the account. An authorized user usually doesn't owe. A joint holder does. Has a collector ever called you about a parent's bill?",
'(To "They told me I have to pay my dad\'s credit card.") If you didn\'t co-sign and weren\'t a joint holder, ask them to send proof in writing. The FTC says collectors can\'t mislead you into thinking you owe it. Don\'t make a small payment just to end the call.',
'(To "What about my mom\'s nursing home bill?") Usually it\'s her estate, unless you signed as responsible for paying. A number of states also have old laws that can make adult children pay for a parent\'s care. They\'re rarely used, but check yours.',
"7 debts a parent leaves and who still owes each. A credit card in her name: no one. A joint card: the other holder. A car loan or mortgage: a co-signer. Medical bills: her spouse in some states. Federal student loans: no one. Debts in a community property state: her spouse, maybe.")
add(T+'LOAN','college',old('16LOAN',"""🎓 If you have a kid starting college in fall 2027, the loan rules are different from the ones you may remember. The biggest change is for parents, who can no longer borrow whatever the school costs.""",2,[("The biggest change for parents: a Parent PLUS loan now stops","A Parent PLUS loan now stops")]),
"The number to check first is the gap. Take what the school charges, subtract aid and your savings, and see if it fits under $20,000 a year. Would it for the schools on your list?",
'(To "My daughter is already in college. Does this hit us?") If she was enrolled and had a federal loan for that program by June 30, 2026, the old limits last for up to three more school years, or until she finishes, for her and for you. If she changes programs, the new limits start.',
'(To "I\'m on SAVE. What do I do?") Pick a new plan before the deadline in your notice. You get at least 90 days. If you don\'t choose, you\'re put in a standard plan, and that payment is usually higher.',
"Every federal student loan rule that changed in 2026. Parent PLUS: $20,000 a year and $65,000 total per child. Graduate: $20,500 a year, $100,000 total. Professional: $50,000 a year, $200,000 total. Lifetime cap $257,500. Two repayment plans for new loans. SAVE ended. Income-driven forgiveness is taxable again.")
add(T+'MORT','homeowners',old('17MORT',"""🏠 If you have a 30-year mortgage, adding $50 to each payment could finish it more than two years early. You don't need a big check to do it.""",2,[("There's a different way I tend to like: add a little to every payment, and raise it a little every year.","Here's the way I like to do it. Add a little to every payment, and raise it a little every year."),("the national average in Freddie Mac's survey for the week of November 25","the national average in Freddie Mac's December 24 survey")]),
"If your rate is a lot lower than 7.21%, the savings are smaller, and the same money may do more somewhere else. What's your rate?",
'(To "My rate is 3%. Should I do this?") Probably not first. A high-yield savings account may pay you more than 3% right now, and you can still get to that money. Paying it off early at 3% is more about peace of mind.',
'(To "How do I make sure it goes to principal?") Most lenders have a box for extra principal when you pay online. Check the next statement. The balance should drop by the regular amount plus your extra.',
"What $10 to $250 extra a month does to a $300,000, 30-year mortgage at 7.21%. $10: 6 months sooner, $8,900 saved. $50: 2 years 4 months, $40,600. $100: 4 years 3 months, $73,100. $250: 8 years 5 months, $141,800. Raising the extra by $50 a month each year: 11 years 2 months, $161,700.")
add(T+'W12','retirement',"""📋 If you plan to retire in the next year, the order matters as much as the list. Some of these have deadlines, and a few can't be fixed later.

Start with your spending and a date. You can't check anything else until you know what a month costs you.

Then price health coverage. If you'll stop before 65, you need a plan for the gap. Leaving a job lets you sign up for a Marketplace plan, but you usually have only 60 days.

Look at your Social Security record while you still have time to fix mistakes. A missing year of pay can lower your check for life.

If you have a pension, get the choices in writing and ask what your spouse keeps if you die first. For most plans, you can't change it once the checks start.

Try living on your retirement budget for one real month. You'll learn more from that than from a spreadsheet.

If you're 65 or close, sign up for Medicare up to three months before you need it. You can apply for Social Security up to four months before you want it to start. If you've been putting money in an HSA, stop six months before you sign up for Medicare past 65, because Part A can reach back.

Before you give notice, ask when your bonus pays and when your stock or match becomes yours. Leaving a few weeks early can cost you a lot.

And one that catches people. Medicare sets your premium from your tax return two years back. If you made good money your last few years, you could pay extra. Retiring is one of the reasons you can ask them to lower it, using Form SSA-44.""",
"The month people skip is number 6, the test month. Move your paycheck to savings and live on what you'd have. Has anybody here tried it, and what surprised you?",
'(To "I\'m retiring in 4 months. Is it too late?") No. Do health coverage, Medicare, and the pension choice first, because those have deadlines. The rest can happen after your last day if it has to.',
'(To "What does Form SSA-44 do?") It asks Social Security to use your lower income now instead of your return from two years ago. Stopping work is on the list of reasons. You\'ll need something from your employer that shows your last day.',
"Retiring within 12 months, and what to do each month. 12: add up spending and pick a date. 11: health coverage. 10: high-rate debt and cash. 9: Social Security record. 8: pension choices. 7: which account first. 6: test your budget. 5: the house. 4: will and beneficiaries. 3: Medicare and Social Security. 2: give notice. 1: withdrawals and tax withholding.")
add(T+'TAX8','taxes',"""💸 The tax return you file this spring has eight changes on it, and three of them only matter if you're over a certain age. The rest are for everybody.

The biggest one for retirees is the $6,000 senior deduction. It's for each person who was 65 or older by the end of 2026. If you're married and both of you are 65, it's $12,000, but you have to file together.

It shrinks as your income goes up. If you're single, it starts to shrink at $75,000. For a couple, it's $150,000. A single person with $85,000 of income gets $5,400.

You get it on top of the extra deduction for being 65, which is $2,050 if you're single and $1,650 for each spouse if you're married.

Social Security is still taxed the way it was. The senior deduction is what passed instead, and it ends after 2028.

If you're still working and turned 60 to 63 in 2026, you could put $35,750 into a 401(k). At 50 to 59, or 64 and older, it was $32,500. If you made more than $150,000 at that job in 2025, the extra part had to go in as Roth.

Everybody gets a bigger standard deduction, $32,200 for a couple and $16,100 if you're single. And you can now deduct up to $1,000 of cash gifts to charity, or $2,000 for a couple, without itemizing. That's new for 2026.

Four of these don't last. Car loan interest, tips, overtime, and the senior deduction end after 2028. The bigger state and local tax cap goes back down after 2029.""",
"If you use a tax preparer, bring your charity receipts this year even if you never itemize. That $1,000 is new, and it's easy to forget. Which of these eight will be on your return?",
'(To "I\'m 65 and my wife is 62. Do we get $12,000?") No, you\'d get $6,000, for you. You can still file together, and the $150,000 line for couples is the one that counts.',
'(To "Does the $6,000 make my Social Security tax-free?") Not exactly. The formula for taxing benefits didn\'t change. The deduction lowers the income you pay tax on, and for a lot of retirees that brings the bill to zero.',
"8 tax changes in 2026 for filers over 55. 1: $6,000 senior deduction. 2: $35,750 401(k) limit at 60 to 63. 3: Roth catch-ups if 2025 wages topped $150,000. 4: $32,200 joint standard deduction. 5: $40,400 state and local tax cap. 6: car loan interest to $10,000. 7: tips and overtime to $25,000. 8: $2,000 joint charity deduction without itemizing.")
add(T+'ST13','taxes',old('20ST13',"""🗺️ Before you take money out of an IRA this year, check what your state takes. In 13 states, it's nothing.""",1,[("The 13 states that don't tax IRA and 401(k) withdrawals at all are the same 13 as last month.\n\n","")] )+"""\n\nTwo states finished phasing in their breaks for 2026. In Connecticut, retirees under the income line can now deduct all of an IRA withdrawal, up from 75%. Michigan's deduction no longer depends on the year you were born.""",
"Before you move for taxes, add up the whole bill. A state with no income tax can have high property or sales taxes. Would you move to save on this, or is family what keeps you where you are?",
'(To "My state taxes it like wages. Is there any way around it?") A few of those states have a break for older people on any kind of income, so look for that on the return. You can also spread withdrawals over more years so less is taxed at the top rate.',
'(To "I worked in New York and moved to Florida. Who taxes my 401(k)?") Florida, which has no income tax. Federal law stops your old state from taxing retirement money after you move, as long as you really live in the new state.',
"13 states that don't tax your IRA and 401(k) withdrawals: Alaska, Florida, Illinois, Iowa at 55 and older, Mississippi and Pennsylvania if retired, Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington, and Wyoming. 21 more give a limited break and 16 tax it like wages. Tax year 2026.")
add(T+'ACC9','taxes',old('21ACC9',"""📊 Each account you own sends you a tax bill at a different time. If you know when, you can pick which one to put money in, and which one to take it out of first.""",1),
"If you have both a 401(k) and a Roth, you get to choose how much tax you pay each year in retirement. How many of these nine do you have?",
'(To "Why is the HSA the only one with no tax?") You skip tax going in, while it grows, and when you spend it on medical bills. You need a high-deductible health plan to put money in. You can save your receipts and pay yourself back years later.',
'(To "What happens to a brokerage account when I die?") Your heirs usually get a fresh starting price, so the growth during your life isn\'t taxed. That makes it a good one to leave to your kids, and an IRA a good one to spend.',
"How 9 accounts get taxed going in, while they grow, and coming out: 401(k), Roth 401(k), IRA, Roth IRA, spousal IRA, HSA, 529 plan, Trump Account, and brokerage. Only the HSA has no tax at any step, when it's spent on medical bills.")
add(T+'DIV','socialsecurity',old('22DIV',"""⏳ If you were married 10 years or more and then divorced, you may be able to collect on your ex's record. How much, and when, changes the day your ex dies.""",1),
"Your ex won't get a letter about it, and it doesn't lower their check. You'll need your marriage and divorce papers. Did anybody tell you about this when you got divorced?",
'(To "He remarried. Can I still get it?") Yes. His new marriage doesn\'t matter. Yours does. If you\'re unmarried and were married to him for at least 10 years, you can apply once you\'re both 62.',
'(To "I was married 9 years and 8 months.") It has to be 10 years, up to the date the divorce was final. If you\'re close and not divorced yet, ask your attorney about the date before you sign.',
"Divorced spousal vs. survivor benefits, on an ex's $2,600 benefit. Ex alive: from age 62, up to $1,300 a month, or $845 at 62, and remarrying usually ends it. Ex died: from age 60, up to $2,600 a month, or $1,859 at 60, and you keep it if you remarry at 60 or later. Both need a 10-year marriage.")
add(T+'CHILD','estate',old('23CHILD',"""🏦 You add your daughter to your checking account so she can help with the bills. When you die, that account is hers, no matter what your will says.""",1),
"The easy fix is at the bank, not the lawyer's office. Ask them who's an owner, who's a signer, and who's named to get it when you die. When did you last check yours?",
'(To "My daughter will split it with her brothers.") She may want to. But it\'s legally hers, so if she\'s sued, gets divorced, or dies first, it may not get there. And if she gives them a big share, she may have to file a gift tax form.',
'(To "Can I just take her off?") Usually she has to agree, because she\'s an owner. The simple way is often to open a new account in your name, name all your kids to get it when you die, and move the money.',
"Why putting one child on your bank account overrides your will. You wanted help with bills, a fair split, and your will in charge. A joint account makes your child an owner now, gives it all to that child when you die, and never goes through the will. Use a power of attorney and a payable-on-death form instead.")
add(T+'MCAID','medicaid',"""🩺 A new Medicaid rule started January 1. If somebody in your family is 19 to 64 and got covered when your state expanded Medicaid, they may have to show 80 hours a month of work or something like it.

It doesn't touch Medicare. It doesn't cover anybody 65 or older. And it isn't for people who get Medicaid because of a disability or for nursing home care.

The 80 hours can be a job, job training, or volunteering, or a mix. Going to school at least half-time counts by itself. So does earning $580 a month.

The checks happen when you apply and when you renew. For most people in this group, renewals now come every six months. They used to come once a year.

If the state can't confirm it, you'll get a letter, and you have 30 days to answer. That letter is the thing to watch for.

A lot of people don't have to do the hours. Parents of a child 13 or younger are exempt. So are caregivers for a disabled person, people too sick to work, pregnant women, and veterans rated totally disabled. But the state may not know that about you, so be ready to show it.

Most states have said they won't end anybody's coverage over the hours until July. The clock on renewals is already running, though, so don't wait.

If you do lose it, you can apply again anytime.

If you help a parent, a brother, or an adult child with their mail, ask if anything has come from the Medicaid office. And make sure the state has the right address.""",
"The first thing I'd do is check the address on file. A lot of people lose coverage because a letter went to an old apartment. Has your state sent anything yet?",
'(To "I\'m 62 and retired early. Does this count me?") If you\'re on Medicaid through the expansion, yes, until you turn 65. Look at the exemptions first. A health problem that keeps you from working is one of them.',
'(To "Does this affect my mom in a nursing home?") No. She\'s covered under different rules, and nobody 65 or older has to do this.',
"Medicaid in 2026 vs. 2027 for expansion adults 19 to 64. In 2027: 80 hours a month of work, training, volunteering, or half-time school, or $580 a month of pay. New applicants show 1 to 3 months. Checks every 6 months for most. 30 days to answer a notice. Parents of a child 13 or younger and others are exempt.")
add(T+'SP','investing',old('25SP',"""📈 Find the year you were born. That row shows what $100 a month in the S&P 500 would have turned into by the end of 2025, if somebody had started it for you as a baby.""",1),
"The column I'd look at is the one in 2025 dollars, because $100 in 1950 was a lot of money. What year were you born, and what does your row say?",
'(To "Nobody could have done this in 1945.") Right. There was no fund to buy back then. It uses the index\'s own returns to show what time does, with no fees or taxes taken out.',
'(To "Should I do this for my grandkids?") It doesn\'t have to be $100. The years matter more than the amount. Just know the next 50 years won\'t look like the last 50, and your own retirement comes first.',
"What if someone had put $100 a month in the S&P 500 for you the year you were born? A backtest, not a forecast. Born 1945: $65.1 million. 1955: $17.1 million. 1965: $7.20 million. 1975: $3.16 million. 1985: $827,000. 1990: $446,000. All at the end of 2025, with dividends, before fees and taxes.",1)
add(S+'RMD','retirement',"""📅 If you were born in 1953, you turned 73 last year, and the IRS wants its first withdrawal. If you haven't taken it yet, your last day is April 1, 2027.

An RMD, or required minimum distribution, is the amount you have to take out of a retirement account each year once you reach a certain age. For you, that's 73.

The first one is special. You get until April 1 of the next year. Every one after that is due by December 31.

That extra time has a catch. Your 2027 withdrawal is due by December 31, 2027. So if you waited on the first one, you take two this year, and both count as 2027 income.

Say you had $500,000 in an IRA at the end of 2025, and the same at the end of 2026. The first withdrawal is $18,868. The second is $19,608. Together, you'd add $38,476 to your income in one year.

That can push some of your money into a higher bracket. It can make more of your Social Security taxable. And Medicare looks back two years, so your 2027 income decides whether you pay extra in 2029.

You can't undo the wait now, but you can plan for it. Set aside money for the tax, or have some withheld. Hold off on other big income this year, like a Roth conversion. And if you give to charity, you can send money straight from your IRA. It counts toward the RMD, and you don't pay tax on it.

If you have several IRAs, you can add them up and take it all from one. Each old 401(k) needs its own withdrawal. If you still work there, most plans let you wait on that one.

Don't miss it. The penalty is 25% of what you should have taken, or 10% if you fix it in time.""",
"The balance to use for the first one is from December 31, 2025, not last month. Your IRA company can tell you the number. Did you take yours last year, or are you doing two in 2027?",
'(To "I was born in 1954. Is this me?") Not yet. You turn 73 in 2027, so your first one is for this year. If you take it by December 31, 2027, you won\'t have to double up in 2028.',
'(To "Can I put it back in a Roth?") Not the RMD itself. You can\'t roll it over or convert it. Once you\'ve taken it, you can convert other IRA money if you want to pay the tax.',
"Who must take a first RMD by April 1, 2027. If you were born in 1953 and turned 73 in 2026: IRAs yes, old 401(k)s yes, a 401(k) where you still work usually no, Roth accounts no. The catch: with $500,000, you take $18,868 by April 1 and $19,608 by December 31, both 2027 income, for $38,476.")
add(S+'KID','taxes',"""👨‍👩‍👧 Your kid had a job last year, or left for college, or turned 18. Can you still claim them? For most parents of an 18-year-old or a full-time student, yes.

It goes by how old they were on December 31, 2026.

At 16 or younger, you may get the full child tax credit, up to $2,200. The year they turn 17, that drops to $500, even if nothing else changed.

At 17 or 18, you can usually still claim them. They have to have lived with you for more than half the year, and they can't have paid for more than half of their own costs.

From 19 to 23, they have to be a full-time student during some part of five months of the year. The months don't have to be in a row. Living in a dorm counts as living with you, as long as they're coming back.

At 24, or if they're not in school, it gets harder. You can claim them only if they made less than $5,300 in 2026 and you paid more than half of what it cost to support them.

If your child is permanently and totally disabled, there's no age limit.

A summer job doesn't stop you. What matters for a student is whether they paid for more than half of their own costs, not how much they earned.

If your kid files their own return to get back the tax from that job, they need to check the box that says somebody can claim them. If they don't, the IRS can reject your return. So talk before either of you files.

If you pay for college, claiming them also matters for the college tax credits, which can be worth up to $2,500.""",
"Most of the trouble starts when the kid files first, on a phone, in January. Does yours file on their own yet?",
'(To "My son made $15,000 and he\'s 20 and in college. Can I claim him?") Likely yes. If he was a full-time student for part of five months, lived with you when he wasn\'t at school, and didn\'t pay for more than half of his own costs, his pay doesn\'t matter.',
'(To "My ex and I both want to claim her.") Usually it\'s the parent she slept at most nights in 2026. That parent can sign Form 8332 to let the other one take the child tax credit. If you both claim her, the IRS will sort it out, and it\'s slow.',
"Can you still claim a kid on 2026 taxes, by age on December 31, 2026. 16 or younger: yes, up to $2,200. 17 or 18: yes, $500. 19 to 23 and a full-time student: yes, $500. 24 or older or not in school: only if they made under $5,300 and you paid more than half their costs. Any age and disabled: yes.")
add(S+'SNAP','snap',"""🛒 If you're between 55 and 64 and get SNAP, the food program that used to be called food stamps, you may now have to work for it. A law passed in 2025 raised the age from 54 to 64.

Without an exemption, you need 80 hours a month of work, job training, or volunteering. If you don't have the hours, you can only get SNAP for three months in three years.

But a lot of people this age are exempt, and many don't know it. The card has the list.

The big one is your health. If a condition keeps you from working, that counts. If you get SSI or Social Security disability, that shows it. If you don't, a note from a doctor, a nurse, or a social worker can work.

You're also exempt if you live with a child under 14 on your SNAP case, or if you take care of somebody who can't care for themselves. A husband with dementia is a good example.

If you already work 30 hours a week, or earn at least $217.50 a week, you're done.

Two groups lost their automatic pass. Being a veteran or not having a home used to exempt you. Now you need another reason on the list.

Your state decides what proof it takes, so ask before you go get papers. And don't wait for them to ask you. The office has to check for exemptions when you apply and when you renew, but it only knows what you tell it.

At 65, the rule stops. Retirement checks from Social Security don't exempt you before then.

If you've already been cut off, call. If you meet an exemption now, you can get back on.""",
"If you help a parent or a neighbor with their paperwork, ask if their SNAP letter says anything about hours or a time limit. Do you know somebody 55 to 64 who got one?",
'(To "I\'m 61 and retired. Why do I have to do this?") Retired doesn\'t count as an exemption, even if you get Social Security at 62. Look at the health line first. If you can\'t work because of a condition, tell the office and ask what note they need.',
'(To "Does babysitting my grandkids count?") If a grandchild under 14 lives with you and is on your SNAP case, you\'re exempt. If you care for a child under 6, that can count, too. Watching them at their own house a few days a week usually doesn\'t.',
"Who is exempt from SNAP's work rule from 55 to 64, and proof that can work. A health problem: award letter or medical note. A child under 14 on your case. Caring for someone. Working 30 hours or earning $217.50 a week. Unemployment. Treatment program. School half-time. Tribal members. Veterans and homeless people are no longer exempt automatically.")
add('TW-20261228-CHT-EBIKE','family',"""🚲 An e-bike can save your family real money. It can also put a 12-year-old in traffic at 20 miles an hour, and in most states, that's legal.

Start with the money. AAA says an average new car costs $12,863 a year to own and drive. If an e-bike gets a teenager to school and practice, or lets you skip a second car, that's a big savings.

The other side is safety. Emergency rooms saw about 59,200 e-bike injuries in 2024. Two years earlier, it was 26,800.

The table has every state's rules for 2027. Most states sort e-bikes by speed. The slower ones stop helping at 20 miles an hour. The faster ones go up to 28.

For the slower ones, 41 states have no minimum age at all. For the faster ones, most say 16.

Three states change this year. Illinois now says 15 for the slower bikes. Oregon dropped to 14 for bikes that only help when you pedal. In Utah, starting May 5, kids 8 to 15 will need an adult along or a safety certificate.

New Jersey is the strictest. You need a license and registration, and nobody under 15 can ride.

One more thing to check before you buy. Some bikes sold as e-bikes go faster than 28. In many states, that's a motorcycle, and it needs a license and insurance. Your homeowners policy may not cover a crash on one either.

If your kid has one, or wants one, I'd do three things. Get a real helmet, even if your state doesn't make you. Ride the route with them first. And check your city's rules, because a lot of towns are stricter than the state.""",
"The law tells you when a kid can ride. It doesn't tell you when they're ready. What age would you let your kid or grandkid ride one on the street?",
'(To "These things are everywhere and nobody follows the rules.") That\'s a big part of why towns are adding their own. If you\'re buying one, look for the label that shows the class and top speed. No label is a warning sign.',
'(To "Does my insurance cover it?") Don\'t assume it does. Many homeowners policies leave out anything with a motor. Call and ask two things: is the bike covered if it\'s stolen, and are we covered if our kid hurts somebody.',
"E-bike laws in every state for 2027: the youngest age to ride a slow e-bike (20 mph) or a fast one (28 mph), and who needs a helmet. 41 states have no minimum age for slow ones. Most say 16 for fast ones. New Jersey needs a license. E-bike ER visits: 26,800 in 2022, 59,200 in 2024.",1)
# ---- RJ
add(R+'NET','savings',old('26NET',"""📶 A cheaper phone plan can work just as well as the one you have, if it uses the same towers. So before you switch, find out whose towers they are.""",1,[("Seven carriers readers asked about are left off: Tracfone, Xfinity Mobile, Google Fi Wireless, Tello, US Mobile, PureTalk, and Boost Mobile. Their own sites did not clearly state the network when I checked on November 23.","Seven are left off because their own sites didn't clearly name the network: Tracfone, Xfinity Mobile, Google Fi Wireless, Tello, US Mobile, PureTalk, and Boost Mobile.")]),
"One thing the map won't show you: when a tower is busy, some cheaper plans slow down first. Ask about that before you switch. Which one are you on, and how is it at your house?",
'(To "Can I try it before I switch?") Often, yes. Several carriers let you test the network on a second line for a few weeks if your phone is unlocked. Do that at home and at work first.',
'(To "Will I lose my number?") No. You can take it with you. Don\'t cancel your old plan first. Start the new one and let them move the number.',
"Which network your budget phone carrier runs on. Verizon: Visible, Total Wireless, Straight Talk, Spectrum Mobile. T-Mobile: Mint Mobile, Metro. AT&T: Cricket. AT&T and T-Mobile: Consumer Cellular.")
add(R+'ENER','savings',old('27ENER',"""🏠 January is when the big heating bill shows up. A few habits bring it down, a couple push it up, and some of the advice you've heard isn't true.""",1),
"If you only do one thing this weekend, hold your hand near the windows, the doors, and the attic hatch on a windy day. Where does your house leak?",
'(To "Doesn\'t it cost more to heat the house back up?") No. The Department of Energy says you save the whole time the house is cooler, and that beats what it takes to warm it back up. If you have a heat pump, use a smart thermostat made for one.',
'(To "Is a heat pump water heater worth it?") If your tank is dying and you have electric hot water, it\'s worth pricing. It costs more up front. Check your utility for a rebate, and make sure you have the space, because it needs air around it.',
"What cuts your energy bill and what raises it. Cuts: seal leaks and insulate 15%, turn it down 8 hours a day up to 10%, smart thermostat $50, LEDs 75% less power, cold wash, heat pump water heater $550 a year. Raises: things left plugged in up to $100, a dirty filter. Four myths, including the quick cycle.")
add(R+'USED','savings',old('28USED',"""🚗 If you're buying a used car, how long it's been on the lot can help you. A dealer with a car that's sat for four months wants it gone.""",0),
"You can usually see how long a car has been listed on the big shopping sites. Ask, too. Did you ever get a better price because a car had been sitting?",
'(To "Why does nobody want these?") It\'s not always the car. Some are priced too high, some are new types of vehicles buyers aren\'t sure about, and some just have too many on the lot.',
'(To "Should I buy a used EV?") The fast sales say a lot of people are. Before you do, ask for a battery health report, check what\'s left on the battery warranty, and figure out where you\'d charge it.',
"The 25 fastest-selling and 25 slowest-selling used cars, October 2026, by average days on the market. Fastest: Audi A4 allroad 33.7, Lexus RX 450h+ 35.0, Audi Q4 Sportback e-tron 36.3. Slowest: Cadillac Escalade IQ 134.3, Ford Escape Plug-In Hybrid 127.3, Lincoln Corsair hybrid 114.0. All used cars: 59.5.",1)
add(R+'CARD','savings',"""💳 You have an old credit card you never use, and you want to close it. You've probably heard it'll hurt your score because it's your oldest one. That isn't the main reason.

When you close a card in good standing, it can stay on your credit report for up to 10 years. So you don't lose that history right away.

What you do lose is the credit limit. A big part of your score is how much of your credit you're using. When a limit goes away, that number goes up, even though you didn't spend a dollar more.

Here's an example. You have two cards. The old one has a $6,000 limit and the other has $4,000. You owe $3,000. You're using 30% of your credit. Close the old card, and that same $3,000 is now 75%.

If you pay your cards off, this mostly goes away. With nothing owed, you're at 0% before and 0% after.

If the card has a yearly fee, call and ask to switch to one that doesn't. A lot of banks will let you keep the same account and limit. If there's no fee, you can also just leave it open and put one small bill on it, so they don't close it for you.

The time to be careful is right before a loan. If you'll apply for a mortgage or a car loan in the next few months, leave it alone until that's done.

Sometimes closing it is still right. If a card tempts you to spend, or you're splitting up with somebody whose name is on it, that matters more than a few points.""",
"The bank can also close a card you never use, without asking you first. One small charge every few months usually keeps it open. How old is your oldest card?",
'(To "I closed mine and my score dropped 40 points.") If you owe money on your other cards, that\'s likely why. Pay them down and it usually comes back within a month or two, because the bureaus get new balances every month.',
'(To "Does my score count the card\'s age after I close it?") With FICO, yes. A closed card in good standing keeps counting while it\'s on your report, which can be up to 10 years.',
"What actually hurts your score when you close your oldest card. Before: $6,000 and $4,000 limits, $3,000 owed, 30% of credit used. After closing the $6,000 card: 75% used. A closed card can stay on your report up to 10 years. If you owe nothing, closing it usually does little.")
add(R+'WAL','savings',old('30WAL',"""🔒 Your wallet is gone. Do you know which cards were in it, or what number to call? If you don't, take 10 minutes today and write it down.""",2,[("Frozen credit is useless if you cannot lift it when you need to.","You'll need them to lift the freeze when you apply for a loan."),("IdentityTheft dot gov will build you a personalized recovery plan. That is the government site, and it is free.","the FTC has an identity theft site that builds a recovery plan for you. It doesn't cost anything."),("Save the small stuff too. Transit passes, pharmacy cards, memberships. Individually minor, collectively an hour of your life.\n\n",""),("What is in your wallet right now that you could not replace from memory?","Take out what you don't need, too. Your Social Security card is the first thing I'd leave at home.")]),
"Lay everything in your wallet on the table right now. Is there anything in there you couldn't replace without looking it up?",
'(To "Can I just take a photo of my cards?") I wouldn\'t leave a photo of the whole card on your phone. If somebody gets into your phone, they have everything. The bank\'s name, the last four digits, and the phone number are enough.',
'(To "Do I really need a police report?") If only the wallet is gone, it\'s mostly for your records and your insurance. If somebody uses your name to open accounts, you\'ll want one along with the FTC report.',
"8 things to save before your wallet gets stolen: your list of cards, your bank's fraud line, your driver's license number, your health plan, your car insurance, the small cards, your credit freeze logins, and a spare card at home. If it's gone: lock cards, fraud alert, freeze at all three bureaus, police report.",1)
add(R+'LEASE','savings',old('31LEASE',"""🚗 The lease is $399 a month. The loan is $824. So the lease is cheaper, right? Over three years, on this example, it costs you about $3,700 more.""",1,[("Here is why. The lease","The lease"),("Have you ever come out ahead at the end of a lease, and what made the difference?","Ask for the buyout price before you sign, not when you turn it in.")]),
"The number to ask for is the buyout price. If the car ends up worth more than that, you can buy it and sell it. Did anybody here ever come out ahead at the end of a lease?",
'(To "I always want a new car. What\'s wrong with leasing?") Nothing, if you know what it costs. You\'re paying to always have a newer car under warranty. Just don\'t compare it by the monthly payment alone.',
'(To "What about a longer loan?") A 60- or 72-month loan brings the payment down, but you pay more interest and you can owe more than the car is worth for longer. The same math still works. Add up what you pay, then subtract what the car is worth.',
"The real math on leasing a car, on a $29,500 SUV after 3 years. Lease: $399 a month, $17,364 paid, nothing to keep. Loan: $824 a month, $32,664 paid, a $19,000 car, about $13,664 net. Cash: about $10,500 net. The lease costs about $3,700 more than the loan.")
add(R+'GROC','savings',old('32GROC',"""🛒 If you shop at Kroger, Publix, or Trader Joe's, you're paying more than you would at Walmart. Consumer Reports checked 34 chains to see how much.""",1),
"The cheapest store on the list isn't the cheapest if it's 30 minutes away. Where do you do most of your shopping, and how did it rank?",
'(To "Where is my store?") Consumer Reports only checked chains in six metro areas, so a lot of regional stores aren\'t on it. You can do your own. Write down 15 things you buy every week and price them at two stores.',
'(To "Trader Joe\'s is cheap. This is wrong.") It depends on what you buy. They compared the kinds of things each chain carries, and Trader Joe\'s has fewer of those. Their own snacks and frozen meals can still be a good deal.',
"34 grocery chains ranked against Walmart on price. Cheaper: Costco 21.4%, BJ's 21.0%, Lidl 8.5%, Aldi 8.3%, WinCo 3.3%, H-E-B 0.2%. More: Market Basket 1.2%, Target 5.9%, Kroger 14.8%, Publix 20.3%, Trader Joe's 24.6%, Albertsons 24.8%, Whole Foods 39.7%. Consumer Reports, February 2026.",1)
add(R+'SUBS','savings',old('33SUBS',"""💰 Before you pay for another year of something, start to cancel it. Readers sent in 47 subscriptions where that got them a lower price.""",0,[("This list is user-reported. Every line","I haven't confirmed these with the companies. Every line"),(", and none of it is confirmed by the companies.",".")]),
"January is a good time to do this, because a lot of yearly plans renew now. Which one would you try first?",
'(To "I tried and they just canceled it.") That happens. Some of them don\'t make an offer. If you want it back, wait a week or two, because some send a come-back price by email.',
'(To "Is this fair to do?") You\'re asking for a lower price, and they can say no. Just don\'t start unless you\'re okay losing it.',
"47 subscriptions readers say drop their price when you cancel, not confirmed by the companies. Examples: SiriusXM $1 to $6 a month, Hulu $3.99 for 6 months, Peacock $3 for 3 to 6 months, Walmart+ 50% off a year, New York Times 50% off 1 year, ADT $75 to $40 a month, Adobe Creative Cloud 30% to 40% off.")
add(R+'AIR','savings',"""✈️ Your flight is canceled and the airline offers you a voucher. You don't have to take it. If you don't want the new flight, they have to give you your money back.

That's a federal rule. It covers flights to, from, and inside the United States, and it's true even if you bought a ticket that says nonrefundable.

It isn't only for cancellations. If they change your flight so you'd get there three hours late or more, you can say no and get your money. For an international trip, it's six hours. It works the other way, too, if they move you three hours earlier, or six for international.

If they switch you to a different airport, that counts. So does adding a stop or moving you to a cheaper class of seat.

It doesn't matter why. Weather counts, too. The reason only matters for things like a hotel or meals.

Then there are the smaller ones. If your bag shows up more than 12 hours after a U.S. flight lands, you get the bag fee back, but you have to report it to the airline first. And if you paid for something you didn't get, like Wi-Fi that never worked, you get that back.

The airline has seven business days if you paid by credit card, and 20 days if you paid another way. It's supposed to happen on its own once you turn down the new flight.

The mistake is taking the new flight and asking later. Once you fly it, the ticket refund is gone.

If they say no, ask for it in writing, then file a complaint with the U.S. Department of Transportation. If you paid by card, you can dispute it with your card company, too.""",
"The words that matter at the counter are \"I don't want the new flight. I want a refund.\" Has an airline ever handed you a voucher when you wanted your money?",
'(To "I booked on a travel site. Who pays me?") Whoever charged your card. If that\'s the travel site, they have to send it, and the clock starts once the airline confirms the flight was canceled or changed.',
'(To "My flight was 4 hours late and I took it. Do I get anything?") Not the ticket. That refund is for people who choose not to go. Ask about meals or a hotel if it was the airline\'s fault, and check if the card you paid with has trip delay coverage.',
"6 situations when the airline must refund you if you turn down the new flight: they cancel; you'd arrive 3 hours late on a U.S. flight; 6 hours late on an international flight; they change your airport; your bag is more than 12 hours late (bag fee); you paid for something you didn't get. 7 business days by credit card, 20 days otherwise.",1)
add(R+'PRE','savings',old('35PRE',"""✈️ If you have TSA PreCheck, you may be standing in the slower of two lines. There's another one where you just look at a camera, and it doesn't cost anything extra.""",1,[("\n\nWith the holiday rush coming, this is a quick setting worth changing before your next flight, not at the airport.","\n\nDo it at home before your next trip. It won't help you if you start at the airport.")] if "With the holiday rush coming" in G['35PRE']['text'] else []),
"Open your airline's app and look in your profile for a passport and your PreCheck number. If either is missing, that's why you don't see it. Have you used this lane yet?",
'(To "Is the camera optional?") Yes. TSA says you can say no to the photo and show your ID instead. You won\'t lose your place.',
'(To "What do they do with my picture?") TSA says it deletes the photo and your details within 24 hours of your flight in this program. If that still bothers you, the regular PreCheck line works the way it always has.',
"TSA PreCheck vs. PreCheck Touchless ID. PreCheck: $79.75 for 5 years at IDEMIA, about 200 airports, hand over your ID. Touchless ID: $0 extra, more than 60 airports, a camera checks your face, on Alaska, American, Delta, Southwest, and United. Add your PreCheck number and passport, opt in with each airline, check in on the app.")
add(R+'PW','savings',old('36PW',"""🔐 You swapped an "a" for an @ and an "e" for a 3, and the site said your password was strong. The software thieves use tries that first.""",1,[("Y@nk33sFan looks clever, but swapping letters for look-alike symbols is one of the first tricks cracking tools try. Against","Take Y@nk33sFan. Against"),("Do you use a password manager yet, or the same few passwords everywhere?","Start with your email. If somebody gets into that, they can reset almost everything else.")]),
"If you only fix one today, make it your email. Do you use a password manager, or the same few passwords everywhere?",
'(To "How am I supposed to remember all of these?") You don\'t. A password manager remembers them, and you memorize one long one. The one built into your iPhone or Android phone is a fine place to start.',
'(To "My bank locks me out after five tries. Does this matter?") Yes, because that isn\'t how it usually happens. A company gets hacked, the thief takes the whole password file, and then guesses as long as they want on their own computer.',
"Why your password needs length more than symbols, at 10,000 guesses a second. Password123!: 4 seconds. YankeesFan: 31 seconds. Y@nk33sFan: 2 minutes. YankeesFan1986: 4 hours. Y@nk33sFan1986!: 4 months. Fabulous-Jimmy-Outrank-Dose, four random words: centuries.",1)
add(R+'UPG','savings',"""🏠 If you might sell your house in the next few years, some of the work you're planning could bring the price down. Zillow looked at which features go with homes that sell for less.

The dollar amounts on the card are for a $361,000 home, which is about what a typical U.S. home is worth.

The one that surprises people is making everything plain. Taking out all the personality goes with a price up to 3% lower. That's about $10,830. Buyers still like some color, and darker kitchens did better than all-white ones.

Laminate countertops went with a 2.5% lower price, or about $9,020. Marble floors were close to 2%.

Then there's the bedroom you turn into something else. Most buyers search by number of bedrooms, so when you make one an office or a closet, some people never see your house. Turn a garage into a bedroom, and you give up the 0.9% that a garage usually adds.

Four of these don't have a price attached. A pool rarely pays you back, unless you live where all the neighbors have one. A media room gets fewer views. Bad repairs make buyers wonder what else is wrong. And most buyers can't tell a $3,000 faucet from a $300 one.

Zillow's numbers show what goes together, not what causes it. Homes with laminate counters may be older in other ways, too.

If you're staying for 20 years, do what you like. It's your house. But if you're selling soon, spend the money on fixing what's broken. Move-in ready homes sold for 2.9% more than expected.""",
"Before you start a project, ask a local agent what buyers near you want. It costs nothing, and the answer in Phoenix isn't the answer in Ohio. Which of these twelve is in your house?",
'(To "I love my pool.") Then keep it. This is only about getting your money back. If you use it all summer for ten years, that\'s worth something a sale price doesn\'t show.',
'(To "So should I replace my laminate counters before I sell?") Get a quote first. If new ones cost more than about $9,000 on a house like this one, you may not get it back. Fresh paint and working appliances usually come first.',
"12 upgrades that go with a lower price when you sell, on a $361,000 home. No personality up to $10,830. Laminate counters $9,020. Marble floors about $7,220. Bedroom to office $4,260. Garage to bedroom $3,250. Bedroom to closet $1,800. Metal roof $1,440. All-white kitchen $1,300 or more. Plus a pool, a media room, bad repairs, and designer faucets.")
add(R+'CASH','savings',old('38CASH',"""🔌 If the power went out tonight and the card readers were down, could you buy gas tomorrow? You don't need much cash at home, but you need some.""",0),
"The trick is small bills. A store running on cash may not have change for a hundred. What does the cash in your house actually get used for?",
'(To "I keep thousands at home.") I\'d keep that in the bank. A typical homeowners policy covers only about $200 in cash if it burns or gets stolen, and it doesn\'t earn anything in a drawer.',
'(To "Where should I hide it?") Somewhere dry that you can reach in the dark, and not the bedroom, since that\'s often where a burglar looks first. Tell one person you trust where it is.',
"How much cash to keep at home if the card readers go down, at about 3 days of everyday spending. $1,500 a month: keep $150. $3,000: $300. $4,500: $450. $6,000: $600. $9,000: $900. Mostly $20s and smaller. FEMA says a small amount in small bills. A typical homeowners policy covers about $200 in cash.",1)
add(R+'AMEX','savings',old('39AMEX',"""💳 If you have an Amex Green, Gold, or Platinum card, check your AutoPay this month. On February 1, a setting called Pay Over Time turns on for good, and you won't be able to turn it off.""",1),
"The setting that can cost you is AutoPay. If it says Minimum Payment Due, change it to Statement Balance. What does yours say?",
'(To "I always pay in full. Do I need to do anything?") Just check that AutoPay is set to the full statement balance. If you pay it all by the due date every month, Amex says you won\'t pay interest.',
'(To "Can I opt out?") Not after February 1, on cards that have it. Amex says the option goes away. If you don\'t want a card that can carry a balance, your choice is to pay in full or close it.',
"Amex Pay Over Time gets locked on starting February 1, 2027, for Green, Gold, and Platinum cards that have it. New purchases can carry over. Pay it all on time: no interest. Pay part: interest from the day you bought each thing. Before then, set AutoPay to Statement Balance and pay your statement in full.")
add(R+'SAI','savings',old('40SAI',"""🎓 If you have a kid starting college this fall, the FAFSA gives you one number that colleges use to decide on aid. Find your income, and you can see about what yours will be before you apply.""",1,[("Income moves the number","On the 2027-28 form, a married couple with two kids and $100,000 of income comes out at about $8,566.\n\nIncome moves the number"),("$30,000 school and an $8,566 SAI leaves","$30,000 school and an $8,566 number leaves")]),
"The form uses your 2025 taxes, so a job loss since then won't show up. If that's you, call the aid office and ask for a review. Have you filed the FAFSA yet?",
'(To "We make $200,000. Should we even bother?") Yes. You need the form for federal student loans, and some schools want it for their own scholarships. It takes less than an hour for most families.',
'(To "We\'re divorced. Whose income counts?") The parent who paid more of the child\'s support over the last 12 months. If that parent is remarried, the new spouse\'s income counts, too.',
"Your 2027-28 Student Aid Index by family income, for married parents with two kids, one in college, and no savings. $40,000: minus 1,500. $60,000: 743. $80,000: 4,278. $100,000: 8,566. $120,000: 15,150. $150,000: 25,466. $200,000: 41,999. $250,000: 58,420. Pell Grants end between $90,000 and $100,000.")
add(R+'BUR','savings',old('41BUR',"""🔒 You froze your credit at Equifax, Experian, and TransUnion. Good. There's one more company with a file on you, and most advice never mentions it.""",2),
"The PIN comes in the mail, so put it with your other papers the day it shows up. Had you heard of Innovis before this?",
'(To "Is Innovis real? I\'ve never heard of it.") Yes. It\'s on the Consumer Financial Protection Bureau\'s list of credit reporting companies. It\'s smaller than the big three, and fewer lenders use it.',
'(To "Do I have to freeze all of them?") Start with the big three. Those stop most new accounts in your name. Innovis, ChexSystems, and NCTUE are extra steps, and they\'re worth it if your information has been in a breach.',
"The fourth credit bureau most freeze advice leaves out is Innovis. Equifax, Experian, and TransUnion: report $0 every week, freeze $0. Innovis: report $0 when you ask, freeze $0. Freeze the big three, then Innovis, ask for your report, and opt out of preapproved offers. ChexSystems and NCTUE will freeze your file, too.")
add('RJ-20261228-SLT-WARR','savings',"""🚗 Two new cars can cost the same and come with very different warranties. One covers the engine for five years. The other covers it for ten.

A new car has two main warranties. The basic one covers almost everything, like the screen, the air conditioning, and the power windows. The powertrain one covers the parts that make it move, like the engine and transmission, and it usually lasts longer.

Hyundai, Kia, Genesis, and Mitsubishi cover the engine for 10 years or 100,000 miles, and most of the rest for five years. Ram went to 10 years on the engine starting with its 2026 trucks, but the rest of the truck is three.

The most common is three years on the car and five on the engine. That's Toyota, Honda, Ford, Chevrolet, Subaru, and more. A lot of luxury brands, like BMW, Audi, and Mercedes-Benz, give you four years on everything.

It's always years or miles, whichever comes first. If you drive 20,000 miles a year, a three-year, 36,000-mile warranty is over in less than two.

If you buy used, ask what's left. At Hyundai, Kia, and Genesis, the second owner gets five years on the engine, not ten, and it starts the day the car was first sold.

You don't have to go to the dealer for oil changes. Under federal law, they can't void your warranty just because another shop did the work. Keep your receipts, because you may need to show the work was done.

A longer warranty doesn't mean the car is better. Toyota and Honda have some of the shorter ones and do well for reliability. But if you plan to keep a car for 10 years, it's worth knowing what's covered in year six.""",
"Look in your glove box for the warranty booklet. The start date is the day the car was first sold, not the model year. How much is left on yours?",
'(To "Should I buy the extended warranty?") Look at what the factory one covers first. If you\'ll sell before it ends, you\'d be paying for nothing. If you do want one, you don\'t have to decide at the dealer, and the price is often negotiable.',
'(To "They said my warranty is void because I went to Jiffy Lube.") They\'d have to show that the other shop\'s work or part caused the problem. Ask for the reason in writing, and call the carmaker\'s customer line.',
"How long your new-car warranty lasts at 35 brands. Engine and transmission for 10 years or 100,000 miles: Genesis, Hyundai, Kia, Mitsubishi, Ram. 6 years or 70,000: Acura, Cadillac, Infiniti, Lexus, Lincoln. 5 years or 60,000: Buick, Chevrolet, Ford, Honda, Subaru, Toyota, and others. 4 years or 50,000: Audi, BMW, Mercedes-Benz, Volkswagen, Volvo, and others.")
add(T+'BRK','taxes',"""📊 The IRS has published every 2027 bracket. This is the table for the money you earn this coming year. The return you file this spring uses the 2026 brackets, which are a little lower.

The seven rates didn't change: 10%, 12%, 22%, 24%, 32%, 35%, and 37%.

Every line moved up. If you're single, the top of the 12% bracket goes from $50,400 to $52,025. If you're married filing jointly, it goes from $100,800 to $104,050.

A bracket rate applies only to the dollars inside that bracket.

Say you're single with $60,000 of taxable income in 2027. You pay 10% on the first $12,800, 12% on the next $39,225, and 22% only on the last $7,975. That comes to $7,742 in federal tax, about 13% of that income.

These are taxable income figures, meaning after your standard or itemized deduction. The 2027 standard deduction is $16,600 if you're single, $33,200 for a married couple, and $24,925 for a head of household.

At 65 or older you add $2,100 if you're unmarried, or $1,700 for each married spouse who's 65 or older. The separate senior deduction of up to $6,000 per person runs through 2028. It comes on top of that and isn't on the card.""",
"For a retired couple, the line to watch in 2027 is $104,050 of taxable income, the top of the 12% bracket. With the $33,200 standard deduction plus $1,700 each for two spouses 65 or older, that's $140,650 of income before any dollar is taxed at 22%, before the senior deduction. Which bracket does your last dollar land in?",
'(To "What is head of household?") It\'s for an unmarried person who pays more than half the cost of keeping up a home for a qualifying person, such as a child. Its brackets sit between single and joint, so the 12% line is $69,650 instead of $52,025.',
'(To "Should we file separately?") Married filing separately matches the single brackets until the 35% rate, which stops at $396,825 instead of $661,375. That is one reason most couples come out ahead filing jointly.',
"2027 federal tax brackets for all four filing statuses. The 12% bracket ends at $52,025 single, $104,050 joint, $52,025 married filing separately, and $69,650 head of household. The 37% rate starts above $661,375 single and $793,650 joint. 2027 standard deduction: $16,600 single, $33,200 joint, $24,925 head of household.")
FIX={
'ACC9':[('cap',"The HSA is the only row with no red.","The HSA is the only row that's all blue.")],
'DIV':[('fc',"Your ex won't get a letter about it, and it doesn't lower their check.","It doesn't lower your ex's check.")],
'LOOP':[('alt',"tops out at $7,500","tops out at $7,500 ($8,600 at 50 or older)")],
'W12':[('rep',"You'll need something from your employer that shows your last day.","Send a signed statement from your employer or pay stubs. If you don't have those, you can sign a statement on the form.")],
'YEAR':[('cap',"You'd end up with about $90,000 more.","You'd end up with about $90,000 more than you have today."),('fc',"can cost more than the extra year brings in.","can cost more than the $300 a month the extra year adds.")],
'KID':[('cap',"there's no age limit.","there's no age limit, but they still have to live with you more than half the year.")],
'CARD':[('cap',"A lot of banks will let you keep the same account and limit.","Some banks will let you keep the account history."),('cap',"If you pay your cards off, this mostly goes away. With nothing owed, you're at 0% before and 0% after.","If your cards report no balance, this mostly goes away. You're at 0% before and 0% after.")],
'ENER':[('cap',"according to DOE, with bigger savings in milder climates.","according to DOE. With a heat pump in winter, it can save nothing."),('cap',"Air sealing plus attic insulation is the highest-impact upgrade in most homes: EPA estimates","Start with air sealing and attic insulation. EPA estimates"),('rep',"No. The Department of Energy says","With a furnace, no. The Department of Energy says"),('rep',"If you have a heat pump, use a smart thermostat made for one.","A heat pump can lose those savings in winter, so use a thermostat made for one.")],
'GROC':[('cap',"you're paying more than you would at Walmart.","you're paying more, on average, than at Walmart."),('ig',"you're paying more than you would at Walmart.","you're paying more, on average, than at Walmart.")],
'SAI':[('cap',"The Pell column uses this year's $7,395 maximum.","The Pell column assumes no savings and uses this year's $7,395 maximum.")],
'SUBS':[('cap',"These reports are from this spring.","These reports are from spring 2026."),('cap',"I posted the first 30 in March,","I posted the first 30 in March 2026,"),('cap',"Readers sent in 47 subscriptions where that got them a lower price.","People named 47 subscriptions where that got them a lower offer."),('cap',"described offers running from the $28.95 renewal rate down to $1 a month","said a $28.95 renewal dropped to $1 to $6 a month"),('cap',"Canceling flags you as a customer about to leave, and retention departments have a budget to keep you.","Many companies would rather cut the price than lose you."),('cap','Script I use: "I can\'t afford this anymore." Then wait.','You can say, "This costs too much for me." Then wait.'),('fc',"January is a good time to do this, because a lot of yearly plans renew now. ","January is a good time to look at every yearly plan you pay for. ")],
'UPG':[('cap',"Taking out all the personality goes with a price up to 3% lower.","Taking out all the personality may mean missing a 3% higher price."),('cap',"Most buyers search by number","Many buyers search by number"),('alt',"12 upgrades that go with a lower price when you sell","12 upgrades that may not pay off when you sell"),('alt',"No personality up to $10,830.","No personality, $10,830 missed."),('alt',"All-white kitchen $1,300 or more.","All-white kitchen, $1,373 missed.")],
'WAL':[(f,a,b) for f in('cap','ig') for a,b in((" It is often a different number than the one on the card, and it is the one that moves faster."," It may be a different number than the one on the card."),("The DMV replacement process goes much easier when you can supply it.","The DMV may ask for it when you replace the license."))],
'BUR':[('cap',"and most advice never mentions it.","and the FTC's freeze page doesn't mention it."),('cap',"Each gives free reports on request","Each gives one free report a year")],
'PW':[(f,"The software thieves use tries that first.","The software thieves use knows that trick.") for f in('cap','ig')],
'AMEX':[('cap',"go into the Pay Over Time balance automatically,","go into the Pay Over Time balance automatically, up to your limit,")],
}
FIX.update({
'LEND':[('cap',"The average 30-year mortgage was 7.21% last week. If you have savings, you can lend your child the same money at 5.36%","The average 30-year mortgage was 7.21% in Freddie Mac's December 24 survey. If you have savings, you can lend your child the same money at 5.23%"),('cap',"made in January 2027, it's 5.36%.","made in January 2027 with monthly payments, it's 5.23%."),('cap',"about $482 less a month","about $514 less a month"),('cap',"about $173,000 less","about $185,000 less"),('alt',"IRS rate of 5.36% is $2,236 a month, saving $482 a month and about $173,000","IRS rate of 5.23% is $2,204 a month, saving $514 a month and about $185,000")],
'LOAN':[('cap',"Change programs and the new limits apply.","Change programs and the new limits apply. The cut for part-time credits applies to them, too."),('cap',"An employer can keep paying up to $5,250 a year toward an employee's student loans tax free, now permanently, with the limit rising with inflation after 2026. That $5,250 is shared","An employer can keep paying toward an employee's student loans tax free, now permanently, up to $5,250 for 2026 and $5,400 for 2027. That limit is shared"),('alt',"Every federal student loan rule that changed in 2026.","15 federal student loan rules that changed in 2026.")],
'MCAID':[('cap',"people too sick to work,","people with a serious health problem or disability,"),('cap',"Most states have said they won't end anybody's coverage over the hours until July. The clock on renewals is already running, though, so don't wait.","Medicaid's federal office is letting states wait until July to end anybody's coverage over the hours. Not every state has to take that, so ask yours, and don't wait."),('cap',"If you do lose it, you can apply again anytime.","If you do lose it, you can apply again anytime, but you'll have to show the hours or an exemption.")],
'DEBT':[('cap',"and no one but a co-signer owes it personally.","and no one but a co-signer owes it personally. A reverse mortgage is different. It usually has to be paid off when the last borrower dies."),('alt',"A credit card in her name: no one.","A credit card in her name: no one, in most states.")],
'ST13':[('cap',"Before you take money out of an IRA this year,","Before you take money out of an IRA,"),('cap',"per person once you reach full retirement age.","per person once you reach full retirement age, if your income is under the state's limit.")],
'SP':[('cap',"stocks barely kept up with inflation.","stocks only about matched inflation.")],
'AIR':[('cap',"It doesn't matter why. Weather counts, too.","It doesn't matter why. Weather counts, too. The one exception right now is a flight that only gets a new number and still leaves close to on time."),('alt',"refund you if you turn down the new flight: they cancel;","refund you. If you turn down the new flight: they cancel;"),('alt',"they change your airport; your bag","they change your airport. Either way: your bag")],
'PRE':[('alt',"about 200 airports","more than 200 airports"),('cap',"with Alaska, American, Delta, Southwest, and United,","with Alaska, American, Delta, Hawaiian, Southwest, and United,"),('cap',"If you don't have PreCheck yet,","In the regular PreCheck line, kids 12 and under can come with you. Kids 13 to 17 need to be on your reservation and have the PreCheck mark on their own boarding pass.\n\nIf you don't have PreCheck yet,"),('alt',"on Alaska, American, Delta, Southwest, and United.","on Alaska, American, Delta, Hawaiian, Southwest, and United.")],
'NET':[('cap',"Seven are left off because their own sites didn't clearly name the network:","Seven are left off because we couldn't confirm the network on their own sites:")],
'LEASE':[('cap',"That comes to $17,364 in total lease payments and $32,664 in total loan payments at 7.5% APR.","Counting the $3,000, that comes to $17,364 for the lease and $32,664 for the loan at 7.5% APR."),('cap',"about $13,650 to finance","about $13,664 to finance"),('cap',"you can buy it, sell it, and keep the difference.","you can buy it, sell it, and keep what's left after taxes and fees."),('fc',"you can buy it and sell it.","you can buy it, sell it, and keep what's left after taxes and fees.")],
'WARR':[('cap',"At Hyundai, Kia, and Genesis, the second owner gets five years on the engine, not ten,","At Hyundai, Kia, Genesis, and Mitsubishi, the second owner gets five years on the engine, not ten,"),('cap',"give you four years on everything.","give you four years on almost everything.")],
'EBIKE':[('cap',"For the slower ones, 41 states have no minimum age at all.","For the slower ones, 39 states have no minimum age at all."),('cap',"Three states change this year. Illinois now says 15 for the slower bikes. Oregon dropped to 14 for bikes that only help when you pedal. In Utah, starting May 5, kids 8 to 15 will need an adult along or a safety certificate.","Some of these are brand new. On January 1, Illinois started saying 15 for the slower bikes, and Oregon dropped to 14 for bikes that only help when you pedal. In Utah, starting May 5, 2027, kids 8 to 15 will need an adult along or a safety certificate."),('cap',"New Jersey is the strictest. You need a license and registration, and nobody under 15 can ride.","New Jersey asks for paperwork, too. You need a license and registration, and nobody under 15 can ride."),('alt',"41 states have no minimum age for slow ones.","39 states have no minimum age for slow ones.")],
})
for k_,L in FIX.items():
    id_=[x for x in C if x.endswith('-'+k_)][0]
    for f,a,b in L:
        for f_ in ([f,'ig'] if f=='cap' and C[id_]['ig'] else [f]):
            if f_=='ig' and b in C[id_]['ig']: continue
            assert a in C[id_][f_] or b in C[id_][f_],(k_,f_,a[:60]); C[id_][f_]=C[id_][f_].replace(a,b)
import os,html
for k,v in C.items():
    open(f't/{k}.txt','w').write(v['cap'])
    if v['ig']:open(f't/{k}.ig.txt','w').write(v['ig'])
    a=v['cap']+v['fc']+v['rep']+v['alt']
    fl=[w for w in ['—','–','free money','claim your','.gov','www','quietly','crucial','navigate','unlock',"you're owed",'here is why','trips'] if w in a.lower()]
    print(k,len(v['cap']),'IG',len(v['ig']),'alt',len(v['alt']),fl)
    h=open('h/'+v['file']+'.html').read();h=re.sub(r'<style.*?</style>|data:image[^"]+','',h,flags=re.S);t=html.unescape(re.sub(r'\s*\n\s*','\n',re.sub(r'<[^>]+>','\n',h)))
    open('t/'+k+'.check.txt','w').write('CARD TEXT\n'+t+'\n\nCAPTION\n'+v['cap'].split('\n\n#thew')[0]+'\n\nFIRST COMMENT\n'+v['fc']+'\n\nREPLIES\n'+v['rep']+'\n\nALT\n'+v['alt'])
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False);print(len(C),set(O)-set(C))
