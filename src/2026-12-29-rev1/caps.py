src=open('../2026-12-23-chat20/caps.py').read(); exec(src[:src.index("add('TW-20261223")])
OLD=json.load(open('../2026-12-28-picks/caps.json'));T='TW-20261228-RER-';S='TW-20261228-SLT-'
def ed(k,reps):
    b=re.split(r'\n\n#thew',OLD[k]['cap'])[0]
    for a,c in reps:
        assert a in b,(k,a[:60]); b=b.replace(a,c)
    return b
rp=lambda k:[re.sub(r'^\d\. ','',x) for x in OLD[k]['rep'].split('\n')]
add(T+'LOOP','roth',"""💡 If you've already maxed out your 401(k), you may still have room in it. Some plans let you add after-tax money past the regular limit and move it to Roth. People call it the mega backdoor Roth.

Here's how the room works in 2027. You can put in $25,500 from your pay. But the limit for you and your employer together is $75,000.

Say you put in the full $25,500 and your employer adds $10,000. That leaves $39,500. If your plan allows it, you can fill some or all of that with after-tax money, then convert it to Roth.

This isn't the same as a Roth 401(k). Those contributions come out of your paycheck and count toward the $25,500. The after-tax money is a separate bucket, and it isn't Roth until you convert it.

It helps people who earn too much to put money straight into a Roth IRA. In 2027, that starts to shrink at $158,000 if you're single and $250,000 if you're married filing jointly. It's gone at $173,000 and $260,000.

If you're 50 or older, you can add $8,500 on top. If you turn 60, 61, 62, or 63 in 2027, it's $11,750.

Convert soon after each deposit if you can. Any growth before you convert is usually taxed.

Your plan has to allow it, and many don't. It can also set a lower limit, and the total can't be more than your pay for the year.

This comes after the basics. Get the match, pay off high-rate debt, and have an emergency fund first. And you don't have to fill it. A few thousand dollars a year still adds up.""",
"A plan can offer a Roth 401(k) and still not have the separate after-tax piece you need for this. Ask about both before you change your payroll deductions. Does your plan have it?",
*rp(T+'LOOP'),"One 2027 mega backdoor Roth example, under age 50. The $75,000 limit for you and your employer, minus $25,500 you put in, minus $10,000 from your employer, leaves $39,500 you may be able to add as after-tax money and convert to Roth. Ask your plan if it allows after-tax contributions and Roth conversions while you still work there.")
add(T+'LEND','family',ed(T+'LEND',[
("If you have savings, you can lend your child the same money at 5.23% and stay within the IRS rules.","If you have savings, you can lend your child the money for a house at 5.23% in January and stay within the IRS rules."),
("You record it against the house, so your child can deduct the interest if they itemize. And you report the interest as income.","You secure it with the house. And you report the interest as income.\n\nYour child may be able to deduct the interest, but only if they itemize and the loan and the house meet the IRS rules. Recording the loan is part of that, but it doesn't make the deduction automatic."),
("If you have more than one child","Decide now what happens if a payment is missed or the house gets sold, and put it in the note.\n\nIf you have more than one child"),
("Have a real estate attorney write up the note and record it. It costs far less than fixing it later.","Have a local real estate attorney write up the note and record it. And before you do any of this, ask yourself if you could still afford your own retirement if the payments stopped."),
]),"Before you lend the money, decide what happens if your child misses three payments. Would you be willing to enforce the loan if you needed that income?",
*rp(T+'LEND'),"How a family mortgage could save your child $514 a month. On a $400,000, 30-year loan, a bank at the December 24 average of 7.21% costs $2,718 a month. A family loan at the January IRS rate of 5.23% is $2,204, with about $185,000 less interest over 30 years. Have an attorney write and secure the note, charge the IRS rate, agree on missed payments, and report the interest.")
add(T+'YEAR','retirement',"""⏳ If you've told yourself "just one more year" more than once, it helps to put a price on it. The trick is comparing the right two numbers.

Most people compare what they'd have after another year of work with what they have today. But your savings can grow whether you work or not.

So look at both choices a year from now. Say you and your spouse have $1 million invested, and it grows 5%. That's $1,050,000 either way.

If you work, you add $40,000 from your pay and your match. Now you have $1,090,000.

If you retire, you take out $50,000 to live on. Now you have $1,000,000.

The difference is $90,000. If you take out 4% a year, it's about $300 a month before tax.

Your number depends on how much you'd pull from savings. If a pension or Social Security covers your bills and you'd take out nothing, the difference is only the $40,000 you saved. That's about $133 a month.

There are good reasons to keep working. If you're short on savings, another year helps in two ways, because you add money and you don't take any out. If you're not 65 yet, the health plan at work could be worth more than the $300 a month. And some people just like their job.

But a year has a cost, too. It comes from the front of your retirement, when you're most likely to feel good and want to go places. Nobody can promise you the same health at 70 that you have at 64.

Try this. Write down what would have to be true for you to stop. If it's already true, that tells you something.""",
"Try it with your own numbers. Take what you could save by working one more year, and add what you'd pull from savings if you retired. That's your starting point. What did you get?",
*rp(T+'YEAR'),"Would you work one more year for $300 more a month? A couple with $1 million invested that grows 5% has $1,050,000 either way. Work one more year and save $40,000: $1,090,000. Retire now and take out $50,000: $1,000,000. The $90,000 difference at 4% a year is $300 a month before tax. That leaves out a health plan from work and what you'd do with the year.")
add(T+'BRK','taxes',ed(T+'BRK',[
("The return you file this spring uses the 2026 brackets, which are a little lower.","You'll use it on the return you file in 2028. The return you file this spring uses the 2026 brackets, which are a little lower."),
("That comes to $7,742 in federal tax, about 13% of that income.","That comes to about $7,742 in federal tax before any credits, or 12.9% of that income."),
("$33,200 for a married couple,","$33,200 for a married couple filing jointly or a qualifying surviving spouse,"),
("At 65 or older you add $2,100 if you're unmarried, or $1,700 for each married spouse who's 65 or older.","At 65 or older, you add $2,100 if you're single or a head of household. It's $1,700 for each married person or qualifying surviving spouse who's 65 or older."),
("The separate senior deduction of up to $6,000 per person runs through 2028. It comes on top of that and isn't on the card.","The separate senior deduction of up to $6,000 per person runs through 2028. It has income limits, comes on top of that, and isn't on the card."),
]),"If you're filing your return early in 2027, you'll usually need the 2026 brackets. This table is for planning your 2027 income and withholding. Which bracket does your last dollar land in?",
*rp(T+'BRK'),OLD[T+'BRK']['alt'])
add(T+'SSINC','socialsecurity',"""📊 Two people with the same Social Security record can get very different checks. The age they start is what does it.

If you were born in 1960 or later, your full benefit comes at 67. Start at 62 and you get 70% of it for life. Wait until 70 and you get 124%.

To use the table, find your age-67 amount. It's on your Social Security statement, and you can see it any time in your my Social Security account. Then read across.

Say it's $2,000. You'd get about $1,400 a month at 62, or $2,480 at 70. That's $1,080 more every month.

But the bigger check has a cost. If you wait from 62 to 70, you go eight years without any checks. At $1,400 a month, that's about $134,000 you didn't collect. So the bigger number isn't always the better choice.

Waiting tends to pay off if you live a long time, or if you're married and you earned more. When you die, your spouse can step up to your bigger check. Starting early can make sense if your health isn't good or you need the money.

Watch one thing on your statement. The estimates may assume you keep working until you claim. If you plan to stop at 62 and wait until 70 to start, your real check could be lower than what it shows.

These amounts leave out yearly raises, Medicare premiums, and taxes. If you were born before 1960, your full retirement age is a little earlier, so your numbers will be different.""",
"If you plan to stop working at 62 but wait until 70 to claim, check the future earnings in your Social Security estimate. It may assume you keep working. What's your age-67 number?",
'(To "I was born in 1958. Is this my number?") It\'ll be close, but not exact. Your full retirement age is 66 and 8 months, so the cut for starting early was a little smaller and the bonus for waiting is a little bigger.',
rp(T+'SSINC')[1],"What your Social Security benefit pays at 62, 67, and 70, for people born in 1960 or later. A $1,000 benefit at 67 is $700 at 62 and $1,240 at 70. A $2,000 benefit is $1,400 and $2,480. A $3,000 benefit is $2,100 and $3,720. A $4,200 benefit is $2,940 and $5,208. Waiting means eight years without those checks.")
add(S+'RMD','retirement',ed(S+'RMD',[
("If you haven't taken it yet, your last day is April 1, 2027.","If you haven't taken it yet, or only took part of it, the rest is due by April 1, 2027."),
("Together, you'd add $38,476 to your income in one year.","If it's all pretax money, you'd add $38,476 to your income in one year."),
("If you have several IRAs, you can add them up and take it all from one. Each old 401(k) needs its own withdrawal. If you still work there, most plans let you wait on that one.","If you have several IRAs, figure the amount for each one, then take the total from any of them. Each old 401(k) needs its own withdrawal. If you still work there, you can often wait on that one, if the plan allows it and you don't own more than 5% of the company. If you inherited an account, it has its own rules."),
("The penalty is 25% of what you should have taken, or 10% if you fix it in time.","The penalty can be up to 25% of what you should have taken, or 10% if you fix it in time."),
]),"Already took part of your 2026 RMD? Check what's left with your IRA company. The April 1 date is for that balance. Your 2027 amount has its own date. Are you doing two this year?",
*rp(S+'RMD'),"Born in 1953? You may have two IRA withdrawals due in 2027. The rest of your first one is due April 1, 2027, and your 2027 one is due December 31. With $500,000 in an IRA, that's $18,868 plus $19,608, or $38,476 added to your 2027 income. Each old 401(k) needs its own withdrawal. A 401(k) at work can often wait.")
add(T+'DEBT','estate',ed(T+'DEBT',[
("There are only a few ways her debt becomes yours, and the card marks each one in red.","Her debts are generally paid from what she left behind. The card shows when a family member could owe, too."),
("So when can a family member owe?","So when can a family member owe?"),
("Some states also make a spouse pay a particular kind of debt.","Some states also make a spouse pay a particular kind of debt, and medical bills are a common one.\n\nCare bills are different. If you agreed to pay the nursing home yourself, you may owe it. And some states have laws that can make adult children help. Pennsylvania is one. Check yours."),
("Once the servicer has proof of death,","Once the loan servicer has proof of death,"),
("and no one but a co-signer owes it personally.","and usually no one but a co-signer or co-borrower owes it personally. If the payments stop, the lender can still take the house."),
("It usually has to be paid off when the last borrower dies.","It usually has to be paid off when the last borrower dies, though some spouses can stay."),
])+"\n\nIf somebody calls you about a bill, ask for it in writing and ask why they think you owe it.",
"Check the card agreement. Having your name printed on the card doesn't tell you if you're a joint holder or an authorized user. Has a collector ever called you about a parent's bill?",
rp(T+'DEBT')[0],'(To "What if I pay a bill from Mom\'s account?") Talk to whoever is handling the estate first. Some debts get paid ahead of others, and if there isn\'t enough to go around, paying the wrong one first can cause a problem for the executor.',
"7 debts a parent leaves and when you could owe. A credit card in her name: usually never. A joint card: if you were the joint holder. A car loan or mortgage: if you co-signed or co-borrowed. Medical bills: her spouse, in some states. A nursing home bill: if you agreed to pay or state law says so. Federal student loans: never.")
add(T+'LOAN','college',"""🎓 A parent can now borrow $20,000 a year for a child in college. Do that for three years, and there's only $5,000 left for the fourth.

The new Parent PLUS rules have two limits. One is $20,000 a year. The other is $65,000 in all for each child. Most people hear the first one and miss the second.

Freshman, sophomore, and junior year at $20,000 comes to $60,000. That leaves $5,000 for senior year. You'd have to find the other $15,000 somewhere else, right when your kid is about to finish.

Both parents share the limit. If Dad has borrowed it all, Mom can't start over. And paying the loan down doesn't give you more room, because what you've paid back still counts.

Before July 1, 2026, a parent could borrow up to the full cost of school minus other aid, every year.

Some families still can. If your child was enrolled on June 30, 2026, and a federal Direct Loan had already been made for that program, the old limits can last up to three more school years. If there's less time than that left in the program, they end sooner. If your child transfers to another school or moves to a different degree program, the new limits start. Changing majors in the same degree program doesn't count. Ask the aid office how it works for you.

So before you pick a school, price all four years. Take what the school charges each year, subtract the aid and your savings, and see what's left. Tuition usually goes up along the way, and some aid is only for the first year.

If the gap is more than about $16,000 a year, the Parent PLUS loan alone won't get you through four years.""",
"Changing which parent applies for the loan doesn't reset the $65,000 for that student. Would $65,000 cover your share for the schools on your list?",
rp(T+'LOAN')[0],'(To "What can we use for the rest?") Start with the student\'s own federal loans and ask the school for more aid. A private loan is another choice, but the rate depends on your credit and it doesn\'t have the same protections.',
"Why a $20,000 Parent PLUS limit can leave just $5,000 for senior year. Borrow $20,000 as a freshman, sophomore, and junior and you've used $60,000 of the $65,000 total per child, leaving $5,000. Two parents share one limit, and paying the loan down doesn't reset it. Some students enrolled by June 30, 2026, keep the old limits for up to 3 more school years.")
add(T+'MORT','homeowners',ed(T+'MORT',[
("Take a $300,000, 30-year loan at 7.21%, the national average in Freddie Mac's December 24 survey.","Take a new $300,000, 30-year loan at 7.21%, the national average in Freddie Mac's December 24 survey. All of this starts with the first payment."),
("Add $250 and it's gone 8 years and 5 months early.","Add $100 and you save about $73,100 and finish 4 years and 3 months early. Add $250 and it's gone 8 years and 5 months early."),
("Start at $50 a month and raise it $50 each year, the way you'd raise a savings rate after a raise.","Pay $50 extra every month the first year, $100 every month the second year, $150 the third, and so on. By year 10, that's $500 extra a month."),
]),"If $100 a month feels like a stretch, an extra $20 still cuts 11 payments off this example. Check your next statement to see if the principal went down by the extra $20. How much could you add?",
*rp(T+'MORT'),OLD[T+'MORT']['alt'])
def fx(k,f,a,b):
    assert a in C[k][f],(k,a[:60]); C[k][f]=C[k][f].replace(a,b)
