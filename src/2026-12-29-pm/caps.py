import json,re,hashlib
from cards import H
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
END="R.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
S={'TW-20261228-RER-03':('01-03 21:47','','Which Spouse Should Delay Social Security to 70, and Which Can Claim Early','socialsecurity'),
'RJ-20261228-RER-02':('01-04 08:58','01-04 10:00','The 10 Least-Visited U.S. National Parks in 2025','savings'),
'TW-20261228-RER-08':('01-04 15:36','01-04 16:30','7 Tax Cliffs and Slopes in 2027, and What $1 Over Each One Costs You','taxes'),
'RJ-20261228-RER-04':('01-05 13:23','01-05 13:53','Why Airlines Push Credit Cards So Hard on Every Flight','savings'),
'TW-20261228-RER-09':('01-05 17:22','','8 Things to Know Before Applying for Social Security in 2027','socialsecurity'),
'TW-20261229-RER-01':('01-07 05:00','','POD vs. TOD, and Which Accounts Each One Covers','estate'),
'TW-20261229-RER-02':('01-11 15:36','01-11 16:06',"5 Things Your Executor Actually Needs, and 4 They Don't",'estate'),
'TW-20261228-RER-04':('01-11 20:01','01-11 20:31','How Marginal Tax Rates Actually Work in 2027','taxes'),
'TW-20261228-RER-05':('01-18 05:53','01-18 06:23','7 Tax Deductions That Changed for Your 2026 Return','taxes'),
'RJ-20261228-RER-03':('01-21 12:30','01-21 13:00','Debt Collectors Cannot Do These 12 Things','savings')}
C,G,FC,RP={},{},{},{}
C['TW-20261228-RER-03']="""👫 Wait until 70 is common Social Security advice, and couples often apply it to both checks. The survivor rule says that only one of the two delays is likely to pay off.

When one spouse dies, the survivor keeps the larger of the two checks and the smaller one stops. So the larger check is the one that can be paid for two lifetimes.

Take Linda and Mark, both 62. At 67, Linda's benefit is $2,600 a month and Mark's is $1,800.

If both wait until 70, Linda gets $3,224 and Mark gets $2,232, because each year past 67 adds 8 percent. But whichever of them dies first, the survivor ends up with Linda's $3,224. Mark's eight years of waiting only matter while both are alive.

If Linda waits and Mark claims at 62, Mark collects $1,260 a month for eight extra years. The survivor still gets $3,224, because Social Security pays a widow or widower the delayed amount the spouse earned.

The odds explain why this works. In Social Security's own life table, about 3 in 4 couples who are both 62 today will have at least one spouse reach 85. Only about 1 in 4 will have both reach 85.

Mark's own break-even for waiting is about 80, and his bigger check only counts while Linda is still alive. That is a bet on two lives, not one.

Two limits. If your benefits are close, the survivor rule matters less, and health, cash needs, and taxes decide more. And Mark only gets the full $3,224 as a widower if he switches at his own survivor full retirement age, so he should check that date before he files for anything."""
FC['TW-20261228-RER-03']="The part people miss: a widow or widower can switch from their own check to the survivor check later. So the lower earner claiming early does not lock in the lower amount for life, as long as the higher earner waited. In your marriage, how far apart are your two checks at full retirement age?"
RP['TW-20261228-RER-03']=["""(To "what if we're about the same?") When the two checks are within a few hundred dollars, the survivor rule barely changes anything, because the survivor keeps about the same amount either way. Then it comes down to health, whether you need the cash, and how claiming fits your tax bracket.""","""(To "what if the higher earner already claimed early?") Then the survivor check starts from that reduced amount, so the delay credits that make this strategy work are gone. Your my Social Security account, or a call to Social Security, can give you the exact survivor figure for your record."""]
C['TW-20261228-RER-04']="""📈 The IRS has set the 2027 tax brackets, and every line moved up about 3 percent. The way they work did not change: a higher bracket only taxes the dollars above its line.

That is the whole idea behind a marginal tax system. Your income is taxed in layers, and each layer keeps its own rate no matter how much you earn above it.

Take a single filer with $120,000 of taxable income in 2027. The first $12,800 is taxed at 10 percent, the next $39,225 at 12 percent, the next $57,100 at 22 percent, and only the last $10,875 at 24 percent. The total is $21,159.

So this person is in the 24 percent bracket, but the tax on all $120,000 works out to 17.6 percent.

That is why a raise can never shrink your federal take-home pay on its own. A $1,000 raise taxed at 24 percent still leaves $760.

The top rate is the number that matters for decisions at the edge. A dollar into a pre-tax 401(k) comes off the top layer, so at this income it saves 24 cents now. A Roth conversion adds dollars to the top layer, so it costs at your top rate too.

Two limits on the card. These are federal income tax brackets only, so state tax and payroll tax come on top. And some benefits shrink as income rises, which can make the real cost of the next dollar higher than the bracket alone."""
G['TW-20261228-RER-04']="""📈 The 2027 tax brackets are set, and every line moved up about 3 percent. A higher bracket still taxes only the dollars above its line.

A single filer with $120,000 of taxable income in 2027 pays 10 percent on the first $12,800, 12 percent on the next $39,225, 22 percent on the next $57,100, and 24 percent on only the last $10,875. Total: $21,159.

That's a 24 percent top rate but 17.6 percent on all $120,000.

A raise can't shrink your federal take-home pay on its own: $1,000 more at 24 percent still leaves $760. And a pre-tax 401(k) dollar comes off the top layer, so at this income it saves 24 cents now.

Federal income tax only; state and payroll tax come on top.

Which layer does your last dollar of 2027 income land in?"""
FC['TW-20261228-RER-04']="Married filing jointly, every 2027 line is about double the single line: 10 percent up to $25,600, 12 percent to $104,050, 22 percent to $218,250, and 24 percent to $416,650. Which layer does your last dollar of 2027 income land in?"
RP['TW-20261228-RER-04']=["""(To "is the $120,000 my salary?") No, it's taxable income, after the standard deduction or itemized deductions. A single filer earning about $136,600 in wages with only the 2027 standard deduction of $16,600 would land at $120,000 of taxable income.""","""(To "so why does my paycheck feel like it drops more?") Payroll tax takes 7.65 percent of wages on top of income tax, and some credits and benefits phase out as income rises. Those can raise what the next dollar costs above the bracket rate, but the bracket itself never taxes the dollars below its line."""]
C['TW-20261228-RER-05']="""🧾 The tax return most people file this spring, for 2026, is the first one with a deduction for cash gifts to charity when you don't itemize. It joins four other new deductions that also work without itemizing.

These are the seven, with the most each can be worth.

The senior deduction is $6,000 per person 65 or older, $12,000 for a couple who both qualify. It sits on top of the extra standard deduction people 65 and older already get. It starts to shrink above $75,000 of modified AGI for a single filer and $150,000 for a couple.

Qualified tips can be deducted up to $25,000 if you work in a job on the IRS tipped list. Qualified overtime, only the extra half of time-and-a-half, can be deducted up to $12,500, or $25,000 on a joint return. Both start to shrink above $150,000, or $300,000 joint.

Interest on a car loan can be deducted up to $10,000 a year if the car was bought new, had its final assembly in the U.S., and the loan started after 2024. It shrinks above $100,000, or $200,000 joint.

Cash gifts to a qualifying charity can be deducted up to $1,000, or $2,000 joint, without itemizing. Gifts to a donor-advised fund generally don't count.

For itemizers, the cap on state and local taxes is $40,400 for 2026, and it starts to shrink above $505,000 of modified AGI. And the standard deduction rose to $16,100 single, $32,200 joint, and $24,150 for a head of household.

Two catches. The senior, tips, and overtime deductions need a Social Security number on the return, and married couples have to file jointly. And the senior, tips, overtime, and car loan deductions are temporary, for 2025 through 2028."""
G['TW-20261228-RER-05']="""🧾 Your 2026 tax return, filed this spring, has 7 deductions that changed, and 5 of them work without itemizing.

Senior deduction: $6,000 per person 65+, $12,000 for a couple. Shrinks above $75,000 modified AGI, $150,000 joint.
Qualified tips: up to $25,000. Shrinks above $150,000, $300,000 joint.
Qualified overtime, the extra half only: up to $12,500, $25,000 joint. Same income lines.
Car loan interest: up to $10,000 on a new car assembled in the U.S., loan after 2024. Shrinks above $100,000, $200,000 joint.
Cash to charity without itemizing: up to $1,000, $2,000 joint. New for 2026.
State and local taxes, itemizers only: cap of $40,400, shrinking above $505,000.
Standard deduction: $16,100 single, $32,200 joint, $24,150 head of household.

The senior, tips, overtime, and car loan deductions run 2025 through 2028 only, and the first three need an SSN and a joint return if married.

Which row applies to you?"""
FC['TW-20261228-RER-05']="For couples where both spouses are 65 or older, the stack adds up fast: the $32,200 joint standard deduction, two extra amounts for age 65, and up to $12,000 from the senior deduction. Which of the seven rows applies to your 2026 return?"
RP['TW-20261228-RER-05']=["""(To "do I need to itemize for the senior deduction?") No. It is taken on top of the standard deduction, so you get it whether you itemize or not, as long as your modified AGI is under the line where it starts to shrink.""","""(To "does a used car count for the car loan interest?") No. The car has to be bought new, for personal use, with final assembly in the U.S., and the loan has to start after December 31, 2024. Lease payments don't count either."""]
C['TW-20261228-RER-08']="""📊 Every line on this card is set for 2027 now, and only three of them are true cliffs. The other four are slopes: nothing disappears, but each extra dollar costs more than your bracket says.

A tax bracket only taxes the dollars above its line. A cliff is different. Go $1 over and a whole benefit is gone.

The biggest cliff for anyone buying their own health insurance is the premium tax credit. For 2027 coverage it ends at 400 percent of the poverty guideline: $63,840 for one person and $86,560 for a couple in the 48 states and D.C. One dollar over and there is no credit at all, and any advance credit paid during the year is paid back when you file.

Medicare's income surcharge works the same way, tier by tier. A single filer with 2025 income of $112,000 pays the standard $209.40 a month for Part B in 2027. At $112,001 it is $293.10, or $1,004 more for the year, and each spouse on Medicare pays it.

The earned income credit has a cliff most people never hear about. If 2027 investment income tops $12,600, the whole credit is lost.

The slopes are quieter. Above $25,000 of provisional income for a single filer ($32,000 joint), each extra dollar can make 50 cents of Social Security taxable, and 85 cents above $34,000 ($44,000 joint). Those lines were set in law decades ago and are not indexed for inflation.

The $6,000 senior deduction shrinks by $6 for every $100 of income over $75,000 ($150,000 joint). Gains stop being taxed at 0 percent above $51,050 of taxable income ($102,100 joint).

The reason this matters is that the lines stack. A single IRA withdrawal or Roth conversion raises the income that six of these seven lines read, and the income you report for 2027 sets your Medicare premium for 2029."""
G['TW-20261228-RER-08']="""📊 Every line on this card is set for 2027 now, and only three of them are true cliffs. The other four are slopes: nothing disappears, but each extra dollar costs more than your bracket says.

A bracket only taxes the dollars above its line. A cliff takes a whole benefit at $1 over.

The premium tax credit for 2027 coverage ends at $63,840 for one person and $86,560 for a couple. One dollar over and there is no credit at all.

Medicare's Part B premium jumps from $209.40 to $293.10 a month for a single filer whose 2025 income was over $112,000. That is $1,004 more for the year, per person.

The earned income credit is lost entirely if 2027 investment income tops $12,600.

The slopes: Social Security starts becoming taxable above $25,000 ($32,000 joint), the $6,000 senior deduction shrinks above $75,000 ($150,000 joint), and gains leave the 0 percent rate above $51,050 of taxable income ($102,100 joint).

The lines stack. One IRA withdrawal or Roth conversion raises the income that six of these seven lines read. Which line is closest to your 2027 income?"""
FC['TW-20261228-RER-08']="The Medicare line is the one with the longest delay. Your 2025 return sets your 2027 premium, so a Roth conversion or home sale this coming year shows up on your Medicare bill in 2029, and each tier above the first ($141,000, $177,000, $212,000, and $500,000 for a single filer in 2027) is its own cliff. Which of these seven lines is closest to the income you expect to report for 2027?"
RP['TW-20261228-RER-08']=["""(To "what counts as provisional income?") It's your adjusted gross income plus tax-exempt interest plus half of your Social Security benefits. That total is what gets compared with the $25,000 and $32,000 lines, which have never been adjusted for inflation.""","""(To "does the ACA cliff apply if I'm on Medicare?") No. The premium tax credit is for coverage bought through the Marketplace, so it matters most for people who retire before 65. Once you're on Medicare, the income line that matters is the IRMAA tier."""]
C['TW-20261228-RER-09']="""🗓️ Social Security's 2027 numbers are out, and the earnings limit for people still working before full retirement age is now $25,560. This checklist also grew from five items to eight, because three of the most common surprises happen after you click apply.

Filing takes minutes. The choices you make when you file can follow you for decades.

Start with your claiming age. With a full retirement age of 67, which applies to anyone born in 1960 or later, a check started at 62 is 70 percent of your full amount for life. Wait until 70 and it is 124 percent.

If you're still working before 67, Social Security holds back $1 for every $2 you earn over $25,560 in 2027. In the year you turn 67, the line rises to $67,920 and only $1 of every $3 over it is held back. Those months are credited back to you when you reach full retirement age.

Look at every benefit you might qualify for, not only your own. A spouse can receive up to 50 percent of your full benefit, an ex-spouse can qualify after a marriage that lasted 10 years, and survivor benefits follow their own rules.

Medicare does not wait for Social Security. If you aren't collecting yet, Social Security says to contact it about three months before your 65th birthday to sign up.

Check your earnings record before you file. Your benefit is figured from your highest 35 years of earnings, and if you have fewer than 35 years on record, each missing year counts as a zero.

You can apply up to four months before you want checks to start. And if you change your mind, you can withdraw your application within 12 months of approval, only once, by repaying everything you and your family received, including Medicare premiums and taxes that were withheld.

Last, no federal tax comes out of your check unless you ask. Up to 85 percent of benefits can be taxable, and Form W-4V lets you have 7, 10, 12, or 22 percent withheld."""
FC['TW-20261228-RER-09']="The earnings test only counts wages and net self-employment income. A pension, IRA withdrawals, interest, and investment income don't count toward the $25,560 or $67,920 limits, and once you reach full retirement age the test stops entirely. Which of these eight would you check first before you file?"
RP['TW-20261228-RER-09']=["""(To "what if my full retirement age isn't 67?") If you were born before 1960, your full retirement age is under 67, so the reduction at 62 is a little smaller than 30 percent. Delayed credits are still 8 percent a year from your full retirement age to 70.""","""(To "can I withdraw after more than a year?") No. Social Security's rule is up to 12 months after your benefit approval, and only once. You can apply again later, but every dollar paid on the first application has to be repaid first."""]
C['TW-20261229-RER-01']="""🏦 Savings bonds can carry a payable-on-death beneficiary too, which is why this version adds them to the POD side. It also adds the three things neither form does, because those are where families get surprised.

POD, payable on death, is the bank version: checking, savings, CDs, money market accounts, and U.S. savings bonds. You add the beneficiary at the bank or in TreasuryDirect, and at your death that person collects with a death certificate.

TOD, transfer on death, is the investment version: brokerage accounts, individual stocks, and bonds. The beneficiary takes ownership of the securities themselves. Many states also allow a TOD deed for a house.

While you are alive, both work the same way. The account is still yours, you can spend it, and you can change the beneficiary at any time without asking anyone.

Both also outrank your will. If your will splits everything three ways but the CD names one child, that child gets the CD.

There are three things neither one does. The money passes outright, with no say over how a 20-year-old spends it. In many states, if the rest of the estate cannot cover the final bills, creditors can reach these accounts. And if every beneficiary dies before you, the account usually falls back into your estate.

That last one has the easiest fix: a backup name on every account."""
FC['TW-20261229-RER-01']="The backup name is called a contingent beneficiary, and many bank and brokerage forms have a line for it that is easy to leave blank. Savings bonds are the exception: a bond carries one owner and one beneficiary, so a backup there means updating the bond after a death. How many of your accounts have a second name on them?"
RP['TW-20261229-RER-01']=["If you want a young heir's money held back for a few years, a POD or TOD can't do that. That is the job of a trust, or in many states a custodial account under the transfers-to-minors law, named as the beneficiary.","Joint ownership is a different tool. A joint owner can use the account while you are alive, and depending on state law, that person's creditors may be able to reach it. A POD or TOD beneficiary has no access until you die."]
C['TW-20261229-RER-02']="""🗺️ Every request an executor sends to an online provider under the uniform digital assets law has to include a certified copy of the death certificate, so that now sits on the card as item 4. The title now counts the list, so it works as a checklist.

A reader asked whether their executor will need all of their online passwords, and the short answer is usually no.

What an executor needs is legal authority to act, plus a clear map of what you own and where it lives.

That map can include account names, institutions, where your estate documents are kept, beneficiary form locations, and any legacy contacts you set up.

Raw passwords go stale the moment you change them, and a login list in a drawer can become a security risk while you are still alive.

Under the Revised Uniform Fiduciary Access to Digital Assets Act, a direction you give in a provider's own online tool overrides a different direction in your will. If you never used a tool, your will, trust, or power of attorney can allow or limit access. If you said nothing, the provider's terms of service decide.

Even with court authority, an executor usually gets a list of your messages, who and when, but not what they say, unless you consented to sharing the content.

The goal is for the right person to find your accounts and use the proper process, not to log in as you."""
G['TW-20261229-RER-02']=C['TW-20261229-RER-02']
FC['TW-20261229-RER-02']="Order more certified death certificates than you think you need. Banks, brokerages, insurers, the DMV, and online providers can each ask for one. If you were the executor for a parent, how many copies did you end up using?"
RP['TW-20261229-RER-02']=["A legacy contact is set up in the account itself, for example in your phone's or email provider's settings. It names who may get access after you die, and under the uniform law it outranks a different instruction in your will.","If you want family to be able to read your email or messages after you die, say so in writing: in the provider's legacy tool, or in your will or trust. Without that consent, the law's default is a list of messages, not their content."]
CH="There's a 64th national park now. Chiricahua in Arizona got the title on October 20, 2026. It had about 70,400 visits in 2025, when it was still a national monument, so it isn't on this list."
C['RJ-20261228-RER-02']="""🗺️ Kobuk Valley in Alaska had 7,786 recreation visits in all of 2025, the fewest of any national park. Great Smoky Mountains had 11,527,939, about 21 times all 10 of these parks combined.

The National Park Service's 2025 Statistical Abstract counts every park. Here are the 10 at the bottom, with how you actually reach each one.

Five of the 10 are in Alaska, and most of those have no road in. Kobuk Valley and Gates of the Arctic are reached by air taxi, and Gates of the Arctic has no trails either.

Kobuk Valley's count fell 54.8 percent from 2024, but part of that is method. The park service changed how it estimates visits there in 2025, so the drop is not all real.

Isle Royale in Lake Superior is reached by ferry or seaplane from Houghton or Copper Harbor in Michigan, or Grand Portage in Minnesota. The park closes to visitors every year from November 1 to April 15.

Three on the list can be reached by car. North Cascades sits along State Route 20 in Washington. Wrangell-St. Elias has two dirt roads in, the McCarthy Road and the Nabesna Road. Great Basin is five miles west of Baker, Nevada.

Dry Tortugas is about 70 miles west of Key West with no road at all, only ferry, seaplane, or boat.

The whole National Park System, all 406 units that reported, had 323 million recreation visits in 2025, 2.7 percent fewer than the record in 2024. The 63 that were national parks then drew 93.9 million of them.

"""+CH
G['RJ-20261228-RER-02']="""🗺️ Kobuk Valley in Alaska had 7,786 recreation visits in all of 2025, the fewest of any national park. Great Smoky Mountains had 11,527,939, about 21 times all 10 of these parks combined.

The list comes from the National Park Service's 2025 Statistical Abstract, with how you reach each park from its own park service page.

Five of the 10 are in Alaska, and most have no road in. Isle Royale is a ferry or seaplane ride across Lake Superior and closes from November 1 to April 15. Dry Tortugas is about 70 miles west of Key West, by boat or seaplane only.

Three can be reached by car: North Cascades on State Route 20, Wrangell-St. Elias on one of two dirt roads, and Great Basin, five miles west of Baker, Nevada.

"""+CH+"""

Which of these 10 is closest to where you live?"""
FC['RJ-20261228-RER-02']="The next ones up the list are close together: Voyageurs in Minnesota had 206,326 visits in 2025, Guadalupe Mountains in Texas 206,423, and Channel Islands in California 227,186. Which of these 10 is closest to where you live?"
RP['RJ-20261228-RER-02']=["""(To "why isn't Denali or Glacier Bay on here?") They draw far more people. This list is only the 10 parks with the fewest recreation visits in the park service's 2025 count, and the next park up, Voyageurs, had 206,326.""","""(To "is Isle Royale open in winter?") No. The park service closes Isle Royale to all visitors from November 1 until April 15, and the ferries and seaplane run from about mid-May into September."""]
C['RJ-20261228-RER-03']="""🔒 This card now lists 12 things a debt collector cannot do, up from 8, and one number on the old version was wrong. The $1,000 a court can add is a cap per lawsuit, not per violation.

The Fair Debt Collection Practices Act covers collection agencies and anyone who regularly collects debts owed to someone else. It does not cover the original lender collecting its own debt in its own name.

Calls are limited to between 8 a.m. and 9 p.m. your local time unless you agree otherwise. Under the CFPB's Regulation F, more than 7 calls in 7 days about one debt is presumed to be harassment.

A collector can contact other people only to find where you live or work. Telling your family, neighbors, or boss that you owe money is off limits.

If you dispute the debt in writing within 30 days of the collector's notice, collection has to stop until they mail you verification.

A written request to stop contact works too. After it, they can only confirm they are stopping or tell you about a specific step, such as a lawsuit.

They cannot threaten arrest, pose as a lawyer or a government agency, add a fee your contract or the law doesn't allow, or message you on social media where the public or your contacts can see it.

Every debt has a time limit to sue that is set by state law. Once it has passed, Regulation F bars a collector from suing or threatening to sue.

If a collector breaks these rules, you have 1 year to sue for your actual losses, up to $1,000 more, and attorney's fees. You can also file a complaint with the CFPB or your state attorney general."""
G['RJ-20261228-RER-03']="""🔒 This card now lists 12 things a debt collector cannot do, up from 8, and one number on the old version was wrong. The $1,000 a court can add is a cap per lawsuit, not per violation.

The Fair Debt Collection Practices Act covers collection agencies and anyone who regularly collects debts owed to someone else, not the original lender collecting in its own name.

Calls are limited to 8 a.m. to 9 p.m. your local time, and more than 7 calls in 7 days about one debt is presumed harassment. They can contact others only to find where you live or work.

Dispute the debt in writing within 30 days of their notice and collection stops until they mail you proof. A written stop request ends contact except to confirm or name a specific step, such as a lawsuit.

No threats of arrest, no posing as a lawyer or the government, no fees your contract doesn't allow, no public social media posts, and no suing on a debt past your state's time limit.

If a collector called you this year, did they send the written notice that starts your 30 days?"""
FC['RJ-20261228-RER-03']="One exception people miss: the two strongest protections only work in writing. A dispute made only on the phone doesn't trigger the rule that collection must stop until they mail proof, and a request to stop contact has to be written too. If a collector called you this year, did they send the written notice that starts your 30 days?"
RP['RJ-20261228-RER-03']=["""(To "does this apply to my credit card company?") Usually not, if the bank is collecting its own debt under its own name. The law covers collection agencies and others collecting a debt owed to someone else. A creditor that uses a different name to make it look like a third party is collecting is covered.""","""(To "if I send a stop letter, does the debt go away?") No. You still owe a valid debt, and the collector can still tell you it plans to sue. The letter stops the calls and messages, not the debt."""]
C['RJ-20261228-RER-04']="""✈️ Delta's own year-end report says American Express paid it $8.2 billion in 2025, up 11 percent. Delta's operating income for the whole airline that year was $5.8 billion.

American Airlines' 2025 annual report shows the same pattern. It took in $6.2 billion in cash from its co-branded card and other partners, against $1.5 billion of operating income.

That is 1.4 times operating income at Delta and 4.2 times at American.

The money moves like this. You put groceries, gas, and bills on the airline's card. The bank behind the card buys miles from the airline to reward that spending, and pays the airline cash for them.

American's 10-K says those partners typically pay within 30 days after the month the miles are sold. The flights those miles pay for come later, whenever you book them.

The airline also decides what the miles are worth later. American's filing says it can change program rules and the mileage needed for awards at any time and without notice.

Not all of that card money is profit, because the airline still owes the seats the miles are used for. But it explains the pitch you hear on nearly every flight.

None of this makes an airline card a bad deal. It means the value is in using miles for trips you were going to take, not in holding a large balance and hoping the price stays the same."""
G['RJ-20261228-RER-04']="""✈️ Delta's own year-end report says American Express paid it $8.2 billion in 2025. Delta's operating income for the whole airline that year was $5.8 billion.

American Airlines took in $6.2 billion in cash from its co-branded card and other partners in 2025, against $1.5 billion of operating income. That is 1.4 times at Delta and 4.2 times at American.

You put everyday spending on the airline's card. The bank buys miles from the airline to reward you, and pays the airline cash for them before you ever use them.

The airline also sets what those miles are worth. American's filing says it can change program rules and award mileage levels at any time and without notice.

The value of an airline card is in using miles for trips you were going to take, not in holding a large balance.

If you have an airline card, do you know how many miles are sitting in your account right now?"""
FC['RJ-20261228-RER-04']="Delta also says it added more than 1 million new co-brand cards in 2025, the fourth straight year over a million. If you have an airline card, do you know how many miles are sitting in your account right now?"
RP['RJ-20261228-RER-04']=["""(To "so are airlines losing money on flying?") The filings don't split it that way. Operating income already includes the card money, so the comparison shows how large the card deals are next to the whole airline's profit, not that flights lose money.""","""(To "why doesn't the American number say Citi?") American's 10-K reports $6.2 billion of cash from its co-branded credit card and other partners as one figure, so the card is not shown alone. Citi became the only U.S. issuer of the AAdvantage card starting in 2026."""]
A=json.load(open('alt.json'));P={}
import os,secrets
old=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
for i,(t,ig,head,tag) in S.items():
    tg='#thewaystowealth'+tag
    c='\n\n'.join([C[i],tg,PS,END]); g='\n\n'.join([G[i],tg,END]) if ig else ''
    open(f't/{i}.txt','w').write(c); 
    if g: open(f't/{i}.ig.txt','w').write(g); assert len(g)<=2200,(i,len(g))
    P[i]=dict(t=t,ig=ig,head=head,cap=c,igcap=g,fc=FC[i],rep=RP[i],alt=A[i],sha=hashlib.sha256(c.encode()).hexdigest(),igsha=hashlib.sha256(g.encode()).hexdigest(),hex=old.get(i,{}).get('hex') or secrets.token_hex(8),fbid=old.get(i,{}).get('fbid',''),igid=old.get(i,{}).get('igid',''))
    al='\n'.join([c,g,FC[i],*RP[i],A[i],H[i]])
    print(i,len(c),len(g),len(A[i]),P[i]['hex'],re.findall(r'[—–]|free money|claim your|you\'re owed|apply now|act now|limited time|\.gov|www|\d{3}-\d{4}|here is what|quietly|crucial|navigate|unlock',al,re.I),[x for x in re.findall(r'\w+\.com',c+g)])
json.dump(P,open('plan.json','w'),indent=1,ensure_ascii=False)
