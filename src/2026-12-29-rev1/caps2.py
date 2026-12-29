src0=open('caps.py').read(); exec(src0[:src0.index("add(T+'LOOP'")].replace("exec(src[:src.index(\"add('TW-20261223\")])","exec(src[:src.index(\"add('TW-20261223\")].replace('out.json','out2.json'))"))
import json as _j; _o=_j.load(open('out2.json'))
add(T+'W12','retirement',"""📋 If you plan to retire in the next year, the order matters as much as the list. Some of these have deadlines, and a few can't be fixed later.

Start with your spending and a date. You can't check anything else until you know what a month costs you.

Then look at health coverage, because three dates can get mixed up. You turn 65 on one. Your job's coverage ends on another. You retire on a third. If you stop before 65, you need a plan for the gap. Leaving a job lets you sign up for a Marketplace plan, but you usually have only 60 days.

If you're working past 65, ask how big your employer's plan is. With fewer than 20 workers, you may need Medicare at 65 even though you still have coverage at work. And COBRA doesn't count as coverage from a current job, so don't use it to put off Part B.

If you put money in an HSA, check this one early. When you sign up for Part A after 65, it can reach back up to six months. Money that goes in during those months can be taxed, and that includes what your employer puts in.

If you have a pension, get the choices in writing and ask what your spouse keeps if you die first. For most plans, you can't change it once the checks start.

Then work out your gap. Take your monthly bills and subtract the income you can count on, like Social Security and a pension. How much cash you want on hand depends on what's left.

Try living on your retirement budget for one real month. You'll learn more from that than from a spreadsheet.

Before you give notice, ask when your bonus pays and when your stock or match becomes yours. Leaving a few weeks early can cost you a lot.

You can apply for Social Security up to four months before you want it to start.

One more, but only if you pay extra for Medicare. That surcharge comes from your tax return two years back. If you stop working and your income drops, you can ask Social Security to use your lower income with Form SSA-44.""",
"Your retirement date and your first Social Security payment can be months apart. Write down the date of your last paycheck and the date of your first deposit. How will you cover the gap?",
*rp(T+'W12'),"Retiring in the next 12 months? Start here. 12 to 10 months out: set a budget, price health coverage, check Medicare and HSA dates. 9 to 7: compare Social Security dates and pension choices, and plan your cash. 6 to 4: live on the budget, check debt, will, and beneficiaries. Last 3: confirm bonus and benefit dates, set up withdrawals. Ask about Form SSA-44 if you pay a surcharge.")
add(T+'TAX8','taxes',"""💸 Before you file your 2026 return this year, there's one choice that decides which breaks you get. Do you take the standard deduction, or do you itemize?

Most people take the standard deduction. For 2026, it's $16,100 if you're single and $32,200 for a couple filing together. If you're 65 or older, you get more. That's $2,050 if you're single, or $1,650 for each spouse if you're married.

If you take it, there's something new. You can deduct up to $1,000 of cash gifts to charity, or $2,000 for a couple, on top of it. It has to be cash, not clothes, and gifts to donor-advised funds don't count.

If you itemize, look at your state and local taxes. You can deduct up to $40,400. That shrinks once your income goes over $505,000.

Then there are three you can take either way.

If you were 65 or older by the end of 2026, you may get up to $6,000. If you're married and both of you are 65, it's up to $12,000, but you have to file together. It starts to shrink at $75,000 of income, or $150,000 for a couple. A single person with $85,000 of income gets $5,400.

If you bought a new car for yourself with a loan after 2024, and it was put together in the U.S., you can deduct up to $10,000 of the interest. That shrinks above $100,000 of income, or $200,000 for a couple.

If you earned tips or overtime, there's one for each. Tips go up to $25,000. For overtime, only the extra part counts, the half in time and a half. That goes up to $12,500, or $25,000 for a couple.

These three end after 2028.

A lot of people think the $6,000 makes Social Security tax-free. It doesn't change how your benefits are taxed. It lowers the income you pay tax on, and for some retirees that brings the bill to zero.""",
"A married couple who both get the full senior deduction can take $12,000 off their income. That isn't $12,000 off their tax bill. What they save depends on their tax rate. Do you take the standard deduction or itemize?",
'(To "I\'m 65 and my wife is 62. Do we get $12,000?") No, you\'d get up to $6,000, for you. You need to file together, and the $150,000 line for couples is the one that counts.',
rp(T+'TAX8')[1],"What to check before you file your 2026 tax return. Standard deduction: $16,100 single, $32,200 joint, plus up to $1,000 or $2,000 of cash gifts, new for 2026. Itemizing: state and local taxes up to $40,400. Either way: up to $6,000 per person 65 or older, up to $10,000 of interest on a new U.S.-assembled car, and tips up to $25,000 or overtime up to $12,500, $25,000 joint.")
add(T+'ST13','taxes',"""🗺️ Before you take money out of an IRA or 401(k), check what your state takes. In 13 states, it's usually nothing.

Take $40,000 out of an IRA in Illinois and the state generally taxes none of it. Do the same thing across the border in Indiana and the state taxes it.

Nine of the 13 don't tax this kind of income at any age. That's Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington, and Wyoming. Washington starts taxing income above $1 million in 2028.

The other four tax your paycheck but leave retirement money alone. Each has its own rule, though.

Illinois is the easiest. It generally leaves out the IRA and 401(k) withdrawals you pay federal tax on.

Iowa starts at 55. If you're younger, it can still tax you unless you're disabled.

Mississippi and Pennsylvania are fine once you're retired, but taking money out early can cost you. In Pennsylvania, an IRA is generally safe from 59½. For a 401(k), it depends on retiring under that plan's rules.

Federal income tax still applies in every state. This card is only about the state's share.

If your state isn't here, you may still get a break. Many states let you leave out part of it once you reach a certain age, so look at your state's rules before you decide anything.

And I wouldn't move for this alone. A state with no income tax can have high property taxes, high sales taxes, or both. Add up the whole bill first.""",
"In Maryland, moving a 401(k) into an IRA can cost you the state's pension break later, because the break covers workplace plans and not IRAs. Check your state's rule before a rollover. What does your state do?",
'(To "My state isn\'t on here. Is there any way around it?") Many states have a partial break that starts at a certain age, so look for that on the return. You can also spread withdrawals over more years so less is taxed at the top rate.',
rp(T+'ST13')[1],"13 states that don't tax your IRA and 401(k) withdrawals. Nine at any age: Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas, Washington, and Wyoming. Four with a rule: Illinois generally leaves out all of it, Iowa from 55, Mississippi once you're retired, and Pennsylvania IRAs from 59½ and 401(k)s once you retire. Federal tax can still apply.")
add(T+'ACC9','roth',"""💡 You need $4,000 and you're 45. You have a Roth IRA and a Roth 401(k). They sound like the same thing, but taking money out early works very differently.

Say each one has $40,000 in it. You put in $30,000, and the other $10,000 is growth.

Take $4,000 from the Roth IRA and you owe nothing. The IRS counts what you put in as coming out first. You already paid tax on that money, so it's yours to take, at any age and for any reason.

Take $4,000 from the Roth 401(k) and it's a mix. A quarter of the account is growth, so a quarter of your withdrawal is, too. That's $1,000 taxed as income. It could also cost you another $100, because there's a 10% tax on that part if you take it early and don't have an exception.

There's one more catch with the 401(k). Your plan may not let you take the money at all while you still work there, unless it's for a hardship or a loan.

If you've left the job, you can roll a Roth 401(k) into a Roth IRA. After that, the IRA rules apply. But the timing rules can get tricky, so ask before you move it if you need the money soon.

This example keeps it simple. If you've moved money from a regular IRA into your Roth, that part has its own five-year clock.

And just because you can take it doesn't mean it's free. The $4,000 stops growing tax-free, and you can only put so much back each year. I'd still use an emergency fund first.""",
"Before you pull money from a Roth IRA, look up what you've put in over the years and what you've already taken out. The balance alone won't tell you. Do you know your number?",
'(To "Where do I find what I put in?") Your IRA company sends Form 5498 each year with your contributions on it. If you\'ve taken money out before, look at Form 8606 on your old tax returns.',
'(To "What if I\'m over 59½?") Then it\'s usually simpler. Once you\'re 59½ and the account is past its five-year mark, everything comes out tax-free from either one. Each has its own five-year clock.',
"Need money early? Your two Roth accounts work differently. At 45, with $30,000 put in and grown to $40,000, you take out $4,000. From a Roth IRA, $0 is taxed, because what you put in comes out first. From a Roth 401(k), $1,000 is taxed as income, because a quarter of the account is growth. That $1,000 could cost another $100 unless you have an exception.")
add(T+'DIV','socialsecurity',"""⏳ If you were married at least 10 years and then divorced, you may be able to collect on your ex's record. How much you get, and when, changes when your ex dies.

Say your ex's full benefit was $2,600 a month, and you don't have a benefit of your own.

While your ex is alive, you can get up to half of that. That's $1,300 a month if you wait until 67, or $845 if you start at 62. You generally have to be unmarried.

You don't always have to wait for your ex to file. If they're 62 or older and you've been divorced for at least two years, you can go ahead.

After your ex dies, you can get up to all of what they were getting. In this example, that's $2,600 at 67, or $1,859 if you start at 60. If you're disabled, you can start at 50.

Getting married again matters, too. If you remarry at 60 or later, you can generally keep the survivor benefit. Before 60, you usually can't get it unless that marriage ends.

If you worked and have your own benefit, you get something most people don't hear about. After your ex dies, you may be able to take one benefit first and switch to the other later. Some people take the survivor benefit at 60 and let their own grow until 70. For others, it's better the other way around.

You won't get both checks added together. You get the bigger of the two.

Your ex doesn't have to agree to any of this. It doesn't lower their check, and it doesn't change what a new husband or wife can get.

If you're still working and you start before your full retirement age, some of the benefit can be held back. In 2027, that starts once you earn more than $25,560.""",
"If your ex died, ask Social Security to compare both orders. What would you get if you took the survivor benefit first? What if you took your own first? Did anybody tell you about this when you got divorced?",
*rp(T+'DIV'),"What changes for Social Security when your ex dies? Married 10 years or more, ex's full benefit $2,600. While your ex is alive: $845 at 62 or $1,300 at 67, up to half, and you generally have to be unmarried. After your ex dies: $1,859 at 60 or $2,600 at 67, up to all of it, and remarrying at 60 or later generally doesn't cost you. It doesn't cut your ex's check.")
add(T+'CHILD','estate',"""🏦 You added your daughter to your checking account so she could help with the bills. Who gets that money when you die? It depends on one line on a form you may not remember signing.

There are three ways a child can be on your account, and they work very differently.

An authorized signer can write checks and pay your bills. The money is still yours. Signing doesn't give them any right to it when you die.

A joint owner is different. They can generally take money out today, for anything. And if the account has survivorship rights, which most joint accounts do, whatever is left usually goes to that child when you die. Your will can say to split everything three ways, and it won't change who gets that account.

A payable-on-death beneficiary is the opposite. They can't touch the money now. When you die, they get it, without going through probate.

A lot of parents want help today and an equal split later. Making one child a joint owner doesn't do that. It leaves the other kids counting on that one to share.

You can get both with two forms. A durable financial power of attorney lets one child pay the bills while you're alive. It ends when you die. Then a payable-on-death form at the bank can name every child, in equal shares.

So call the bank and ask how the account is set up. Get a copy of the agreement you signed. If it isn't what you wanted, ask how to change it. If your child is a joint owner now, they may have to sign, too.""",
"Ask the bank for the signed account agreement. Then ask who can take money out today, and who gets the balance when you die. When did you last check yours?",
'(To "My daughter will split it with her brothers.") She may want to, and she can. But she doesn\'t have to. And if she gives a big share, she may have to file a gift tax form.',
rp(T+'CHILD')[1],"You added one child to help pay bills. Who gets the money? An authorized signer can pay your bills but gets nothing just for signing. A joint owner with survivorship can use the money now and usually gets all of it when you die. A payable-on-death beneficiary can't use it now and gets their share later. For help now and an equal split: a durable power of attorney and a payable-on-death form.")
add(S+'KID','family',ed(S+'KID',[
("At 16 or younger, you may get the full child tax credit, up to $2,200. The year they turn 17, that drops to $500, even if nothing else changed.\n\nAt 17 or 18, you can usually still claim them. They have to have lived with you for more than half the year, and they can't have paid for more than half of their own costs.",
"At 18 or younger, you usually can, whether they're in school or not. They have to have lived with you for more than half the year, and they can't have paid for more than half of their own costs."),
("At 24, or if they're not in school, it gets harder.","At 24 or older, or if they missed the student test, there's a second way, and it's harder."),
("You can claim them only if they made less than $5,300 in 2026 and you paid more than half of what it cost to support them.","They have to have made less than $5,300 in 2026, and you have to have paid more than half of what it cost to support them.\n\nLook at who has to pay in each one. In the first test, they can't have paid more than half. In the second, you have to have.\n\nThen there's what it's worth. If they were under 17 at the end of the year, you may get a child tax credit of up to $2,200. At 17 and up, it's a different credit, worth up to $500."),
]),"A 21-year-old full-time student can make $10,000 at a summer job and you can still claim them. What matters is how much they spent on their own support. Does your kid file their own return yet?",
*rp(S+'KID'),"Can you still claim a kid at 18, 21, or 24 on 2026 taxes? 18 or younger: usually yes. 19 to 23: yes, if a full-time student for part of 5 months. Any age: yes, if disabled. They lived with you over half the year and didn't pay over half their own costs. 24 or older: they made under $5,300 and you paid over half. Up to $2,200 under 17, $500 at 17 and up.")
add(T+'MCAID','medicaid',"""🩺 If you or somebody in your family gets Medicaid, watch the mail this year. Some adults will get a notice that gives them 30 days to answer, or their coverage can end.

It comes from a new work rule that starts January 1, 2027. It's for certain adults 19 to 64 who got covered when their state expanded Medicaid, or through a similar program. It doesn't touch Medicare, and it isn't for anybody 65 or older.

If your state can't tell that you meet the rule, it has to send you a notice. You have 30 days from when you get it, and the state usually counts that as 5 days after the date on the letter. If you're already covered, you stay covered while you answer.

Start by asking if you're exempt. A lot of people are. You may be if you're pregnant, have a serious health problem or disability, or take care of a child 13 or younger or somebody who's disabled. There are others, too. The state may not know this about you, so be ready to show it.

If you aren't exempt, any one of these counts for a month. You can have 80 hours of work, job training, or volunteering, or a mix. You can go to school at least half-time. Or you can earn $580.

You don't have to send something in every month. Your state picks which months it looks at. It checks when you apply and when you renew, and some states can check more often. For most people in this group, renewals now come every six months. So ask which months count.

Some states may wait. The federal Medicaid office is letting states hold off on ending coverage over this until the end of June. That's up to each state, so don't assume yours did. Answer the notice either way, and keep a copy of what you sent.

If you help a parent, a brother, or an adult child with their mail, look for this one.""",
"If you have a serious health problem, ask your state what records it already has and what else it needs from you. Has your state sent anything yet?",
*rp(T+'MCAID'),"Medicaid work rules and your 30-day deadline, for some adults 19 to 64. Once you get a notice, you have 30 days to answer. First, ask if you're exempt: pregnant, a serious health problem or disability, or caring for a child 13 or younger or someone disabled. If not, any one counts: 80 hours a month of work, training, or volunteering, $580 earned, or school at least half-time.")
add(T+'SP','investing',ed(T+'SP',[
("📈 Find the year you were born. That row shows what $100 a month in the S&P 500 would have turned into by the end of 2025, if somebody had started it for you as a baby.","📈 Find the year you were born. That row shows what $100 every month in the S&P 500 would have turned into by the end of 2025, if somebody had started it the January you were born and never stopped."),
("A baby born in 1990 who got $100 a month in the S&P 500 from birth would have had about $446,000 at the end of 2025.","For 1990, that's about $446,000."),
("That's $43,200 put in over 36 years,","It took $43,200, put in over 36 years,"),
("No one could actually do this in 1945. The card uses the index's own yearly returns with dividends,","No one could actually do this in 1945. The S&P 500 as we know it started in 1957, so the earlier years use older index data. The card uses yearly returns with dividends,"),
]),"Starting in 1970 instead of 1980 took $12,000 more, and it ended up about $3.3 million ahead. Some of that was time, and some was how the market did in those years. What year were you born, and what does your row say?",
*rp(T+'SP'),"What if you'd invested $100 a month since your birth year? A table for 1945 to 1990, through December 2025, at S&P 500 returns with dividends, no fees or taxes. 1945: $97,200 put in, $65.1 million. 1960: $79,200, $10.8 million. 1970: $67,200, $4.96 million. 1980: $55,200, $1.64 million. 1990: $43,200, $446,000. A backtest, not a forecast.",1)
add(S+'SNAP','snap',ed(S+'SNAP',[
("Without an exemption, you need 80 hours a month of work, job training, or volunteering. If you don't have the hours, you can only get SNAP for three months in three years.","Without an exemption, you need 80 hours a month of work, job training, or volunteering. If you don't have the hours, you can generally get SNAP for only three months in three years."),
("If you already work 30 hours a week, or earn at least $217.50 a week, you're done.","If you already work 30 hours a week, or earn at least $217.50 a week, you're exempt, too.\n\nThe card lists a few more, like being pregnant, going to school at least half-time, or being a member of a tribe. If you applied for unemployment, it counts only if you're meeting its work rules."),
]),"If you're 60 to 64, ask your SNAP office about the three-month limit by name. You can be excused from signing up for work and still have the time limit. Do you know somebody 55 to 64 who got a letter about this?",
*rp(S+'SNAP'),"Who is exempt from SNAP's work rule after 55, and how to prove it. From 55 to 64, you get 3 months in 3 years unless you're exempt or have 80 hours a month. Exempt: a health problem that keeps you from working, a child under 14 in your SNAP household, 30 hours a week or $217.50 in pay, or caring for someone who can't care for themselves. Also pregnancy, school, treatment, and tribal members.")
K='TW-20261228-CHT-EBIKE'
add(K,'family',ed(K,[
("The table has every state's rules for 2027. Most states sort e-bikes by speed. The slower ones stop helping at 20 miles an hour. The faster ones go up to 28.\n\nFor the slower ones, 39 states have no minimum age at all. For the faster ones, most say 16.",
"The table has every state's rules for 2027. Most states sort e-bikes into three classes, and the class changes the answer.\n\nClass 1 helps only when you pedal, up to 20 miles an hour. Class 2 has a throttle, so it can go without pedaling, also up to 20. Class 3 helps when you pedal, up to 28.\n\nFor Class 1, 41 states have no minimum age at all. For Class 3, most say 16.\n\nMaine shows why it matters. A 15-year-old can ride a Class 1 bike there, but not a Class 2 with a throttle, even if both top out at 20."),
("Emergency rooms saw about 59,200 e-bike injuries in 2024. Two years earlier, it was 26,800.","Emergency rooms treated about 59,200 e-bike injuries in 2024. Two years earlier, it was 26,800. That's people of all ages, and more people ride now, too."),
]),"Two bikes can both be sold as 20 mph e-bikes and have different rules, because one has a throttle. Check the label before you buy. What age would you let your kid or grandkid ride one on the street?",
*rp(K),"E-bike laws in every state for 2027: the youngest age for Class 1 (pedal assist, 20 mph), Class 2 (throttle, 20 mph), and Class 3 (pedal assist, 28 mph), and who needs a helmet. 41 states have no minimum age for Class 1. Most say 16 for Class 3. New Jersey needs a license and registration, plus insurance for some bikes. ER-treated e-bike injuries, all ages: 26,800 in 2022, 59,200 in 2024.",1)
def fy(k,f,a,b):
    assert a in C[k][f],(k,a[:60]); C[k][f]=C[k][f].replace(a,b)
fy(S+'KID','rep',"That parent can sign Form 8332 to let the other one take the child tax credit.","If she's still a minor, that parent can sign Form 8332 to let the other one claim her. Once she's legally an adult, usually at 18, that generally stops working.")
fy(T+'MCAID','rep',"A health problem that keeps you from working is one of them.","A serious health problem or a disability is one of them.")
fy(T+'DIV','rep',"once you're both 62","once you're both 62, or sooner for him if he's on disability")
for f in ('cap','ig'):
    fy(K,f,"Oregon dropped to 14 for bikes that only help when you pedal.","Oregon dropped to 14 for Class 1 bikes.")
    fy(K,f,"You need a license and registration, and nobody under 15 can ride.","You need a license and registration, plus insurance if it has a throttle or goes over 20. Nobody under 15 can ride.")
exec(src0[src0.index("BAD=["):].replace("'caps.json'","'caps2.json'"))
