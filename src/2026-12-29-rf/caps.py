import json,re
O=json.load(open('out.json'));C={}
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
END="R.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def add(k,tag,body,fc,r1,r2,alt,ig=0):
    i=[x for x in O if x.endswith('-'+k)][0];pg,f,h=O[i];tag='#thewaystowealth'+tag;body=body.strip()
    C[i]={'page':pg,'file':f,'head':h,'cap':f'{body}\n\n{tag}\n\n{PS}\n\n{END}','ig':f'{body}\n\n{tag}\n\n{END}' if ig else '','fc':fc,'rep':[r1,r2],'alt':alt}
add('WAGE','money','''💵 If you earn the minimum wage in one of 16 states, your check should be a little bigger this month. Their minimum wage went up on January 1. Michigan's went up the most, by $1.27 to $15.00.

Find your state on the card. Blue means it went up, and the small number is how much.

Rhode Island added a full dollar and is at $17.00 now. Virginia added 98 cents and is at $13.75. Washington is still the highest state at $17.73, and D.C. is higher than any state at $18.40.

In 20 states, it's still the federal $7.25. That number hasn't changed since 2009.

A raise that looks small by the hour adds up. In Michigan, $1.27 more for 40 hours a week comes to about $2,642 over a year, before taxes.

Some places change later. D.C. and Oregon adjust theirs on July 1. New York didn't change on January 1. It's $17.00 in New York City, Long Island, and Westchester, and $16.00 in the rest of the state.

Your city may pay more than your state does. Many set their own, so look up both.

Then check your first paycheck of the year. The new rate is for hours you worked on or after January 1, so a check that covers both years can have two rates on it. The pay period is printed on the stub. If it looks wrong, show it to whoever does payroll. If they won't fix it, your state labor department takes complaints.

And if you pay a sitter or somebody who helps with your parents by the hour, check your state's rule. The new rate may apply to you, too.''',
"Some states let small employers pay less, and many let tipped workers get a lower rate as long as tips make up the rest. Which row is yours, and does your city pay more than your state?",
'(To "I work for tips. Does this count for me?") It does, but how depends on your state. In most states, your employer can pay a lower hourly rate, and your tips have to bring you up to the minimum. If they don\'t, your employer has to pay the difference.',
'(To "My state went up but my check didn\'t") If you already make more than the new minimum, your employer doesn\'t have to raise it. If you don\'t, look at the dates on the pay stub first. If the pay period was in December, the raise won\'t be on it yet. If it was January, ask payroll. If that doesn\'t fix it, file a complaint with your state\'s labor department.',
"Minimum wage in all 50 states and D.C. on January 1, 2027. 16 states raised it, led by Michigan, up $1.27 to $15.00. Rhode Island is $17.00, Virginia $13.75, California $17.40, Connecticut $17.48, and Washington is the highest state at $17.73. D.C. is $18.40. 20 states are at the federal $7.25. New York is $16.00, or $17.00 in and around New York City.",1)
add('SS9','socialsecurity','''🗓️ If you work, get SSI, or get Social Security disability, some Social Security numbers changed on January 1. The yearly raise is only one part of it.

Start with work. Full retirement age is 67 for people born in 1960, and they turn 67 this year. If you were born in 1959, yours was 66 and 10 months.

You pay Social Security tax on up to $192,300 of your pay in 2027. If you make that or more, the most you'll pay is $11,922.60, and your employer pays the same. If you work for yourself, you pay both halves.

The biggest check for somebody who starts at 70 this month is $5,358. You'd need to earn the top amount every year since you were 22, so don't measure yourself against it.

If you get SSI, the most the federal government pays is $1,029 a month, or $1,544 for a couple. Some states add more.

Here's one for parents. A student under 22 who gets SSI can now make $2,500 a month, up to $10,080 for the year, before it counts against the check. If your child wants a summer job, that's a good number to know.

If you get Social Security disability (SSDI, not SSI), two numbers matter before you take a part-time job. Make more than $1,270 in a month and you use up one of nine trial work months. Your check keeps coming during those. After they're used up, making more than $1,770 usually means Social Security thinks you can work. It's $2,950 if you're blind.

One thing didn't change. To get SSI, you still can't have more than $2,000, or $3,000 for a couple. It's been that way since 1989. Your home and usually one car don't count.''',
"If you get Social Security disability (SSDI) and you're thinking about a part-time job, write down $1,270 and $1,770 before you say yes. Which of these nine applies to you or somebody in your family?",
'(To "I was born in 1959. What\'s mine?") Yours is 66 and 10 months. If you were born in 1960 or later, it\'s 67. You can start as early as 62, but the check is smaller for life.',
'(To "Can my son keep his SSI if he works this summer?") Often, yes. If he\'s under 22 and regularly in school, the first $2,500 he makes in a month doesn\'t count, up to $10,080 for the year. Tell Social Security about the job and keep the pay stubs.',
"9 Social Security changes now in effect for 2027. Working: full retirement age reaches 67 for people born in 1960; the most tax you can owe is $11,922.60; the biggest check at 70 is $5,358 a month. SSI: $1,029 for one person, $1,544 for a couple, and a student can earn $2,500 a month that doesn't count. Social Security disability (SSDI): work limits of $1,770, $2,950 if blind, and $1,270 for a trial work month.")
add('STEP','estate','''🏠 You want your kids to have the house. When you give it to them can decide how much tax they pay when they sell it.

Say you paid $80,000 for it, and it's worth $500,000 now.

Give it to them today, and they get your $80,000 along with it. If they sell for $500,000, that's a $420,000 gain. At the 15% rate, it's about $63,000 in capital gains tax. A gain that big usually brings another 3.8% tax on part of it, too.

Leave it to them when you die, and their cost is generally what the house is worth that day. If they sell soon after, there's little or no gain to tax.

There are a few ways to do that. A will works, but the house goes through probate.

A transfer-on-death deed skips probate. You still own the house, you can change your mind, and it only takes effect when you die. More than 30 states and D.C. allow it. You have to record it while you're alive.

A living trust works, too, if you really put the deed in the trust's name. If you sign the trust and leave the house in your own name, it won't skip probate.

The one to think hard about is adding a child to the deed now. Half of the house becomes a gift that day. And if your child gets sued or divorced, somebody could come after the house while you're living in it.

You don't have to pay off the mortgage first. A child who inherits the house and moves in can generally keep the loan. The payments still have to be made.

One more thing. If you might need Medicaid to pay for a nursing home in the next five years, talk to an elder law attorney before you give away any part of the house. A gift can delay it.''',
"It doesn't have to be a child. A niece or a friend who inherits the house gets the same new cost. Did your parents put anybody on the deed, and how did it work out?",
'(To "Does the house have to be paid off?") No. If your child inherits it and moves in, federal law generally lets them keep the loan and make the payments. If they don\'t plan to live there, call the loan company and ask before you count on it.',
'(To "My state doesn\'t have that deed") Then a living trust can do the same job, as long as the house is moved into the trust. It usually costs more to set up, so get a price from an attorney. It goes by where the house is, not where you live.',
"How to give your kids the house without losing the step-up. You paid $80,000. It's worth $500,000, and your child sells right away. Give it now: a $420,000 taxable gain and $63,000 of capital gains tax at 15%. They inherit it: their cost starts over and it's $0. A will, a transfer-on-death deed, and a living trust keep the step-up. Adding a child to the deed makes half a gift today.")
add('CARS250','cars','''🚗 If you want a car that lasts, start with this list. At 12,000 miles a year, 250,000 miles is about 21 years of driving, and these 27 models have the best odds of getting there.

The Toyota Sequoia is first at 42.3%. That's about 4 in 10. For the average vehicle, it's 5.4%, or about 1 in 18.

The numbers come from iSeeCars, which studied more than 395 million cars and trucks.

Toyota and Lexus have 15 of the 27 spots. Honda and Acura have 10. The only other two are the Mercedes-Benz G-Class and the Chevrolet Suburban.

You don't need a big SUV to make the list. The Honda Civic is at 15.0%, almost three times the average. The Toyota Prius is at 11.5%.

If you've been worried about how long a hybrid lasts, look at the Lexus RX. The hybrid is at 28.9%, and the regular one is at 12.8%. The Toyota Avalon went the other way.

Big work trucks are on a separate list. The Ram 3500 leads that one at 31.9%, which would put it fourth on this card.

These are odds, not a promise. How the last owner treated it matters a lot, too. Before you buy a used one of these, ask for the service records, and pay a mechanic who doesn't work for the seller to look it over.

And a car that lasts only saves you money if you keep it. If you're making a payment now, picture the first month without one. Keep the car, send that same payment to savings, and you may be able to pay cash for a good part of the next one.''',
"The average truck's odds in the same study were 11.1%, about double the average for all vehicles. What's the most miles you ever put on one car?",
'(To "Where\'s Subaru?") No Subaru made the 27. That doesn\'t mean yours won\'t get there. It means the odds for those models came out lower in this study. Good care can beat the average.',
'(To "My Ram 3500 has 300,000 miles on it") That one did well, too. iSeeCars ranks heavy-duty trucks separately, and the Ram 3500 was first at 31.9%. What did you do to keep it going that long?',
"27 cars most likely to reach 250,000 miles, by odds. Toyota Sequoia 42.3%, Lexus LS 38.8%, Toyota 4Runner 33.1%, Lexus RX Hybrid 28.9%, Toyota Tundra 28.2%, Toyota Tacoma 25.0%, down to Honda Civic 15.0%, Toyota Prius 11.5%, and Honda Odyssey 10.7%. The average vehicle is 5.4%. Heavy-duty trucks are ranked separately, led by the Ram 3500 at 31.9%.",1)
add('AGES','retirement','''⏳ Nine ages change what you can save, take out, or collect. Miss the one at 65, and you could pay more for Medicare for as long as you have it.

At 50, you can put more away. In 2027, that's $8,500 on top of the regular $25,500 in most 401(k)s, and $1,100 extra in an IRA.

From 60 through 63, the extra 401(k) amount goes up to $11,750 if your plan allows it. The year you turn 64, you're back to $8,500.

If you leave your job the year you turn 55 or later, you can take money from that job's 401(k) without the 10% extra tax. It only works for that plan. Move the money to an IRA first, and you'd usually have to wait until 59½.

At 62, you can start your own Social Security retirement check, but it can be up to 30% smaller. If you were born in 1960 or later, the full amount comes at 67. After 70, waiting doesn't add anything.

At 65, it's Medicare. You get seven months to sign up, starting three months before your birthday month. If you're still working and covered by that job's plan, you can usually wait. If the company has fewer than 20 people, ask before you do.

Then there's the one you can't skip. At 73 or 75, depending on when you were born, you have to start taking money out of most retirement accounts. If you don't, there's an extra tax.

Find the next one coming up for you and put it on your calendar six months early. That gives you time to ask questions before it matters.''',
"If you turn 64 in 2027, the bigger 401(k) amount is over for you and you're back to $8,500. Which age comes up next for you?",
'(To "I\'m a widow. Can I start before 62?") Usually, yes. Survivor benefits can start at 60, or 50 if you have a disability. Remarrying before 60 can change that. The check is smaller if you start early. You may be able to take one first and switch to your own later, so ask Social Security to show you both.',
'(To "I\'m 57 and got laid off. Can I use my 401(k)?") If it\'s the plan from the job you just left, you can usually take money out without the 10% extra tax. You\'d still owe income tax. Don\'t move it to an IRA first, or you\'d usually have to wait until 59½.',
"Key retirement ages in 2027. 50: $8,500 extra in most 401(k)s and $1,100 in an IRA. 55: the Rule of 55. 59 and a half: the 10% tax ends. 60 to 63: $11,750 extra. 62: earliest Social Security retirement check. 65: Medicare, a 7-month window. 67: full Social Security if born in 1960 or later. 70: your check stops growing. 73 or 75: required withdrawals.")
add('NEED100','retirement','''💵 If you make $100,000, you may have heard you need $2.5 million to retire. For the couple on this card, it's closer to $1.1 million.

The $2.5 million is 25 times your pay. But you don't live on all of your pay if you're saving some of it.

Say you save 25%. You're living on $75,000 a year, and that includes your taxes. Twenty-five times that is $1,875,000.

Then there's Social Security. The average retired couple who both collect gets about $3,355 a month in 2027, or about $40,000 a year. So your savings only have to cover the other $35,000. Twenty-five times that is $875,000.

If you stop working at 62 but wait until 67 to collect, your savings have to cover that $40,000, too, for five years. That's about $200,000 more. Now you're at $1,075,000.

Do it with your own numbers. Write down what you spend in a year, with taxes. Take out Social Security and any pension. Multiply what's left by 25. Then add the years before the checks start.

Watch two things. If you retire before 65, you have to pay for health insurance, and that isn't in this example. And if you save less than 25%, you're spending more, so your number is higher.

The 25 comes from looking at how past markets did over 30 years. It's a guide, not a guarantee, and it doesn't count fees.

Now look at what ends before you retire. If $15,000 of your spending is a mortgage that'll be paid off, you need about $375,000 less.''',
"Every $1,000 a month you won't have to spend takes about $300,000 off your number. What's one bill you won't have when you retire?",
'(To "What if I\'m single?") Same steps, but use your own Social Security amount instead of the couple\'s average. With one check coming in, your savings usually have to cover more of what you spend.',
'(To "What about taxes?") They\'re in the $75,000. Money from a regular 401(k) or IRA is usually taxed when you take it out, so count that as part of your spending. If a lot of yours is in a Roth, you may need less.',
"What a $100,000 household needs to retire, one example with bars to scale. 25 times pay: $2,500,000. 25 times the $75,000 they spend: $1,875,000. After about $40,000 a year of Social Security: $875,000. Add $200,000 to retire at 62 and collect at 67: $1,075,000. Yearly spending, minus Social Security and any pension, times 25, plus the years before the checks start.")
add('FULLCOV','insurance','''🚗 You paid off the car. The bank can't make you carry full coverage anymore. So should you drop it?

Here's a quick way to check. Take what the car is worth and divide by 10. If collision and comprehensive cost you more than that in a year, think about dropping them.

A $20,000 car gives you $2,000. The two coverages averaged about $800 a year in 2024, so most people should keep them.

A $5,000 car gives you $500. The average is already more than that. Now it depends on your own price.

To find it, look at the declarations page of your policy. Collision and comprehensive each have their own line. If it's a six-month policy, double the number.

Then think about what you'd really get. With a $1,000 deductible, the most they'd pay on a $5,000 car is about $4,000.

You don't have to drop both. Comprehensive covers things like theft, hail, and hitting a deer, and it's usually the cheaper one. In 2024, it averaged about $283 a year, against $516 for collision.

But be honest about your savings. If somebody steals the car tomorrow and you couldn't buy another one, keep the coverage, whatever the math says.

Two things to keep either way. Liability pays for what you do to other people, and almost every state makes you have it. Uninsured motorist helps when the other driver doesn't have any insurance.

And if you bought gap insurance with the loan, it doesn't do anything now. Ask if you can cancel it.''',
"If the price on your policy is for six months, double it before you compare. What's your car worth, and what are you paying for those two?",
'(To "What about liability?") Keep it. It pays for the damage and injuries you cause to other people, and almost every state requires it. Dividing by 10 is only for collision and comprehensive.',
'(To "How do I find out what it\'s worth?") Look it up in a pricing guide with your real miles and condition. Then see what a few cars like yours are listed for nearby. Use the lower end, because that\'s closer to what an insurer would pay.',
"When to drop full coverage on a paid-off car. Take the car's value and divide by 10. If collision plus comprehensive cost more than that a year, think about dropping them. A $20,000 car: $2,000 against an average of about $800, so keep it. A $5,000 car: $500 against $800, so run your own numbers. Check the value, both prices, your deductible, and your savings. Keep liability and uninsured motorist.")
add('SPOUSE7','family','''💙 If you lose your husband or wife, you don't have to figure out all the money at once. Start with one call to Social Security.

That call is how you ask for the survivor benefit. It usually starts at 60, or earlier if you have a disability or a young child. You can ask for the $255 death payment at the same time, and you have two years to apply for it.

Most of the rest can wait a few weeks. Here's what changes.

If you were both getting Social Security, you keep one check, not both. If you haven't started your own yet, you may be able to take the survivor check first and switch to yours at 70 if it's bigger.

You can still file your taxes together for the year they died, as long as you don't remarry that year. After that, you usually file as single, and the same income can be taxed at a higher rate. If you have a child who depends on you, you may get the joint rates for two more years.

Medicare can cost more, too. In 2027, one person pays extra above $112,000 of income. For a couple, it's $224,000. It goes by the income and filing status on your tax return from two years back, so the lower line may not reach you right away. If your income dropped when they died, Form SSA-44 asks Social Security to look again.

Don't let anybody rush you on the house. You have two years to sell it and still leave out up to $500,000 of the gain, if you haven't remarried. Write down what it was worth the day they died, because their half gets a new value for taxes.

If they left you an IRA, ask about all three choices before you move it. If you're under 59½, leaving it as an inherited account lets you take money out without the 10% extra tax.

If you know somebody going through this, the best help might be sitting next to them while they make that first call.''',
"Order a few more copies of the death certificate than you think you'll need. The bank, the insurance company, and the retirement plan may each want one. If you've been through this, what do you wish somebody had told you?",
'(To "How long do I have to get the $255?") Two years from the date of death. It usually goes to the husband or wife. If there isn\'t one who qualifies, it can go to a child who does. You have to apply for it.',
'(To "Can I keep both checks?") No. You can\'t add them together. But you may be able to start with one and switch to the other later, so ask them to show you the numbers each way.',
"7 things few people are ready for when a spouse dies. Call Social Security first. You keep one check, not two. $255 one time, apply within 2 years. File jointly for the year they died. One person's 2027 Medicare line is $112,000. 2 years to sell the house and leave out up to $500,000. Their half of what you owned resets for tax. 3 ways to take their IRA.")
add('RIGHTS10','savings','''💼 You can talk about your pay with the people you work with. If your company has a rule against it, that rule is probably illegal.

That's one of 10 on the card. They're federal laws, so they don't change from state to state. Your state may give you more.

If you're on salary and make less than $684 a week, you usually get overtime anyway. If you make more, it depends on the work you really do, not your title.

If you set up before your shift or answer email at night, that time can count as work. Write down the hours.

If you, your husband or wife, your child, or your parent is seriously sick, you may be able to take up to 12 weeks off without pay and keep your job. The company needs 50 or more people, and you need a year and 1,250 hours there.

If you lose your job, you can usually keep the health plan for up to 18 months if the company has 20 or more people. You pay the whole price, and you have 60 days to decide.

If you report something unsafe, OSHA won't give out your name if you ask. And if they fire you for it, you only have 30 days to file. That one's easy to miss.

Not every job is covered. Supervisors, government workers, and farm workers have different rules about talking about pay, and small companies are left out of several of these.

If something's wrong at your job, write down what happened, the date, and who was there. It doesn't cost anything to file a complaint, and they can't legally punish you for it.''',
"Keep your pay stubs and your schedule somewhere that isn't your work computer. If you ever need them, you may not be able to log in. Which of these 10 did you learn about the hard way?",
'(To "My boss says I\'m salaried, so no overtime") Being on salary doesn\'t settle it. If you make less than $684 a week, you usually get overtime. If you make more, it depends on what you really do all day. The Labor Department\'s Wage and Hour Division can tell you.',
'(To "There are only 8 of us") Some of these can still cover you, like overtime, getting paid for all your hours, and a safe place to work. The ones with a bigger number next to them don\'t. Check your state, too, because some have rules for smaller companies.',
"10 rights you have at work under federal law. Talk about your pay. Overtime, even on salary, if you make under $684 a week. Pay for all your work. Changes for a disability, 15 or more employees. 12 weeks of leave, 50 or more. 18 months of your health plan, 20 or more. Pregnancy and pumping. A safe place to work. 60 days' notice of a big layoff, 100 or more. No payback for using these.",1)
add('DEBIT4','savings','''💳 If you have to swipe at a gas pump, don't use your debit card. If a thief copies it, the money comes out of your checking account.

The black stripe on the back gives the same information every time. A skimmer hidden in the slot can read it, and somebody can put it on a fake card. When you tap or insert the chip, the card makes a code that only works once.

A debit card has a PIN, too. Thieves will hide a tiny camera or put a fake keypad over the real one. With your card number and your PIN, they can take cash out of an ATM.

You can get it back, but it takes time. The bank has 10 business days to look into it, or 20 if your account is new. If it needs longer, it generally has to put the money back while it finishes. But your rent and your car payment might come out before then.

With a credit card, it's the bank's money that's missing. The most you can owe for charges you didn't make is $50 by law.

So here's what to do. Tap your phone or your card when you can. If you can't, insert the chip. If the pump only takes a swipe, use a credit card.

If a debit card is all you have, run it as credit so you don't type your PIN. Or go inside and pay.

Turn on alerts for every charge, so you'll know the same day. And if you see one you didn't make, call the bank right then. The longer you wait, the more you could lose. Look over your statement every month, too, in case you miss an alert.''',
"Give the card slot a tug before you use it. If it moves, or looks different from the pump next to it, go inside and pay. Has your card ever been copied?",
'(To "Is my debit card safe on my phone?") It\'s a lot safer than a swipe, because the store never gets your real card number. It\'s still your debit card, though, so the money still comes out of checking.',
'(To "How do I run debit as credit?") When the pump asks debit or credit, pick credit. The money still comes out of your checking, but you don\'t type your PIN. Some pumps will ask for your ZIP code instead.',
"4 reasons not to swipe your debit card. The stripe can be copied: skimming costs more than $1 billion a year, by the FBI's estimate. Your PIN can go with it. It's your money, not the bank's. Getting it back takes time: the bank gets 10 business days. Tapping your phone sends a stand-in number and a one-time code. If a pump only takes a swipe, use a credit card.",1)
add('VET24','savings','''🇺🇸 If your husband or wife died because of their service and you'd like to get married again, a rule just changed. A law signed on December 28 ended the age limit for keeping DIC, the VA's monthly payment to survivors.

Before that, you generally had to be at least 55 when you remarried, or you'd lose it.

The law doesn't say what happens if yours already stopped. If that's you, ask a VA-accredited service officer soon. If it can come back, filing within a year of the law could matter for how far back they pay.

Other VA ages didn't change. You can keep CHAMPVA health coverage if you remarry at 55 or older. For the VA home loan and Chapter 35 school money, it's 57. TRICARE, the commissary, and the Survivors Pension generally still stop if you remarry, at any age.

If you don't know where to start, start with one form. VA Form 21P-534EZ covers DIC, the Survivors Pension, and any money the VA still owed when they died.

After that, a lot of it depends on two things. One is the disability rating. The other is how they died. Have both papers in front of you when you call.

Not all 24 are for after a death. If your spouse is living and the VA rates the disability as permanent and total, you may be able to get health coverage and school money now. If you take care of them every day, look at the caregiver stipend.

The burial money for most other deaths went up a little. For a death on or after October 1, 2026, it can be $1,032, plus $1,032 for a plot. If the death was because of their service, it's still up to $2,000.

Don't pay anybody to file for you the first time. An accredited service officer will help at no charge.

If your mom or a friend lost a husband who served, sit down with her and fill out that first form together.''',
"The VA's own pages may still show the old age 55 rule for a while. If you're told no, ask about the law signed December 28, H.R. 9237. Did anybody help your family with the VA, and how did it go?",
'(To "I remarried at 50 and lost my DIC. Do I get it back?") The law doesn\'t say, so don\'t count on it yet. But don\'t wait to ask, either. If the VA says yes, filing within a year of December 28, 2026, could matter for how far back they pay. An accredited service officer can help you file, and they don\'t charge.',
'(To "Did he have to die from something in the service?") Not always. DIC can also be paid if he was rated totally disabled for a long time before he died, usually at least 10 years. There\'s also the Survivors Pension, which goes by wartime service, your income, and what you own.',
"24 benefits for a veteran's spouse or widow, in three groups. New: a law signed December 28, 2026, ended the age limit on remarriage for DIC. Remarry at any age and keep DIC, the Fry Scholarship, and national cemetery burial. At 55 or older, keep CHAMPVA. At 57 or older, keep the home loan and Chapter 35. Start with VA Form 21P-534EZ.")
add('POA7','savings','''🔑 You have a power of attorney for your mom, so you think you're set. Then you try to handle her Social Security, and they don't accept it.

That's not a mistake on your part. Social Security uses its own system. If she can't manage her benefits someday, it picks a person to do it, called a representative payee. She can name up to three people ahead of time in her my Social Security account.

Medicare wants her permission in writing. She can file one form, and then they can talk to you.

The IRS has two. Form 8821 lets you see her tax records. Form 2848 lets you act for her.

Savings bonds catch people. The Treasury wants the power of attorney to say it's durable, or to be less than two years old. So pull hers out and look for that word. With the right one, you can cash the bonds for her, but you can't put them in somebody else's name.

Banks and brokerages usually do take a power of attorney. But some want their own form, and they may take a while to look it over. Bring a copy in now, while she can still walk in with you.

While you're there, ask who gets the account when she dies. A power of attorney stops that day. A payable-on-death form is what takes over.

Then do the phone. Set up a Legacy Contact on an iPhone, or Inactive Account Manager on a Google account.

And don't just use her password. Social Security says her account is only for her, and using it for her can get you in trouble.

Pick two of these and do them together the next time you visit.''',
"Look for the word durable in the power of attorney. In some states, one without it stops working when the person can't make decisions anymore. Has a bank or an agency ever turned one down in your family?",
'(To "I already log in to my dad\'s account for him") A lot of families do. Social Security says the account is only for him, though. Have him name you as an advance designee, and sit with him when he signs in. If he can\'t manage his money anymore, apply to be his representative payee.',
'(To "Does a power of attorney work after she dies?") No. It ends that day. After that, the executor handles what\'s in her name, and anything with a beneficiary goes to the person she listed.',
"7 accounts that need more than a power of attorney. Social Security: name up to 3 advance designees. Medicare: file the Authorization to Disclose form. The IRS: Form 2848 or 8821. Savings bonds: yours has to be durable or under 2 years old. Bank accounts: give the bank yours now. Brokerage accounts: add a trusted contact. Phone and email: set an Apple Legacy Contact or Google Inactive Account Manager.")
add('TSA8','savings','''✈️ It's easy to lose your phone in the gray bin at the airport. So don't put it in there. Put it in your bag.

TSA says the same thing. Take what's in your pockets, like your phone, keys, and wallet, and put it in your carry-on instead of the bin.

Think about what happens at the end of the belt. You're putting your belt back on or looking for your kid, and there are people behind you. If you have eight loose things, that's eight chances to leave one. If they're all in one zipped pocket, you grab the bag and go.

The best time to do it is while you're standing in line. Get your ID out and keep it in your hand. Once they've looked at it, it goes back in your wallet, and your wallet and phone go in the bag. Then zip it.

Watch, earbuds, sunglasses, loose change. Same pocket.

Some things still go in a bin in a regular lane. That's your laptop, your liquids, your jacket, and your belt. With PreCheck, they usually stay where they are. And some airports have newer scanners that let you leave the laptop in your bag, so listen for what the officer says.

If you're traveling with kids, give one adult the job of picking up. The other one walks the kids through and waits. Before you leave the area, look back at the belt once.

One more thing. Don't walk through the scanner until your bag has gone into the machine. If you go first, it could sit there where somebody else can reach it.

If you do leave something, contact TSA's lost and found for that airport the same day. They keep things people leave at the checkpoint.''',
"Tape a card with your name and a phone number you can still answer to the back of your laptop. They all look alike in a bin. What's the worst thing you ever left at the airport?",
'(To "Do I still have to take my shoes off?") Usually not. TSA stopped asking everybody to take them off in July 2025. An officer can still ask you to if something needs a closer look.',
'(To "What if somebody takes my bag off the belt?") Tell an officer right away, before you leave the checkpoint. There are cameras, and it\'s a lot easier to sort out while that person is still in the airport.',
"8 things for your bag, not the TSA bin: phone, wallet, keys, watch, loose change, earbuds, sunglasses, and bulky jewelry. Loose in a bin, that's eight things to grab or forget. Zipped in your bag, one thing goes in and one comes out. In a standard lane, your laptop, liquids bag, belt, and jacket still go in a bin. Zip the pocket before your bag touches the belt.",1)
add('TEEN29','savings','''🚙 Your teenager needs a car, and you don't want to spend $30,000 on it. You also want it to be safe. You can do both for less than $20,000.

IIHS, the group that crash tests cars, and Consumer Reports put together a list of 29 they call Best Choices. The cheapest is a 2018 Mazda CX-5, starting around $13,100. If you'd rather have a car than an SUV, the Mazda 3 starts at $13,200 and the Toyota Camry at $17,300.

Every one did well in a tough crash test, has automatic braking, and has decent headlights. A new driver needs all three, especially at night.

You won't see a pickup, a minivan, or a big SUV on it. The big ones are harder to handle and take longer to stop. You won't see tiny cars, either, because they don't protect you as well.

Look for the star on the card. Those only count if the car was built after a certain date. It's on the label inside the driver's door.

The prices are from April 2026, for the oldest year on the list. Newer ones cost more, and yours will depend on the miles.

Before you buy, do three things. Look up the VIN to see if there's an open recall. The dealer fixes those at no charge. Pay a mechanic who doesn't work for the seller to look it over. And call your insurance company with the VIN before you say yes, because adding a teenager can cost more than you think.

If $13,000 is too much, IIHS has a second list called Good Choices, and all of those start under $10,000.''',
"The cheaper list has cars like the Honda Civic from 2014 and the Honda Accord from 2013. They passed the same crash tests, but they may not have automatic braking. What was your first car, and would it have made either list?",
'(To "Why isn\'t my truck on here?") IIHS leaves big trucks and SUVs off this list because they\'re harder to handle and take longer to stop. For a new driver, that matters. It doesn\'t mean your truck isn\'t safe with you driving it.',
'(To "What about a new small car?") Weight matters in a crash. Every car on this list is more than 2,750 pounds. A smaller new car can have great features and still get the worst of it against something bigger.',
"29 safe used cars for teens under $20,000, the Best Choices from IIHS and Consumer Reports, May 2026 list. Small cars: Mazda 3 $13,200. Midsize cars: Nissan Maxima $15,200, Toyota Camry $17,300. Small SUVs: Mazda CX-5 $13,100, Subaru Forester $15,900. Midsize SUVs: Mazda CX-9 $16,200, Ford Explorer $18,400. Large car: Genesis G80 $19,700. Prices are for the oldest year listed.",1)
add('YEARS180','savings','''💰 Two couples each make $180,000. One spends $70,000 a year and could retire in about 17 years. The other spends $120,000, and it takes about 44.

They have the same pay, and they both start with nothing saved. The only difference is what they spend.

Spending counts twice. When you spend less, you have more left to save. You also need less when you retire, because you're used to living on less.

Here's how it works. A rough rule is that you need about 25 times what you spend in a year. It was built for about 30 years of retirement, so if you stop a lot earlier, you'd want more. If you spend $70,000, that's $1.75 million. If you spend $120,000, it's $3 million.

So say you cut $10,000 a year. You save $10,000 more, and the amount you need drops by $250,000.

Look at the bottom of the card, where it really adds up. Going from $110,000 to $120,000 of spending adds about nine years.

You may make more or less than $180,000. The rate column still helps you. If you save half of your take-home pay, it's about 17 years. If you save 21%, it's about 35.

This isn't a promise. It uses 5% a year after inflation, and real markets don't go in a straight line. It doesn't count Social Security, either, so for most people it'd be sooner. And if you already have savings, you're ahead of your row.

You don't have to jump from the bottom to the top. Find your row, then look at the one above it. What would you have to change to get there? For a lot of families, it's as simple as one car payment.''',
"One car payment of $833 a month is $10,000 a year. That's one row on this card. Which row is closest to your house, and what would move you up one?",
'(To "Who can live on $40,000?") Not many couples who make $180,000 do. The top rows are there so you can see how it works. Going from $100,000 to $90,000 still takes about five years off.',
'(To "Does this count my 401(k)?") Yes. What you put in your 401(k) and IRA counts as savings, and so does what your employer adds. We kept the taxes simple, so if you use a regular 401(k), your tax bill is lower and you\'d have a little more to work with.',
"Years until you can retire, by what you spend each year, for a couple with $180,000 of pay, about $140,000 after taxes, and $0 saved. Spend $40,000: 8 years. $50,000: 11. $60,000: 14. $70,000: 17. $80,000: 20. $90,000: 24. $100,000: 29. $110,000: 35. $120,000: 44. $130,000: 58. Assumes 5% a year after inflation and 25 times yearly spending.",1)
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
BAN=r"[—–]|\bfree money|claim your|you're owed|quietly|crucial|dive into|unlock|navigate|game-chang|Here is what|worth noting|\.gov|\.com|apply now|act now"
for k,c in C.items():
    for f in('cap','fc','alt','rep'):
        t=' '.join(c[f]) if f=='rep' else c[f]
        m=re.findall(BAN,t,re.I)
        if m: print(k,f,m)
    if len(c['alt'])>500: print('ALT long',k,len(c['alt']))
    print(k[12:],len(c['cap']),len(c['ig']))