fx(T+'BRK','rep',"It's for an unmarried person who pays more than half the cost of keeping up a home for a qualifying person, such as a child. Its brackets sit between single and joint, so","It's for someone who is unmarried, or counts as unmarried under IRS rules, and pays more than half the cost of keeping up a home for a qualifying person, such as a child. Its 10% and 12% brackets are wider than single, so")
fx(T+'DEBT','cap',"Her executor uses it to pay what she owed before anything goes to heirs.","Her executor generally uses it to pay what she owed before heirs get what's left.")
fx(T+'LOAN','rep',"If she was enrolled and had a federal loan for that program by June 30, 2026, the old limits last for up to three more school years, or until she finishes, for her and for you. If she changes programs, the new limits start.","If she was enrolled on June 30, 2026, and already had a federal Direct Loan for that program, you can use the old Parent PLUS limits for up to three more school years, or less if she has less time left. If she transfers or leaves the program, the new limits start. Changing majors in the same degree program doesn't count.")
fx(T+'MORT','cap',"Here's the way I like to do it.","Here's an approach I like.")
fx(T+'MORT','rep',"The balance should drop by the regular amount plus your extra.","The balance should drop by the regular principal plus your extra.")
BAD=['—','–','crucial','quietly','unlock','navigate','free money','.gov','http']
for k,v in C.items():
    for x in BAD:
        for f in('cap','fc','rep','alt'): assert x not in v[f].lower(),(k,f,x)
    open(f't/{k}.txt','w').write(v['cap'])
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False); print(len(C),{k[-5:]:len(v['alt']) for k,v in C.items()})
