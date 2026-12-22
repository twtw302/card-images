import json
C={}
PS="P.S. When you join my Friday email on the Ways to Wealth home page, I'll send you my book, 50 Lessons Every Adult Should Know About Money, as a PDF."
D="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def c(k,tag,body,fc,alt,r1,r2):
    k=('rj' if tag=='savings' else 'twtw')+'-rer-'+k
    t='#thewaystowealth'+tag; b=body.strip()
    C[k]=dict(body=b,tag=t,fc=fc,alt=alt,r1=r1,r2=r2,text=f'{b}\n\n{t}\n\n{PS}\n\nR.J. Weiss, CFP®\n\n{D}',igtext=f'{b}\n\n{t}\n\nR.J. Weiss, CFP®\n\n{D}')
c('ship-counselor-every-state','medicare','''
📞 Your mother's Medicare plan drops her doctor in January, and the first person who calls to help is paid to enroll her in something else. There is another number to try.

Every state has a State Health Insurance Assistance Program, or SHIP. The counselors are trained, the program is federally funded, and nobody earns a commission on what she picks. A few states use their own name for it, so the card lists both the name and the number.

Fall open enrollment is over, but one window is still ahead. From January 1 through March 31, someone already in a Medicare Advantage plan can make one change. She can move to a different Advantage plan, or go back to Original Medicare and add a drug plan.

Ask one question before going back to Original Medicare. Can she still get a Medigap policy? In most states an insurer can ask about her health and turn her down once her first six months are over. A SHIP counselor will know the rule in her state.

They can also help with things that have no deadline this week:

A bill or a denial that looks wrong.
Extra Help with drug costs, for people with limited income.
A Medicare Savings Program that may pay the Part B premium.
Signing up for the first time at 65, or after leaving a job.

Have her Medicare card, her list of drugs, and her doctors' names ready. The counselor will ask for all three.

If you are helping a parent, call the state where they live, not the state where you live.

January is a busy month for these offices. If you get voicemail, leave a message and try again in a few days.
''','One thing to have on paper before the call is a list of every prescription with the dose. Plans can cover the same drug at very different prices. Who in your family handles the Medicare paperwork?',
'Phone numbers for the State Health Insurance Assistance Program in all 50 states, D.C., Puerto Rico, Guam, and the Virgin Islands, with each state\'s program name. A note says Medicare Advantage members can switch once from January 1 to March 31.',
'SHIP counselors do not sell or enroll you for a commission. They explain the options, and you make the decision. Many are trained volunteers.',
'If you only have Original Medicare with a drug plan, the January to March window does not apply to you. Your next regular chance is the fall, unless something like a move or a loss of coverage gives you a special period.')
c('20-worst-states-retire','retirement','''
📍 A couple can move to save $9,000 a year on housing, then find out the nearest specialist is two hours away. A state's overall rank hides that kind of trade.

WalletHub scored all 50 states for retirees on cost, quality of life, and health care. Kentucky came in last, at 50th. This card shows the bottom 20, along with the one area that hurt each state most.

Two states near the bottom got there in opposite ways. Mississippi ranks 9th for cost and 49th for health care. New York ranks 50th for cost and 12th for both quality of life and health care. If your pension covers the bills and you see three specialists, New York may suit you better than its rank suggests.

Tennessee is another one to look at closely. It ranks 4th for cost, which is a big reason people move there, and 44th for health care.

If your own state is on this list, that is not a reason to leave. The ranking cannot see your paid-off house, your church, your doctor of 20 years, or the grandkids down the road. Those are worth more than a few points on somebody's scale.

If you are thinking about a move, try this before you sell anything:

Spend two weeks there in the worst month, not the best one.
Price your own health plan and car insurance at the new address.
Ask a doctor's office how long a new Medicare patient waits.
Add up the property tax on the house you would really buy, not the state average.

Then ask which of the three columns on this card you could live with being bad.
''','Rankings like this one add up dozens of measures, and small score gaps do not mean much. The spread between 31st and 40th is under 3 points. Is your state on this list, and would you agree?',
'WalletHub\'s 2026 ranking of the 20 lowest-scoring states for retirees, from Kentucky at 50 to Nebraska at 31, with each state\'s rank for cost, quality of life, and health care. The weakest area for each is in red.',
'This is the January 2026 edition, which was the latest one out when I posted. WalletHub usually updates it early in the year, so the order may shift soon.',
'The top 30 are not on this card because the list would not fit at a readable size. The full ranking is on WalletHub\'s site under Best States to Retire.')
c('4-retirement-rules-update','retirement','''
🧭 Two neighbors both earn $120,000. One spends $60,000 a year. The other spends $105,000. The old rule tells them to save the same amount for retirement, and that cannot be right for both of them.

That is the trouble with four rules of thumb almost every saver has heard. They were built to be easy to remember, and they leave out the part that is specific to you.

Saving 15% a year is a good target, but life does not come in even years. Day care, a layoff, or a new roof can take you to 5%. An empty nest and a paid-off car can take you to 25%. What counts is the average over a career.

The stock rule needs a look too. Subtracting your age from 100 puts a 65-year-old at 35% in stocks. Many planners now start from 120, which gives 55%. A longer retirement needs some growth. It still has to be a mix you can hold through a bad year.

Ten times your salary is a rough stand-in for ten times your needs. Start with what you spend, subtract Social Security and any pension, and plan for what is left.

The 4% rule was updated by the man who created it. Bill Bengen's newer research, with a broader mix of investments, came out at 4.7%. He was testing the worst retirement date on record, so many people could have taken more, and nobody knows in advance which group they are in.

If you do one thing this week, add up last year's spending. Bank and card statements will get you most of the way in an hour. Three of these four numbers depend on it.
''','For the spending total, count the bills that do not come every month too: property tax, insurance, car repairs, and gifts. Those are what people leave out most often. Which of these four rules did you grow up hearing?',
'Four retirement rules of thumb with updates for 2027: 15% savings as a career average, 120 minus age for stocks, plan from spending instead of salary, and Bill Bengen\'s move from 4% to 4.7% withdrawals.',
'The 4.7% figure assumes a 30-year retirement, a diversified mix of stocks and bonds, and a tax-advantaged account. Someone retiring at 55 needs the money to last longer, so a lower starting rate makes sense.',
'120 minus your age is a starting point, not a prescription. If a pension and Social Security cover all your bills, you could reasonably hold more stocks or fewer. The income you can count on matters more than the formula.')
c('renting-vs-buying-400k-home','housing','''
🏠 A couple can buy a $400,000 home for about $2,995 a month or rent a similar one for $2,300. The rent looks like the cheaper choice. Whether it really is depends on what happens to the other $695.

I ran both households forward, month by month. The buyer puts 20% down at 7.15%, the average 30-year rate on December 17, and pays property tax, insurance, and upkeep. The renter invests the down payment, the closing costs, and the monthly difference.

Five years in, the renter is ahead, even with the home gaining 4% a year. Buying has big costs at both ends, and five years is not enough time to spread them out.

After that, one number decides it. If the home gains 4% a year, buying pulls ahead in year 9. If it gains 3%, it takes until year 25. Nobody knows which one your street will get.

A few things tilt it for real families:

If the renter spends the $695 instead of investing it, the buyer comes out ahead, and the gap grows every year. That is how it goes for many people.
Rent keeps going up. The loan payment does not.
If rates fall, an owner can refinance. A renter gets no such break.
A roof, a furnace, or a job in another city can wreck the owner's math in a year.

There is also the part no table can show. Some people sleep better when nobody can raise their rent. Others sleep better knowing the furnace belongs to somebody else.

This is one made-up example, not a forecast. Change the rent, the price, or how long you will stay, and the answer changes too. Start with how long you will stay.
''','The one input I would change first is rent. If a similar place costs $2,600 instead of $2,300, buying pulls ahead in year 8 even with the home gaining only 3% a year. What does a comparable home rent for where you live?',
'Table comparing the net worth of a buyer and a renter after 5, 10, 20, and 30 years on a $400,000 home, with home gains of 3% and 4% a year. Buying pulls ahead in year 25 at 3% and year 9 at 4%.',
'The buyer\'s figure is after a 6% cost to sell and paying off the loan. Neither figure counts income tax. The renter could owe tax on investment gains, while homeowners can often exclude a large gain on a sale, so taxes would tilt this toward the buyer.',
'A shorter loan, a bigger down payment, or a lower rate could each move the crossover earlier. So would buying a smaller house than the one you would rent.')
c('lost-your-home-tomorrow','insurance','''
📱 Close your eyes and list everything in your kitchen drawers. Most people run out after about 15 things. After a fire, an insurance company may ask you to do that for the whole house.

A video fixes most of it, and you already own the camera. Walk through one room at a time. Open the closets and drawers. Say what each thing is, about what you paid, and where you got it. Ten or fifteen minutes covers most homes.

It does not need to look good. It needs to show that you owned the thing and what condition it was in.

Then get the video out of the house. A phone burns the same as a couch. Upload it to whatever cloud service you already use, and send a copy to one family member.

The places people forget are the ones that add up: tools in the garage, holiday boxes in the attic, winter coats, bedding, and the freezer.

While you are at it, look up two things on your policy.

Is your coverage for belongings "replacement cost" or "actual cash value"? Replacement cost pays to buy a new one. Actual cash value subtracts for age, so a 10-year-old TV may be worth very little.

And what is the limit on jewelry, art, or collectibles? Many policies cap those at a low amount unless you list the item separately.

Renters need this too. The landlord's insurance covers the building. It does not cover your things.

If you gathered with family this week, this is an easy job to do for a parent before you all head home. Do yours while you are thinking about it.
''','For the big things, take one photo of the receipt or the serial number plate too. That helps with warranty claims as well as insurance. What is the one thing in your home you would have the hardest time proving you owned?',
'Three steps for a home inventory video: open your phone camera, say what each item is and what you paid, and save it outside the house. A $100 rule, easy-to-forget places, and a quote from R.J. Weiss.',
'Updating it once a year is enough for most homes. Pick a date you will remember, or redo one room whenever you make a big purchase.',
'A video is not required to file a claim, and you can still be paid without one. It makes the list faster to build and harder to argue with.')
c('best-day-to-retire-2027','retirement','''
📅 Someone retiring this month with six weeks of unused vacation could be handed a check for $9,000 or more. Whether that money is taxed with this year's income or next year's comes down to the day it is paid.

Paid in December, it sits on top of a full year of salary. Paid in January, it lands in a year with little other pay. For a lot of people that means a lower tax bracket on the same check.

January also opens a new 401(k) limit. For 2027 it is $25,500, or $34,000 at 50 and older, and $37,250 if you turn 60 to 63 that year. Some plans let you put a vacation payout in. Many do not, so ask.

December 31 has its own case. It is a clean stop, and one health plan deductible instead of two. If your employer's match requires you to be there on the last day of the year, you have met it.

The bonus is where people lose the most. Many companies pay last year's bonus in February or March, and only to people still on the payroll that day. Leaving six weeks early can cost more than any tax savings.

Your Social Security and most pensions do not care whether your last day is December 31 or January 4. Still, ask your pension office. Some plans count a full month of service or start checks on the first of the month.

There is no single best day. There are three questions for HR: what gets paid out, on what date, and when does my health coverage end?

Get the answers in writing before you give notice.
''','If your last day is December 31 but the payout comes in January, it generally counts as 2027 income. So the pay date matters more than the last day at your desk. Did your employer pay out unused vacation when you left?',
'Table comparing retiring on December 31 with retiring in the first week of January across final pay, 401(k) room, employer match, bonus, and health plan. A large vacation payout or upcoming bonus favors January.',
'Whether unused vacation has to be paid out depends on your state and your employer\'s written policy. Some states treat it as wages. Others leave it to the company.',
'If you are going on Medicare at the same time, line up the start date first. A gap of even one month without coverage can cost more than anything on this card.')
c('85000-retirement-income-2015-2027','taxes','''
🧾 A retired teacher has a $36,000 pension, takes $25,000 from her IRA, and collects $24,000 from Social Security. In 2015 her federal income tax on that was $13,181. On the same income in 2027, it is $7,100.

She did not find a loophole. Three things changed.

The standard deduction for a single filer went from $6,300 to $16,600. She lost a $4,000 personal exemption along the way, and still came out ahead.

The rates came down. In 2015 her last dollars were taxed at 25%. In 2027 they are taxed at 22%, and more of her income sits in the 12% bracket below that.

There is also a new senior deduction of up to $6,000 for people 65 and older. Hers is $5,616, because it starts to shrink once a single filer's income passes $75,000.

That last piece has an end date. The senior deduction runs through 2028. If Congress lets it go, her bill rises about $1,235 a year.

One caution on this comparison. The figures are in each year's dollars. $85,000 bought more in 2015 than it will in 2027, so she is not as far ahead as the two tax bills make it look.

The useful part is the planning. If you expect to convert IRA money to a Roth, or take a big withdrawal for a car or a roof, the next two years may be a good time to price it. A larger withdrawal can also shrink the senior deduction, so run the numbers both ways first.

Your state may tax this income differently, or not at all.

Do you know which bracket your last dollar falls in?
''','The part of her Social Security that is taxed is the same $20,400 in both years, because those income thresholds have not been raised for inflation since they were written. Would you rather see this one for a married couple next?',
'Side-by-side federal tax for a single filer age 67 with $85,000 of pension, IRA, and Social Security income. In 2015 the tax was $13,181. In 2027 it is $7,100. The senior deduction ends after 2028.',
'A married couple gets a larger standard deduction, and each spouse 65 or older can claim the senior deduction. It starts to shrink above $150,000 of joint income.',
'These are figures before any credits. The senior deduction works whether you itemize or take the standard deduction, and you need a Social Security number to claim it.')
c('va-aid-attendance-assisted-living','veterans','''
🎖️ A widow is paying $5,000 a month for assisted living and has never been told that her late husband's service might help pay for it. His discharge papers are in a box in the closet.

The program is called Aid and Attendance. It is added to a VA pension for wartime veterans and surviving spouses who need help with daily life. The veteran did not need to be injured in service, and did not need to have served in combat. A veteran generally has to be 65 or older, or have a permanent and total disability.

For the year that began December 1, a single veteran can receive up to $2,511 a month. With a spouse, up to $2,977. A surviving spouse, up to $1,614. The money is not taxed, and it can go toward care at home, assisted living, or a nursing home.

Most families give up at the income question. They see a pension and a Social Security check and assume it is too much. But the VA lets you subtract care costs you pay yourself. A $5,000 monthly bill can bring countable income close to zero.

There are real limits. Net worth has to be under $169,593, not counting the home or the car. The VA also looks back 36 months for money that was given away, and a transfer can delay the benefit.

If you think it might fit your family, start with two things. Find the DD-214, which shows the service dates. Then file an intent to file with the VA. That can protect your start date for up to a year while you collect the medical forms and bills.

You do not need to pay anyone for a first claim. VA-accredited service officers at the American Legion, VFW, DAV, and your county veterans office can help.

Do you know where your family's discharge papers are?
''','If the DD-214 is lost, the National Archives can usually replace it. Next of kin can ask for one for a veteran who has died. Has anyone in your family used this benefit?',
'Aid and Attendance maximums from December 1, 2026: $2,511 a month for a single veteran, $2,977 with a spouse, $1,614 for a surviving spouse. Rules on service, daily help, income, net worth under $169,593, and transfers.',
'For a surviving spouse, the marriage usually has to have lasted at least a year or produced a child, and remarriage can end eligibility, with some exceptions based on age and date. A service officer can check the details.',
'If both spouses are veterans, or there are dependent children, the maximums are different. The VA pension rates page lists each one.')
c('debit-vs-credit-card-fraud','banking','''
💳 Someone copies your card number at a gas pump on Thursday. On Friday your rent is due. Which card you used on Thursday decides what kind of weekend you have.

With a debit card, the thief spends the money in your checking account. It is gone while the bank looks into it, and the rent payment can bounce.

With a credit card, nothing has left your account. You have a wrong charge on a bill you have not paid.

The law treats them differently too. If a credit card is lost or stolen, the most you can owe is $50. With a debit card it is $50 if you tell the bank within two business days of finding out, and up to $500 if you take longer. If only the number was copied and you still have the card, the 60-day deadline is the one that matters most. If a bad charge sits on your bank statement for more than 60 days and you say nothing, later losses may have no limit.

In practice, many banks and card networks are more generous than the law. That is a company policy, and it comes with exceptions. The law is your floor.

Debit still has its place. If a credit card means you carry a balance at 20% or more, the interest will cost you far more than fraud ever does. Use the card that keeps you out of debt.

If you use both, here is a split that works. Debit for cash at your own bank's ATM. Credit, paid in full every month, for gas, online orders, and restaurants.

Then turn on a text or app alert for every debit purchase. It takes about two minutes. That alert is how you find out on Thursday night instead of on the first of the month.

Which card is in your hand at the gas pump?
''','If you do see a charge you did not make, call first and then follow up in writing. The date you told the bank is what counts, so keep a record of it. Do you have purchase alerts turned on for your debit card?',
'Comparison of debit and credit card fraud: whose money is missing, the most you can owe, what happens if you miss it on a statement, and what happens while the bank investigates.',
'If the card itself was never lost and only the number was stolen, the debit rules are a bit better for you. What matters most then is reporting it within 60 days of the statement.',
'A second checking account with a small balance is another way to handle this. Use its debit card for daily spending, and keep the rent and bill money in an account with no card attached.')
c('when-americans-claim-social-security','socialsecurity','''
⏳ At almost any retirement party, somebody says the smart move is to wait until 70. Look at what people really do. In 2025, about 1 in 12 new retirement benefits went to someone 70 or older. More than 1 in 5 went to someone who had just reached 62.

Add it up and just over half of these benefits started before full retirement age.

That is not always a mistake. Some people claimed at 62 because they lost a job at 61. Others have a health problem, or a parent and grandparent who died young. A check at 62 can keep a family out of credit card debt, and no formula can tell them they were wrong.

Still, the gap is large. For anyone born in 1960 or later, a claim at 70 pays 77% more every month than a claim at 62. If the check is $1,400 at 62, waiting makes it about $2,480 in today's dollars, for life.

It helps most in two cases. One is living well past 80. The other is a married couple where one spouse earned much more. When the first of you dies, the survivor keeps the larger check, so the higher earner's decision can matter for 20 or 30 years after they are gone.

One bar on this chart is not a choice at all. About 12% moved over automatically from disability benefits.

Before you pick an age, sign in to your Social Security account and look at your own numbers for 62, 67, and 70. Then ask what you would live on while you wait. That second answer usually settles it.

When did you claim, or when are you planning to?
''','If you claimed and changed your mind, there is a do-over. Within 12 months of your approval you can withdraw the application once, but you have to repay what you and your family received. At what age did your parents start their checks?',
'Bar chart of ages when Social Security retirement benefits started in 2025: 22.1% at 62, 6.5% at 63, 6.8% at 64, 17% from 65 up to full retirement age, 12.9% at full retirement age, 11.7% from disability, 14.5% after, and 8.4% at 70 or later.',
'The 77% comes from two pieces. Claiming at 62 cuts the check 30% when your full retirement age is 67, and waiting to 70 raises it 24%. 1.24 divided by 0.70 is about 1.77.',
'For most people there is no reason to wait past 70. The delayed credits stop there.')
c('nursing-home-day-1-21-101','medicare','''
🏥 Your father breaks a hip, spends four nights in the hospital, and moves to a rehab center. For the first 20 days you pay nothing. On day 21, a bill for $222 a day begins.

Those are the 2027 numbers for Original Medicare. Use every one of the 80 days after that and the total is $17,760. Several Medigap plans cover that share, including Plan G, so look at his policy before you worry about it.

On day 101 Medicare stops. The national median for a private room was about $355 a day in 2025, and it is all his unless Medicaid or long-term care insurance steps in.

Two things catch families off guard before they ever reach day 100.

The first is the hospital stay. He needs three days in a row as an inpatient. Someone can spend three nights in a hospital bed under observation and not qualify. Ask every day which one it is.

The second is that 100 days is a maximum. Coverage ends when he no longer needs daily skilled care, and that can happen in week three. If you get a notice you disagree with, ask for a fast appeal by noon the day before the end date on it. He does not have to be improving to stay covered. Skilled care that keeps him from getting worse can count.

If he has a Medicare Advantage plan, the copays and approval rules are set by the plan. Call and ask for the skilled nursing facility benefit.

Long-term help with bathing, dressing, and meals is a different thing, and Medicare does not pay for it at all. That is the cost to plan for while the family is healthy.

Has your family talked about who would pay for it?
''','The 100 days can start over. It takes 60 days in a row with no inpatient hospital or skilled care, and then a new qualifying hospital stay. Has anyone in your family been told a stay was observation and not inpatient?',
'What Original Medicare patients pay in 2027 for skilled nursing care: $0 for days 1 to 20, $222 a day for days 21 to 100, and a national median of $355 a day from day 101. Notes on inpatient status and fast appeals.',
'Medigap Plan K covers half of the $222 and Plan L covers 75%. Plans A and B cover none of it. Plan N covers it in full.',
'A semi-private room costs less than the $355 shown here, and prices vary a lot by state. Ask the facility for its daily private-pay rate in writing, along with what is not included.')
c('5-things-will-not-protect','estate','''
📋 A father leaves his daughter $200,000 in his will. She puts it in a joint account with her husband. Three years later they divorce, and some of her father's savings is now part of the argument.

His will did its job. It said who gets the money. It had no say in what happened next.

That is the limit of a will, and it shows up in five places. It does not keep property out of probate. It does not shield an inheritance from a child's divorce, or from a lawsuit. It does nothing about nursing home costs, because it has no effect until you die. And a basic will hands everything over at once, ready or not.

Some of these have a simple fix. A beneficiary form on a retirement account or life insurance policy skips probate, and it costs nothing to fill out. Many states let you do the same with a bank account or a house.

Others take a trust. A trust can pay for college now and hand over the rest at 30. It can keep a child's inheritance separate. It has to be written well, and then you have to move the property into it. An empty trust protects nothing.

You still need the will. It is where you name a guardian for your kids and pick the person in charge, and it catches whatever you forgot.

If your situation is simple, a will plus up-to-date beneficiary forms may be all you need. If you have a child going through a divorce, an heir with special needs, or a second marriage, talk to an estate attorney.

Start with the forms. When did you last check who is named on yours?
''','A former spouse still listed on an old 401(k) or life insurance policy is one of the most common problems families find. In many cases the form wins, whatever the will says. How long has it been since you looked at yours?',
'Five things a will does not protect a family from: probate, a child\'s divorce, lawsuits and creditors, nursing home costs, and an heir who is not ready, with what can help in each case.',
'Probate is not always slow or costly. Many states have a short process for small estates, and some full probates are routine. It depends on the state and on what passes through it.',
'A living trust that you can change at any time helps with probate and with timing. It generally does not protect your money from your own creditors or from nursing home costs while you are alive.')
c('10000-ira-withdrawal-costs-2700','taxes','''
🧮 A retired couple takes an extra $10,000 from an IRA to help a grandchild with college. They are in the 12% bracket, so they set aside $1,200 for the tax. The real cost is $2,700.

Nothing went wrong on the return. Two things happened at the same time.

In 2027 a couple pays 0% on long-term gains as long as their taxable income stays at or below $102,100. This couple was right at that line, with $62,100 of ordinary income and $40,000 of stock gains on top.

Ordinary income always fills the bottom. Add $10,000 to it, and $10,000 of the gains gets pushed over the line. The withdrawal is taxed at 12%, and the gains it pushed up are taxed at 15%. Together that is 27 cents on each dollar, and their bracket never changed.

It can go higher. If the extra income also makes more of their Social Security taxable, the cost per dollar rises again.

You will not see this coming from a tax bracket chart. You will see it by running the return twice. Do it once as planned and once with the extra withdrawal. The difference is what it really costs.

If the answer is ugly, there are other ways to raise the same $10,000. Take part of it this year and part in January. Use cash or a Roth account. Sell something with very little gain in it.

This matters most in years when you sell stock or a rental, or do a Roth conversion. If you have no long-term gains or qualified dividends, it does not apply to you.

Do you know how close you are to the $102,100 line?
''','Qualified dividends count here too, not only stock you sold. A couple living on dividends can hit this without selling a share. Have you ever had a tax bill come in higher than your bracket said it should?',
'A 2027 example for a married couple. Adding a $10,000 IRA withdrawal costs $1,200 at 12% and pushes $10,000 of gains into the 15% rate for another $1,500, a total of $2,700.',
'For a single filer in 2027 the 0% line is $51,050 of taxable income. The same stacking happens, only sooner.',
'Taxable income is after deductions. For a couple who are both 65 or older, total income can be a good deal higher than $102,100 before this starts.')
c('mortgage-rate-year-you-bought','housing','''
🏠 Ask your parents what their first mortgage rate was. If they bought in 1981, the average was 16.64%. Forty years later, in 2021, it was 2.96%.

Every year since the survey began is on this card. Find the year you signed.

The same $300,000 loan costs very different amounts across it. At the 2021 average, principal and interest come to about $1,258 a month. At the 2026 average, about $1,918. At the 1981 average, about $4,189.

That does not mean 1981 buyers had it harder in every way. Homes cost far less compared with what people earned, and many of those buyers refinanced several times as rates fell through the 1980s and 1990s. Today's buyer has a lower rate on a much bigger loan.

If your rate starts with a 2 or a 3, it is a real asset. It is a reason to think twice before you sell, and a reason not to rush to pay the loan off early when a savings account pays more than your mortgage costs.

If you bought at a higher rate, watch for a drop you can use. A common test is how many months it takes for the lower payment to cover the closing costs. If refinancing costs $6,000 and saves $200 a month, that is 30 months. If you will still be in the house, it can make sense.

If you are waiting for 3% to come back before you buy, count the darkest blue boxes. Averages under 4% are rare.

What was your rate, and what year did you buy?
''','The lowest weekly average in this survey was 2.65%, in January 2021. The highest was 18.63%, in October 1981. What did your parents pay on their first house?',
'Table of average 30-year fixed mortgage rates for every year from 1971 to 2026. The highest was 16.64 in 1981 and the lowest was 2.96 in 2021. The 2026 average through December 17 is 6.61.',
'The 2026 figure is the average of the weekly surveys through December 17. The final number for the year may move by a hundredth or two.',
'These are averages for borrowers with good credit and a 20% down payment. Points, credit score, and loan type can move your own rate up or down.')
c('mortgage-when-homeowner-dies','estate','''
🏡 A mother dies with $142,000 left on her mortgage. Her son has been living in the house and caring for her for two years. The first letter from the bank is still addressed to her, and he has no idea whether he is allowed to stay.

In most cases he is. The loan stays with the house. He does not owe it personally because he inherited the place. And federal law generally stops the lender from demanding the whole balance when a home passes at death to a relative who will live there.

So if her rate is 3%, he may be able to keep that 3% loan and keep paying.

What he needs is standing with the company that collects the payments. The term to use is successor in interest. Once the servicer confirms him, it has to talk with him about the loan and consider him for help if he falls behind. He should tell them in writing about the death and ask which documents they need.

The payments do not pause in the meantime. Foreclosure usually cannot start until the loan is more than 120 days behind, but late fees and damage to the estate can start sooner. The homeowners insurance has to stay in place too.

If he does not want the house, he can sell it, pay off the loan, and keep what is left after costs. If it is worth less than the loan, the family can usually walk away without owing the difference.

Reverse mortgages follow different rules and shorter timelines, so call that servicer right away.

It helps to do one thing now. Write down who the mortgage company is and where the login is kept.

Would your family know?
''','Autopay from the parent\'s bank account may stop once the bank learns of the death. Check the first payment after that yourself. Has your family ever had to take over a loan like this?',
'Five facts about a mortgage after the homeowner dies: the debt stays with the house, the loan is usually not called due for a relative who will live there, the rate can stay, an heir can become the successor in interest, and payments must continue.',
'If several children inherit the house together, one of them can keep it and buy out the others. That often takes a refinance or cash, so agree on a value in writing first.',
'If you co-signed the loan, you owe it no matter who inherits the house. In some states a surviving spouse can also have obligations, so ask an attorney there.')
c('medicaid-long-term-care-plan-6','medicaid','''
📋 Three years ago a mother gave her son $40,000 toward a down payment. Now she needs a nursing home, and that gift can delay the help she is counting on.

Medicaid looks at the five years before you apply. That is why the best time to learn the rules is long before anyone needs care.

Most people do not have long-term care insurance, and Medicaid is the plan by default. It can pay for a nursing home, but it was built for people with little left. In most states a single person can keep about $2,000, plus a home, one car, and personal belongings in many cases.

A married couple is treated differently. In 2027 the spouse at home can keep between $33,744 and $168,720 of the couple's savings, depending on the state and what they have, along with some of the income.

The house is where families get surprised. It often does not count while someone is alive, and then the state can ask to be repaid from the estate. There are exceptions for a spouse, a disabled child, and in some cases a child who lived there and gave care for two years.

If a daughter is being paid to help, write up an agreement first. Include her duties, her hours, and a fair rate. A stack of checks with no agreement can look like gifts.

Trusts, gifts, and deeds can all backfire when they are done from a form off the internet. An elder law attorney in your state is worth the fee here.

Which of these six has your family already done?
''','If you are past the five-year point already, it is still worth a call. An attorney can often protect something for a spouse even after care has started. Who in your family would make that call?',
'Six steps if Medicaid is your long-term care plan: know the $2,000 asset limit, know what a spouse keeps, stop giving money away, decide about the house early, put family care in writing, and prepay the funeral.',
'The $2,000 figure is common but not universal. California, New York, and Illinois are among the states with much higher limits, so check your own state\'s Medicaid office.',
'The yearly gift tax exclusion and the Medicaid look-back are separate rules. A gift can be fine with the IRS and still delay Medicaid.')
exec(open('caps2.py').read())
exec(open('caps4.py').read())
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
if __name__=='__main__':
    import re
    for k,v in C.items():
        bad=re.findall(r'[—–]|quietly|crucial|dive|unlock|navigate|game-chang|nobody tells|\beveryone\b|free money|claim your|here is (?:the|what)|worth noting',v['text']+v['fc']+v['r1']+v['r2']+v['alt'],re.I)
        print(len(v['text']),len(v['igtext']),k,bad)
