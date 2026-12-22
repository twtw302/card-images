import json
C=json.load(open('caps.json'))
PS="P.S. When you join my Friday email on the Ways to Wealth home page, I'll send you my book, 50 Lessons Every Adult Should Know About Money, as a PDF."
D="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def c(k,body,fc,alt,r1=None,r2=None,tag=None):
    v=C[k]; v.update(body=body.strip(),fc=fc,alt=alt); 
    if r1: v['r1']=r1
    if r2: v['r2']=r2
    if tag: v['tag']=tag
    v['text']=v['body']+'\n\n'+v['tag']+'\n\n'+PS+'\n\nR.J. Weiss, CFP®\n\n'+D
    v['igtext']=v['body']+'\n\n'+v['tag']+'\n\nR.J. Weiss, CFP®\n\n'+D
c('twtw-rer-senior-discounts-by-age','''
💰 At 55, you can save 10% at Ross on Tuesdays. At 60, you can save 15% on eligible purchases at Kohl's on Wednesdays. One more discount is worth asking about before your next property tax bill.

Many places give older homeowners a property tax break, and you usually have to ask. Call your local assessor. Find out what age, income, and residency rules apply, when to file, and whether you can claim a missed year.

For the stores, the day matters as much as the age. Michaels is every day. Walgreens is usually the first Tuesday of the month.

At 62, you can start with the $20 annual national parks pass and apply it toward a lifetime pass later. It is for U.S. citizens and residents, and the fees it covers vary by site.

At 65, Amtrak takes 10% off most fares on most trains. Choose the senior traveler type when you book.

AARP is separate from all of this. Anyone 18 or older can join.

Bring your ID and ask before you pay. If you are helping a parent, make the assessor call together.
''','Property tax breaks go by different names, such as homestead exemption, senior freeze, or circuit breaker. Ask about each one when you call, because the age and income rules differ. Which discount did you find out about later than you should have?',
'Senior discounts by starting age. 55: Ross, Michaels, Walgreens, Denny\'s and many IHOPs, Savers. 60: Kohl\'s and Sam\'s Club. 62: national parks pass. 65: Amtrak and PetSmart. Plus AARP offers and a property tax tip.',
r2="Sam's Club offers for new members change. Ask what is available for ages 60 and up, and read how the savings are paid, because some come as Sam's Cash after you join.")
c('twtw-rer-10-best-worst-majors-midcareer','''
🎓 Two students can borrow the same $40,000 and have very different budgets when repayment starts. Before comparing colleges, look at what each student might earn in the first few years.

This table covers 73 majors. It shows the 10 highest-paid and 10 lowest-paid at ages 35 to 45, next to what recent graduates in the same field earn.

For the 10 highest-paid majors, the older group's median was $33,000 to $50,000 higher than the younger group's. Both groups were measured in the same year, so this is a snapshot and not a forecast for your student.

We need teachers and social workers. A lower number is a reason to borrow differently, not to skip the work.

A future teacher starting at $45,000 has a rough ceiling of $45,000 in total loans. That is a limit, not a target. A smaller loan can still strain a budget.

Compare each school's net price, then the estimated monthly loan payment, then starting pay where your student plans to live.

If you are helping a child or grandchild choose, do that math together before the deposit is due.
''','The table counts only people who stopped at a bachelor\'s degree. That matters for majors such as biology and psychology, where many go on for more school. What was your major, and are you still working in that field?',
'Table of the 10 highest- and 10 lowest-paid college majors at midcareer, with median pay at ages 22 to 27 and 35 to 45, from chemical engineering at $135,000 to early childhood education at $52,000.')
c('twtw-rer-needed-to-retire-every-decade','''
📊 One average retired-worker benefit would cover about 10% of this budget using the 1940 check, and 37% using the November 2026 check. Both checks are in today's dollars.

The budget is $67,267 a year. It is based on what households 65 and older spent in 2025, moved to November 2026 prices. Some of those households are still working, so treat it as an illustration.

The share rose in every snapshot on the chart. It passed 20% by 1980 and 30% by 2010.

That still leaves $42,150 a year at today's check. Savings can fill it. So can a pension, a second benefit, or part-time work.

At a 4% first-year withdrawal, the gap works out to about $1,054,000. That guideline is usually modeled over 30 years with raises for inflation. It is a planning tool, not a promise that the money will last.

This does not tell you what people needed to retire in 1940. Budgets, pensions, and families were different then.

To try it on your own life, take your yearly spending with taxes included. Subtract Social Security and any other dependable income. What remains is the number to plan around.
''','If you are married, a second benefit reduces the gap by whatever that check actually pays, so run it with both of your numbers. What share of your spending does Social Security cover, or will it?',
'Two large figures and a bar chart: one average Social Security retirement check would cover 10% of a $67,267 budget using the December 1940 check and 37% using the November 2026 check, in 2026 dollars.',
r2='The checks are Social Security\'s average for retired workers each December, and November for 2026, adjusted by the Consumer Price Index. They are snapshots, not the total anyone received in a calendar year.')
c('twtw-rer-employer-owes-leave-job','''
💼 Before your work login stops working, save copies of your pay stubs, benefits information, and retirement statements. Then check how much of your 401(k) match you'd keep if you left today.

What you put in is always yours. The match belongs to you on the plan's schedule, so a last day a few weeks later can be worth asking about.

Final pay depends on where you live. Federal law generally points to the regular payday. Some states move faster, and California generally requires a fired worker to be paid right away, earned vacation included.

Leaving in or after the year you turn 55? Look at that employer's plan before you roll the money out. Qualifying withdrawals from it can avoid the 10% additional tax. Once the money is in an IRA, that exception is gone. Regular income tax can still apply.

COBRA gives you at least 60 days to decide, starting from the later of the notice or the day coverage ends. Price a Marketplace plan during that window.

And file for unemployment if you think you might qualify. The state decides, not your boss.
''','Losing job coverage generally opens a 60-day window to enroll in a Marketplace plan. Miss it and you may wait for the next open enrollment. Did your last employer pay out your unused vacation?',
'Checklist of 7 things to check before your last day at work: final paycheck, unused vacation, 401(k) match, moving the 401(k), pension, health plan, and unemployment.')
c('rj-rer-100-groceries-every-state-2026','''
🛒 Price the survey's average grocery basket at $100, and 46 states fall between $93 and $107.

The estimates range from $93.80 in Arkansas to $134.30 in Hawaii. That is a $40.50 spread for the same basket.

Only four states sit outside the pack. Maryland and California run a little higher, and Alaska and Hawaii are in a group of their own.

Find your state, then look at the ones around it. If two are a dollar or two apart, call it a tie. The survey itself warns against reading much into small gaps.

These are estimates from the urban areas that took part in the third quarter of 2026. A rural town, or your own receipt, can look different.

If you are comparing places to move, this is one line of the budget. Look up housing, property tax, and insurance for the same places before you decide anything.
''','Missouri and Texas landed on the same number, $95.70. What is your state\'s figure, and does it match how your checkout total feels?',
'Alphabetical table of estimated grocery prices in all 50 states with the average set at $100, from $93.80 in Arkansas to $134.30 in Hawaii, third quarter 2026.',
r1='The survey prices the same list of items in each participating area. It shows price levels, not how fast prices rose this year.',
r2='Cities in one state can differ a lot. Your state\'s figure is an average of the urban areas that reported, so treat it as a middle point.')
c('rj-rer-7-things-ask-company-chatbot','''
🛍️ Before you return something you bought for Christmas because the price dropped, check whether the retailer will simply refund you the difference.

Some will. Sometimes all you have to do is ask.

Best Buy says it matches its own lower price during your return period, on request. Target takes requests within 14 days of purchase. Both have exclusions, so have your receipt and the current price in front of you.

The other six lines work the same way. They are short, polite, and specific, which helps the person on the other end say yes.

Here's where I'd be careful. If you are asking about a lower rate on a monthly bill, say up front that you are not ready to cancel. Otherwise you may end up canceled.

An automated chat may not be able to change a price. If you get nowhere, ask for a representative, who may have more room.

Save a copy of whatever they offer before you close the window.
''','If the renewal charge is only a day or two old and you have not used the service, say both of those things in your first message. What is the best thing a company has ever said yes to when you asked?',
'List of 7 exact lines to use with customer service, including asking for a refund when a price drops, free shipping, a price match, a retention offer, and a reversed renewal charge.',
r1='Store policies differ on this one. Look up the words "price adjustment" on the retailer\'s site first, then quote the policy when you ask.')
c('twtw-rer-house-bill-physical-jobs-60','''
🔨 A roofer and an accountant born in the same year have the same full retirement age under Social Security.

But after 40 years on the job, their physical ability to keep working may be very different.

A bill introduced in September would allow certain workers in physically demanding occupations to collect their full Social Security retirement benefit as early as age 60. It is a proposal. Nothing about anyone's benefit has changed.

Later years would count for more. A qualifying year at 55 or older earns 2 points, and a year before 35 earns half a point. You would need 15 points or 20 counted years.

That is why ten years of nursing from 45 to 54 would get there and fifteen years of roofing in your twenties and early thirties would not. Both examples assume the job makes the list, and no list exists yet.

The bill has been in committee since September 24, and this Congress ends January 3. If it has not passed by then, it has to start over in the next one.

So plan on the rules we have today.

Should someone who spent 40 years doing physically demanding work have an earlier full retirement age? And if so, where would you draw the line?
''','Your age on December 31 sets the points for that year, and a year counts only with eight or more months in a listed job. Seasonal work could fall short. How many years of physical work do you have, and at what ages?',
'Explainer on H.R. 10608, proposed legislation that is not law, which would let qualifying workers in physically demanding jobs collect full Social Security at 60, with a points table and four example careers.')
c('rj-rer-kirkland-10-name-brands','''
🛒 You've probably seen dozens of lists claiming to know who makes Costco's Kirkland products.

Some are easy to verify. Others are rumors that have been repeated online for years.

I wanted to see which ones actually have evidence behind them.

Six are simple. The brand is on the package or in Costco's own listing, like Reynolds on the foil and Ocean Spray on the cranberry juice.

Four come from older records. A former Costco CEO named Duracell in 2016. Recall notices tied the tuna to Bumble Bee and the dog food to Diamond. Green Mountain announced the K-Cup deal in 2012.

Here's where I'd be careful with those four. A record from 2012 shows who made it then. It does not prove who makes it this week.

And the same manufacturer does not guarantee the same product. Compare the ingredients, the package size, and the price per unit before you decide which one is the better deal.
''','Costco does not publish a list of its Kirkland suppliers. When a list names 30 or 40 of them without saying how it knows, I would treat it as a guess. Which Kirkland product replaced a name brand at your house?',
'Table of 10 name brands behind Costco Kirkland products with the evidence for each. Six are on products or listings, including Reynolds and Ocean Spray. Four are from older records, including Duracell and Bumble Bee.',
r1='The four older ones are the batteries, the tuna, the dog food, and the coffee pods. The year is on the card so you can decide how much weight to give each.')
c('rj-rer-10-subscriptions-what-replaces','''
💻 A $10 monthly subscription costs $120 a year.

Five of them cost $600.

Ten cost $1,200.

Before you start cutting things you actually enjoy, I'd look for the subscriptions you're paying for that have perfectly good free alternatives.

The first thing I'd check is your library card. Libby has audiobooks and ebooks at no charge if your library takes part, though popular titles can have a wait.

Two swaps need a little care. A credit freeze helps block new accounts in your name, but it will not send you alerts the way paid monitoring does. And an external drive is only safe for old files if you keep a second copy somewhere else.

If you do your own taxes, wait for January. IRS Free File lists an income limit of $95,000 for its guided software, and it is closed until then. Start from the IRS site so you land in the right place.

Then ask one question about everything left. If it expired today, would you sign up again at its current price?
''','If you cancel HP Instant Ink, buy regular cartridges first. The plan\'s own cartridges are meant to work only through your final billing cycle. Which subscription did you drop and never miss?',
'Table of 10 subscriptions and free or one-time replacements, with cost: LibreOffice, Libby, Microsoft Defender, Bitwarden, credit freezes, a TV antenna, IRS Free File, an external drive, Affinity, and standard ink.',
r2='The $95,000 limit is adjusted gross income, and it covers the guided software. Each company in the program sets its own rules inside that, so use the tool on the IRS site to see which ones fit.')
c('rj-rer-richest-person-every-state-2026','''
🗺️ The richest person in Louisiana built a $20 billion fortune selling chicken fingers.

In Kentucky, the largest fortune came from self-storage.

In Wisconsin, roofing supplies.

And in Alabama, lumber.

What I found most interesting about the latest Forbes state rankings was how many enormous fortunes came from fairly ordinary industries.

Not every name on the list started the business. Several inherited it, including the Walmart heirs who lead Arkansas and Illinois and the Mars heirs who lead Virginia and Wyoming.

Every figure is an estimate from October 9, 2026, so the whole table uses one date. That matters most at the top, where a fortune tied to one stock can move by billions in a week.

Warren Buffett led Nebraska on that date. He died on December 1.

Find your state, then your neighbors'. Which business on this list surprised you the most?
''','People are listed by the state where they live, which is not always where the money was made. Did you know the name in your state before you looked?',
'Table of the richest person in each state and the source of their money, by Forbes as of October 9, 2026, highlighting chicken fingers in Louisiana, roofing supply in Wisconsin, self-storage in Kentucky, and lumber in Alabama.',
r2='Alaska and Mississippi each list two people. The figure is what each one is worth, not the pair together.')
json.dump(C,open('caps.json','w'),ensure_ascii=False,indent=1)
import re
for k in C:
    if 'join my Friday email' in C[k]['text']:
        for x in('body','fc','r1','r2','alt'):
            m=re.search(r"[\u2013\u2014]|\b(quietly|crucial|unlock|navigate|everyone|free money|claim your)\b",C[k][x],re.I)
            if m: print(k,x,m[0])
        print(k,len(C[k]['text']),len(C[k]['igtext']),len(C[k]['alt']), C[k]['r1'][:60],'||',C[k]['r2'][:60])
