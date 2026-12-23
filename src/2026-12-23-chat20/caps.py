import json,re
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
DC="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
O=json.load(open('out.json')); C={}
def add(k,tag,b,fc,r1,r2,alt,ig=0):
    pg,f,t=O[k]; e=lambda p:b.strip()+f'\n\n#thewaystowealth{tag}'+(f'\n\n{PS}' if p else '')+f'\n\nR.J. Weiss, CFP®\n\n{DC}'
    C[k]=dict(page=pg,file=f,head=t,cap=e(1),ig=e(0) if ig else '',fc=fc,rep=f'1. {r1}\n2. {r2}',alt=alt)
add('TW-20261223-CHT-HEALTHAGES','insurance',"""🎂 Your health insurance changes on five birthdays, and two of them come with a deadline: 26 and 65.

At 21, a Marketplace plan starts charging the adult rate. In most states, every older age is priced as a multiple of that number.

At 26, coverage on a parent's plan usually ends, though some states and plans allow longer. Some plans stop at the end of the birthday month, and a Marketplace plan runs through December 31, so ask for the exact date. You can pick a new Marketplace plan from 60 days before the coverage ends until 60 days after.

At 55, an HSA opens up an extra $1,000 a year. With self-only coverage, that makes the 2027 limit $5,500. If you and your spouse are both 55 or older, each of you needs your own HSA to use the extra $1,000.

At 64, Marketplace prices reach the top of the scale. Federal law lets an insurer charge you up to three times what a 21-year-old pays for the same plan.

At 65, Medicare takes over. Your sign-up window runs seven months: the three before your birthday month, that month, and the three after.

If you or your spouse still works and has you covered through an employer with 20 or more employees, you can usually wait. At a smaller employer, Medicare usually pays first, so sign up on time. Without coverage from a current job, every full year you go without Part B generally adds 10% to that premium for as long as you have it.

HSA deposits stop when Medicare starts. If you sign up after 65, Part A can reach back up to six months, so stop the deposits six months before you apply for Medicare or Social Security.""",
"One date people mix up: your 26th birthday and your last day of coverage usually aren't the same day. A job-based plan often runs to the end of the month, while a Marketplace plan runs to December 31. Which of these five birthdays is next in your family?",
'(To "I\'m 65 and still working. Do I have to sign up?") If your coverage comes from your own or your spouse\'s current job and the employer has 20 or more employees, you can generally wait on Part B without a penalty. Under 20 employees, Medicare usually pays first, so sign up on time.',
'(To "Can I use my HSA after I start Medicare?") Yes. The deposits stop, but the money you already have can still pay medical bills tax-free, including Medicare premiums other than Medigap.',
"5 birthdays that change your health insurance. 21: adult Marketplace pricing starts. 26: you age off a parent's plan, with 60 days before and after to choose. 55: $1,000 HSA catch-up. 64: Marketplace prices peak at up to 3 times a 21-year-old's rate. 65: Medicare starts and HSA deposits stop.")
add('TW-20261223-CHT-UTMAAGE','family',"""👶 If you put money in a custodial account for a grandchild, a birthday decides when it's theirs to spend. In most states that's 21. In eight states and D.C., it's 18.

A custodial account, often called a UTMA, is the simple way to give money or stocks to a child. You or another adult manages it until the child reaches the age your state sets.

The gift is final the day you make it. You can't take it back, and you can't add rules later about college or a first home.

On that birthday, your grandchild controls all of it. A $30,000 account can pay for school, or it can buy a truck.

Some states let you choose a later age when you open the account. Florida, Ohio, Virginia, and several others go to 25, and Wyoming goes to 30. The later age has to be written in at the start, and in some of those states the child can still ask for the money at 21.

Louisiana moved its age from 18 to 22 in 2023, and the change also reaches older accounts that hadn't been handed over yet.

The state named in the account's paperwork is what counts, which may not be the state where the child lives now.

If you want more say over when the money is used, a 529 plan keeps you in charge as the owner, and a trust lets you set your own ages and terms.

Before the next birthday, look at the title on the statement. It names the state law that applies and any later age you chose.""",
"The card covers gifts made while you're alive. Money that reaches a custodial account through a will, a trust, or a court settlement can follow a different age in the same state. If you've opened one of these, what age does it hand over in your state?",
'(To "Can I move it into a 529 to keep control?") You can sell what\'s in the account and put the cash in a custodial 529, but the child still owns that money, so it stays theirs. Selling can also create a taxable gain for them.',
'(To "Does this count for financial aid?") Yes. A custodial account is the student\'s asset, and the federal aid formula counts a student\'s assets more heavily than a parent\'s.',
"Table of the age a custodial account passes to the child in all 50 states and D.C. Most states 21. Kentucky and South Dakota 18. California, D.C., Maine, Michigan, Nevada, and Oklahoma 18, up to 21. Virginia 18, up to 25. Louisiana 22. Several states 21, up to 25, including Florida and Ohio. Wyoming up to 30.")
add('TW-20261223-CHT-MEDCOUPLE','medicare',"""🧾 A couple turning 65 in 2027 can plan on about $11,300 a year for Medicare before they fill a single prescription. I used Tom and Linda, who picked Original Medicare, a drug plan, and Medigap Plan G.

Part B is the biggest piece. At $209.40 a month each, the two of them pay $5,026 a year, taken from their Social Security checks if they've claimed, or billed by Medicare if they haven't.

Medigap is next. The middle price for a 65-year-old man's Plan G in Iowa's official rate guide is $2,417 a year. I used it for both of them, $4,834, though Linda's rate would likely be lower.

Stand-alone drug plans average $36 a month in 2027, or $864 for two.

That leaves the Part B deductible, $292 each. With Plan G, it's the one gap in Original Medicare's covered costs they'd still pay themselves.

Their prescriptions are the open question. The most either of them can pay for covered Part D drugs in 2027 is $2,400, so $4,800 is the ceiling for both.

There are ways to spend less. Plan G in Iowa runs from $1,853 to $3,767 a year for identical benefits, so comparing quotes for the same letter can save more than $1,900 per person.

Medicare Advantage plans often have low or $0 premiums. You'd still pay Part B, plus copays as you use care, up to the plan's yearly limit.

Higher earners pay more. If their joint income in 2025 was over $224,000, Part B and Part D both come with a surcharge.

And this budget leaves out dental, vision, hearing, and long-term care, which Original Medicare mostly doesn't cover.""",
"The Medigap line will move the most from this example to your own bill, because rates depend on your state, age, sex, tobacco use, and company. Your state's insurance department or SHIP office can show you local prices. If you've already been through this, what do the two of you pay in a year?",
'(To "Our income dropped when we retired. Do we still pay the surcharge?") You may not have to. Retiring counts as a life-changing event, and you can ask Social Security to use your newer, lower income with Form SSA-44.',
'(To "Why not just take the $0 Advantage plan?") Plenty of people do. The trade is a lower monthly bill for networks, prior approvals, and copays when you get sick. Look at the plan\'s yearly out-of-pocket limit before you choose, since that\'s the number for a bad year.',
"What Medicare costs a couple turning 65 in 2027, a year for both: Part B premiums $5,026, Medigap Plan G $4,834, Part D plans $864, Part B deductibles $584, total $11,308 before prescriptions, plus up to $4,800 of covered drug costs. Plan G in Iowa runs from $1,853 to $3,767 a year.")
add('TW-20261223-CHT-CARTAX','taxes',"""🚗 The same $30,000 car costs about $1,191 a year in tax in Virginia and nothing in Texas. Twenty-six states charge a yearly tax based on what your car is worth.

You may not see it as a tax. In Virginia, Connecticut, and Missouri, a local bill shows up. In California, Colorado, and Iowa, it's folded into your registration renewal.

After Virginia come Mississippi at about $1,026 and Missouri at about $765. Louisiana is the lowest of the 26, at about $30.

These are statewide averages. Counties and cities set their own rates in many of these states, so two neighbors on either side of a county line can pay different amounts. Virginia's figure may not reflect the state's car tax relief, which can lower the bill on a personal car.

The tax usually shrinks as the car gets older, because it follows the value. A car that costs you $700 in its first year won't cost $700 in its eighth.

Three things worth doing:

Check the value your county used. If it looks high for your mileage or the car's condition, ask how to appeal before the bill is due.

Look for a break. Some states give relief to disabled veterans, older owners, or certain vehicles, and you usually have to apply.

If you itemize, the part of the bill based on the car's value can count toward your state and local tax deduction. The flat fees don't.

And if you're buying soon, add this to the yearly cost along with insurance and gas. In a high-tax state, it can run $60 to $100 a month in the first year.""",
"A detail for anyone moving: a new state can start taxing your car once you register it there, and some localities prorate the bill for the part of the year you lived there. What did your state charge you for your car this year?",
'(To "My county charges more than this.") It could. The card uses statewide averages, and local rates vary a lot inside states like Virginia, Missouri, and South Carolina. Your county\'s rate and assessed value are what set your bill.',
'(To "Texas charges me every year too.") Texas charges registration and local fees, but they\'re flat amounts. This list only counts a yearly tax tied to what the car is worth.',
"Yearly tax on a $30,000 car in the 26 states that tax a car's value, from Virginia $1,191, Mississippi $1,026, Missouri $765, Maine $720, and South Carolina $699 down to California $195, Michigan $183, and Louisiana $30. It is $0 a year in 24 states and D.C.",1)
add('TW-20261223-CHT-LTCYEARS','longtermcare',"""🏠 About half of men and just over a third of women who reach 65 are projected never to need long-term care. For the rest, how long it lasts makes the difference, and it isn't the same for men and women.

The numbers come from a federal projection of people turning 65 between 2021 and 2025. Care here means help with at least two basic activities, such as bathing and dressing, or supervision for serious memory loss.

About 26% of women are expected to need it for more than five years, compared with about 18% of men. Women live longer on average, and they're more likely to spend those later years without a spouse at home.

Among people who need any care, the average is a little over five years.

Now for the part that makes it less frightening. Most of that help never shows up as a bill. Only about 3% of men and 6% of women are projected to use paid care for more than five years.

The rest comes largely from spouses, daughters, and sons. That help costs them time, and sometimes a job.

So the plan is a family conversation first. Who would help you, and could they do it for years? Would you want to stay in your home, and could the house handle it? If you needed to hire someone, which account would pay?

Then put the answers with your powers of attorney, so the person you'd count on knows it.

These are averages for a whole generation. Your health and your family's history can move your own odds a long way.""",
"The projection counts needing help, whether or not anyone is paid for it, which is why it looks higher than the numbers for nursing home stays. Medicare generally doesn't pay for this kind of ongoing daily help. Has your family talked about who would step in first?",
'(To "Does Medicare cover any of it?") Medicare can pay for a limited stretch of skilled care after a hospital stay, and for some skilled home health care. It doesn\'t cover ongoing help with bathing, dressing, or meals when that\'s all you need.',
'(To "Is long-term care insurance worth it?") It depends on your savings, health, and family. It fits best when you have assets to protect, can afford the premiums even if they rise, and would qualify medically. Get quotes before you need it.',
"Bar chart of how long men and women turning 65 are projected to need care. None: men 51%, women 36%. Under 1 year: 11% and 12%. 1 to 2 years: 7% and 9%. 2 to 5 years: 13% and 16%. More than 5 years: 18% and 26%. Only about 3% of men and 6% of women use paid care more than 5 years.")
add('TW-20261223-CHT-DOCQ4','medicare',"""🩺 Before you book with a new doctor, ask the front desk four questions. The second one can decide whether Medicare pays its share or pays nothing.

First, are you taking new Medicare patients? A practice can accept Medicare and still have no room for anyone new.

Second, do you accept assignment? That's Medicare's phrase for taking its approved price as full payment. When a doctor does, you usually pay 20% after the yearly deductible, which is $292 in 2027.

A doctor who doesn't accept assignment can charge up to 15% above Medicare's approved amount for most services.

A small number have opted out of Medicare. They'll ask you to sign a private contract, and you pay the full bill. Medicare won't reimburse you, and a Medigap plan won't either.

Third, if you have Medicare Advantage, ask whether they're in your plan's 2027 network. Give the exact plan name on your card, because one insurer can run several networks in the same town. Then confirm it with the plan.

Fourth, ask how the visit will be billed. The yearly wellness visit costs you nothing with a doctor who accepts assignment. If you bring up a new problem or get extra tests, that part can be billed separately.

It helps to write down the name of the person you spoke with and the date.

Medicare's Care Compare tool on Medicare.gov also shows doctors near you and whether they charge the Medicare-approved amount.""",
"If you have Medigap, some plans cover the extra 15%. Plan G does and Plan N doesn't, so question 2 matters more with Plan N. A few states also limit or ban that extra charge. How hard has it been to find a doctor taking new Medicare patients where you live?",
'(To "My doctor opted out. Can I still see them?") Yes, but you\'d sign a private contract and pay the whole bill. Medicare still covers you for care from other doctors who haven\'t opted out, and for emergencies.',
'(To "I was billed for my wellness visit.") Ask the office which codes they used. If they treated a problem or ran tests during the visit, that part can carry the deductible and 20%. If nothing extra was done, ask them to review the claim.',
"4 questions to ask a new doctor on Medicare. Are you taking new Medicare patients? Do you accept assignment: yes means you usually pay 20% after a $292 deductible, no means up to 15% more, opted out means Medicare pays nothing. Are you in my plan's 2027 network? How will you bill this first visit?")
add('TW-20261223-CHT-TRUMPDIV','family',"""👨‍👩‍👧 When parents live in two homes, a Trump Account still comes one to a child. Here's how the federal rules handle that, and where they leave it to you.

Only one account can hold money for your child at a time. Shared custody doesn't create a second one.

The account may already exist. Under temporary rules published September 30, 2026, the Treasury began opening accounts around October 1 for eligible children who didn't have one.

If a parent already opened one with Form 4547, that parent is in charge of it. If the Treasury opened it, somebody still has to claim it. The rules give that to a guardian or legal custodian, meaning a person with legal authority over the child's money. If two people claim it, the first one to activate the account becomes the one in charge.

That parent chooses among the allowed investments and can name who takes over. The money itself belongs to your child.

The $1,000 federal deposit has a separate test. The child has to be a U.S. citizen born from 2025 through 2028, and the person asking for it has to expect to claim the child as a qualifying child that year. For divorced parents, that's usually the parent the child spends more nights with.

Both homes share one limit. Everything you, your ex, the grandparents, and an employer put in adds up toward $5,000 a year in 2026 and 2027. The $1,000 deposit doesn't count toward it.

The rules don't spell out what happens with joint custody. So decide it together and write it down: who claims the account, who contributes, and who gets copies of the statements. If your divorce agreement covers the child's accounts, start there, and ask your attorney whether it should be updated.""",
"If you alternate years claiming your child on your taxes, talk before anyone requests the $1,000. The IRS uses the qualifying child test for the year the request is made, and Form 8332, which lets the other parent claim the child tax credit, isn't addressed in the form's instructions. For those of you co-parenting, who handles your child's accounts today?",
'(To "Can my ex take the money out?") Not for their own use. The account belongs to the child, and until the year the child turns 18, money generally can\'t come out except for a few cases, such as moving it to another provider.',
'(To "My ex already claimed it. Can I still add money?") Yes. Contributions can come from either parent, relatives, or friends. They all share the same $5,000 yearly limit, so let each other know what you\'re adding.',
"Trump Accounts for divorced parents, 7 things to know: one account per child, the Treasury may have opened it already, a guardian or legal custodian claims it, the first to activate runs it, the $1,000 deposit has its own test, both households share one $5,000 yearly limit, and the money belongs to the child.")
add('TW-20261223-RER-JOINT','estate',"""🏦 Look for a few letters after the names on your joint account. JTWROS and TEN COM can send the same money to two different people. Since this post last ran, I added what to do when there are no letters at all.

Take Robert and Linda. Their account says JTWROS, which stands for joint tenants with right of survivorship. If Robert dies, Linda owns all of it. There's no probate, and nothing in his will changes that.

Now change the letters to TEN COM, tenants in common. Each of them owns a share. If Robert dies, his share goes to his estate and passes under his will.

If Robert's will leaves everything to his children from a first marriage, those children own part of the account with Linda.

TEN ENT, tenants by the entirety, is a survivorship form for married couples. Only some states allow it, and fewer allow it for bank and brokerage accounts.

Plenty of statements show no letters. Many bank accounts default to survivorship under state law or the account agreement, but you shouldn't guess.

Brokerage accounts deserve the closest look, since the application asks you to choose and most people don't remember what they checked.

Ask each bank and brokerage which ownership type is on file, and get the answer in writing. Then hold it up against your will and make sure the two agree.""",
"A power of attorney or a convenience signer isn't an owner. If you added a child only to help pay bills, a joint account may give that child the whole balance at your death. What letters are on your joint account?",
'(To "Can we change it?") Usually, yes. Both owners typically sign a new account form with the bank or brokerage. Ask first whether it means a new account number, so your deposits and automatic payments don\'t miss.',
'(To "Does JTWROS avoid taxes?") No. It decides who gets the account. Taxes on gains and estate tax follow their own rules, and the cost basis of the inherited share can change at death.',
"Two sample statements for Robert and Linda Hale. JTWROS: Linda owns it all if Robert dies. TEN COM: his share goes to his estate. A key shows JTWROS and JT TEN go to the other owner, TEN COM to the owner's estate, TEN ENT to the spouse, and with no letters, ask the bank.")
add('TW-20261223-RER-MEDIGAP','medicare',"""🩺 Every number on this card is now a 2027 number. Original Medicare can leave you with a $1,776 hospital deductible, $292 for Part B, and usually 20% of your doctor bills, with no yearly limit.

Medigap exists to help with those bills. It's insurance you buy from a private company, and it pays after Medicare does.

You need both Part A and Part B to buy it, and each policy covers one person. A married couple buys two.

It isn't the same as Medicare Advantage. Advantage replaces the way you get your Part A and Part B benefits. Medigap sits next to Original Medicare. You can't use both at once.

The plans go by letters. In most states, a Plan G from one company covers the same things as a Plan G from any other. That makes price the thing to compare. In Iowa's official guide, a 65-year-old man can pay $1,853 or $3,767 a year for it.

Medigap doesn't cover prescriptions, so most people add a Part D plan. It generally leaves out dental, vision, hearing aids, and long-term care too.

The date to protect is your Medigap open enrollment. It lasts six months and starts the first month you're 65 or older and enrolled in Part B.

During those six months, a company can't turn you down or charge you more because of your health. Afterward, in most states, it can.

It's a separate window from the one every fall, and it doesn't come around again.""",
"Some events open a second chance without health questions, such as your Medicare Advantage plan leaving your area or an employer plan ending. A few states, including New York and Connecticut, let you buy year-round. If you have Medigap, which letter did you pick?",
'(To "G or N?") Plan N usually costs less each month. In return you may pay up to $20 for some office visits and up to $50 for some ER visits, and it doesn\'t cover the extra charge from doctors who don\'t accept assignment. If you see doctors often, G can come out ahead.',
'(To "I\'m on Advantage. Can I switch to Medigap?") You can go back to Original Medicare during certain periods, but in most states a Medigap company can ask about your health first. Get approved for the policy before you drop your plan.',
"What Is Medigap? 10 things to know before 65, with 2027 numbers: Original Medicare leaves a $1,776 hospital deductible, $292 for Part B, then usually 20%. Medigap is private insurance that pays after Medicare. Plan G in Iowa runs from $1,853 to $3,767 a year. The one-time window lasts 6 months.")
add('TW-20261223-RER-WILLTRUST','estate',"""⚖️ Start with what your family needs, and the choice between a will and a trust gets easier. This version adds two situations the first one left out: losing the ability to manage money, and having most of your savings in retirement accounts.

If you have young children, you need a will. It's where you name the guardian you want to raise them, and a court usually follows it. A trust can hold their money and hand it over at the ages you choose.

If you own a home in a second state, a will can mean a second court process there. A trust that holds the title can avoid it.

If you want privacy, a will becomes a public record once it goes through probate. A trust usually doesn't.

If you're worried about dementia or a stroke, a will can't help, because it only works after you die. With a trust, your backup trustee can step in while you're living.

If most of what you own is an IRA, a 401(k), and life insurance, neither document controls it. The beneficiary form does. Check that before you pay for anything.

Many families end up with both. The trust holds the house and larger accounts, and a pour-over will catches whatever was left out.

A trust takes upkeep. Each asset has to be moved into its name, and one that was signed and never funded won't keep anything out of probate.

A revocable trust by itself also won't cut your income or estate taxes. It's for control, privacy, and avoiding probate.""",
"Two documents belong with either choice: a durable power of attorney for money and a health care proxy. They cover the years when you're alive and can't speak for yourself. Which row on the card sounds most like your family?",
'(To "What does each one cost?") It varies a lot by state and by how complicated things are. Ask for a flat fee up front, and for a trust, ask whether moving your house and accounts into it is included.',
'(To "I have a small estate. Do I need a trust?") Maybe not. Many states have a shorter process for small estates, and beneficiary forms can pass most accounts directly. A will plus current forms is enough for plenty of families.',
"Do you need a trust, a will, or both? A table by situation. Young children: the will names a guardian. Home in another state: a trust skips a second probate. Privacy: a trust. Losing the ability to manage money: the backup trustee steps in. Simple route: a will. IRAs, 401(k)s, life insurance: the form decides.")
add('TW-20261223-RER-STAYHOME','family',"""👪 The rule that could pay a parent to stay home with the kids is now a formal proposal. HHS published it on December 22, 2026, and you can comment on it until February 22, 2027.

When I first posted this in October, it was only a draft in the news. Nothing has changed for families yet, and there's still nothing to apply for.

Here's who it would cover. The parents would have to be married and living with the child. One of them would work at least 35 hours a week, and the other would be paid as the child's caregiver.

The family would also have to meet the income rules of the Child Care and Development Fund, the federal program behind this. Federal law tops out at 85% of a state's median income, and many states set the line lower. The child has to be under 13.

Then comes the last test. HHS has to finish the rule, and your state has to choose to offer the option. States wouldn't be required to.

The proposal would tighten other parts of the program too, including paperwork and citizenship rules, so families already getting help should watch it.

One thing you can use now: the same program can already pay a grandparent, aunt, or uncle who's at least 18 to care for the child while the parents work or go to school. States set the requirements, and many have waiting lists.

If a website asks for a fee or your Social Security number to sign you up for stay-home pay, close it. That program doesn't exist yet.""",
"To read the proposal or send a comment, search for docket ACF-2026-0695 on Regulations.gov. Comments from people on either side go into the record. If your state offered this, would it change what your family does about child care?",
'(To "What about single parents?") The new option as proposed is only for married, two-parent homes. Single parents can still qualify for the program\'s regular child care help if they meet the income and work rules in their state.',
'(To "How much would it pay?") The proposal doesn\'t promise a set amount. Payment would follow what each state pays child care providers. The $9,000 per child in the headlines is a press estimate. HHS puts the average subsidy today at $690 a month, about $8,280 a year, and no family is guaranteed that amount.',
"A proposed rule, not law. 4 tests to be paid to stay home with your kids: married and living with your child, a spouse who works 35 or more hours a week, income under your state's limit, and a final rule your state adopts. Proposed December 22, 2026. Comments are due February 22, 2027.")
add('RJ-20261223-CHT-JEWELRY','savings',"""💍 If you got a ring, a watch, or a necklace this week, your home insurance may cover only the first $1,500 if it's stolen. That's a common limit for jewelry theft, and it can apply to all your pieces together.

So a $6,000 ring could leave you $4,500 short, and the deductible may come off the rest.

You can fix it this week in four steps.

Find your limit. Open your homeowners or renters policy and look for a section called special limits of liability. Jewelry usually has its own line.

Get proof. Keep the receipt, take clear photos, and store them somewhere other than the jewelry box. For an expensive piece, get an appraisal. Nebraska's insurance department suggests an independent appraiser, since a jeweler's own number can run high.

Ask your agent to schedule the piece. That means listing it on your policy for its own amount. You can also buy a separate jewelry policy, so get a price for each.

Then ask what's covered. Many basic policies pay for theft but not for a stone that falls out or a ring you lose at the beach. Ask about the deductible, about travel, and whether they pay to replace the piece or only its current value.

Not everything needs this. If you could replace a $300 bracelet out of savings, skip it.

If the piece is worth more than you'd want to lose, make the call before you wear it out of the house.""",
"If you rent, the same steps work, because a renters policy usually has a jewelry limit too. And if your appraisal is more than a few years old, update it, since gold and diamond prices move. Have you ever checked the jewelry limit on your own policy?",
'(To "Will a claim raise my home insurance?") It can. Ask your agent before you decide between adding it to your home policy and buying a separate one. A stand-alone policy may keep a jewelry claim off your home insurance.',
'(To "It was a gift and I don\'t want to ask what it cost.") Skip the question and get an appraisal. That gives you a written value and description, which is what the insurer needs anyway.',
"4 steps to insure jewelry you got for Christmas. Example: a $6,000 stolen ring, a common $1,500 theft limit, $4,500 out of pocket. Find your theft limit, get proof of value, ask to list the piece on your policy or buy a separate one, and ask about loss, deductible, and travel.",1)
add('RJ-20261223-CHT-PAYAPPS','savings',"""📱 Two of these four apps can refund you when something you bought never shows up, but only if you pay the right way. On Venmo and PayPal, one tap decides it.

PayPal's Purchase Protection covers eligible purchases when you choose goods and services. If you choose friends and family, it doesn't. And if you pick the item up in person, a claim that it never arrived usually isn't covered.

Venmo works the same way. Pay a business profile, or tag the payment as a purchase, and an eligible order can be covered. Send it like you're splitting pizza, and it isn't.

Zelle says plainly that it doesn't offer purchase protection. The money lands in the other person's bank account within minutes, and once they're enrolled, you can't cancel it.

Cash App tells users to send money only to people they trust. Payments are instant and usually can't be canceled.

Sending money to the wrong person is a problem on all four. Check the name and the last four digits of the phone number before you hit send, and try $1 first if it's someone new.

A stolen account is different. If somebody gets in and sends money without your permission, report it right away. Federal law limits what you can lose when you report it quickly.

For a purchase from a stranger, a credit card is still the stronger choice, because you can dispute the charge with your card company.

And if a seller asks you to use friends and family to save on fees, that's your cue to walk away. The fee they want to skip is what pays for your protection.""",
"Cashing out fast costs money on three of these. Venmo and PayPal charge 1.75%, so moving $500 right away costs $8.75, while the standard transfer is free and takes one to three business days. Which one do you use most, and have you ever sent money to the wrong person?",
'(To "My bank refunded a Zelle scam.") That can happen. Zelle says certain imposter scams qualify, such as someone pretending to be your bank. Report it to your bank as soon as you can. A purchase that never arrived usually doesn\'t qualify.',
'(To "Does tagging a Venmo payment as a purchase cost me?") No. The seller pays a fee of 2.99% on a personal profile. Some sellers will ask you not to tag it, and that removes your protection.',
"Zelle, Venmo, PayPal, and Cash App compared. If a purchase never comes: Zelle no cover, Venmo and PayPal covered for eligible purchases, Cash App no refund promise. Friends and family payments aren't covered. Wrong person: usually can't be undone. Instant cash-out fees: Venmo and PayPal 1.75%, Cash App 0.5% to 2.5%.",1)
add('RJ-20261223-RER-WEDDING','savings',"""💍 With proposal season here, this one is worth another look: in a study of 3,151 Americans who had married, once income, age, and other differences were accounted for, the smallest wedding budgets went with the lowest divorce risk. I've put the guest numbers next to the dollars this time, because they point the other way.

Two Emory University economists compared what couples spent with whether the marriage lasted.

Weddings that cost under about $1,400 in today's dollars were linked to a 36% lower risk of divorce than weddings of about $7,100 to $14,200. At about $28,400 or more, the risk was 32% higher, though that result was weaker and showed up mainly among women.

Guests told a different story. Compared with couples who married alone, those with 101 to 200 guests had a 58% lower risk.

Taking a honeymoon was linked to a lower risk too, and how much it cost made no difference.

Be careful with this. A survey can show that two things travel together. It can't show that a cheap wedding saves a marriage. Couples who keep it small may agree about money in other ways.

What you can take from it is permission. If you want 150 people at a backyard barbecue, the data has nothing against it. If someone tells you a serious couple spends $30,000, the data doesn't back that up.

And if the plan needs a loan, shrink the plan. Starting out with payments on one afternoon is a hard way to begin.""",
"The researchers also looked at rings. Among men, spending about $2,800 to $5,700 in today's dollars was linked to a higher divorce risk than spending about $700 to $2,800. For those of you who've been married a while, what did your wedding cost?",
'(To "We spent a fortune and we\'re still married.") That\'s true for lots of couples. The study shows an average difference in risk. It can\'t tell you how any one marriage turns out.',
'(To "Isn\'t this just about income?") They adjusted for income, along with age, education, religion, and children. There can still be things a survey doesn\'t capture, which is why it\'s a link and not proof.',
"Divorce risk by wedding cost in 2026 dollars, compared with $7,100 to $14,200: under $1,400 is 36% lower, $28,400 or more is 32% higher. By guests, compared with just the couple: 11 to 50 is 35% lower, 51 to 100 is 48% lower, 101 to 200 is 58% lower, over 200 is 52% lower. A link, not proof.")
add('RJ-20261223-CHT-SPOUSECREDIT','savings',"""💳 Marrying someone with bad credit doesn't touch your score. You each keep your own credit report, and there's no such thing as a joint score for a couple.

Their credit usually reaches you through accounts you share.

A joint card or loan appears on both reports. If a payment is late, it can hurt both of you, no matter whose turn it was to pay.

Being an authorized user can put a card's history on your report. That helps when the card is paid on time and has a low balance. When it isn't, you can ask the card company to take you off.

Co-signing makes you responsible for the debt. If your spouse stops paying, the lender can come to you.

The place couples feel it most is a mortgage. Apply together, and the lender looks at both of you. One weak score can raise the rate or sink the application.

If one income is enough to qualify, get a quote with only the stronger score on the loan, then compare it with the joint quote. Who's on the loan and who's on the deed are separate questions, so ask the lender and the title company about both. In a community property state, some loans, such as FHA, count your spouse's debts even if only you apply.

It works the other way too. Adding your spouse as an authorized user on a card you've paid on time for years can help them build history. You'd still owe whatever they charge.

One caution for community property states such as California and Texas: debts from during the marriage can belong to both of you, even though the scores stay separate.""",
"If you're planning to buy a home together, pull all of your credit reports first, his and hers, at AnnualCreditReport.com. Errors are easier to fix months ahead than the week you apply. Did one of you come into the marriage with much better credit than the other?",
'(To "Will changing my last name reset my credit?") No. Your history follows you. The new name gets added when your lenders report it. Tell your card companies and Social Security, then check your reports a few months later.',
'(To "We\'re divorcing. Who owes the joint card?") Both of you, as far as the card company is concerned. A divorce decree can assign the debt to one person, but the lender can still collect from either one. Close it or pay it off if you can.',
"Does a spouse's bad credit score affect yours? No, you each keep your own report and score. 4 ways it can still reach you: a joint card or loan, a card you're an authorized user on, a loan you co-sign, and a mortgage you apply for together. Get a quote in the stronger score's name alone.",1)
add('RJ-20261223-CHT-APPRAISAL','savings',"""🏡 A low appraisal can mean bringing $18,000 more cash to a $400,000 purchase, even though the price didn't change. Your lender bases the loan on the lower of the price and the appraised value.

Say you planned on 10% down. At $400,000, that's $40,000 from you and a $360,000 loan.

The appraisal comes back at $380,000. If you keep the same 10% down loan, the lender goes to 90% of $380,000, or $342,000. You still owe the seller $400,000, so your share jumps to $58,000.

You have four ways to handle it.

Ask the seller to come down. The appraisal is strong evidence, and the next buyer's lender may get a similar number. Splitting the difference is common.

Ask the lender for a reconsideration of value. Point out mistakes, such as a missing bedroom or the wrong square footage, and send recent sales nearby that the appraiser didn't use.

Pay the gap. If you love the house and plan to stay for years, you might. The Consumer Financial Protection Bureau calls it very risky, because you'd start out having paid more than the home appraised for. You can also ask whether you qualify to put less down, which usually means more mortgage insurance and a higher payment.

Leave. If your contract has an appraisal contingency, you can usually cancel and keep your deposit, as long as you act before its deadline.

Whichever way you lean, get a copy of the appraisal first and read it. You're entitled to one, and it takes ten minutes to check the basics.

If you're still shopping, ask your agent what waiving that contingency would cost you. This is the bill.""",
"FHA and VA loans have their own protection: a clause that lets you out of the contract if the home appraises for less than the price. If you're using one, ask your lender to show it to you. Has a low appraisal ever changed a deal for you, as the buyer or the seller?",
'(To "Can I just get a second appraisal?") Sometimes, but the lender decides, and you may pay for it. A reconsideration of value usually comes first and costs nothing to request. Bring specific errors or better comparable sales.',
'(To "I\'m the seller. Do I have to drop the price?") No. You can hold firm, meet in the middle, or wait for another buyer. If the buyer has an appraisal contingency, holding firm can mean they walk away with their deposit.',
"What happens if the appraisal comes in below the sale price. A $400,000 home appraises at $380,000 with 10% down: the loan drops from $360,000 to $342,000 and cash needed rises from $40,000 to $58,000. 4 options: ask the seller to lower the price, ask for a reconsideration of value, pay the gap, or walk away.")
add('RJ-20261223-CHT-CLOSING','savings',"""✍️ You can still ask for changes on closing day, but by then most of your bargaining power is gone. The lender knows you've packed.

Your best shot comes at the start. Within three business days of applying, each lender has to send you a Loan Estimate in the same format. Get a few, and ask the lender you like best to beat the others on rate or fees.

The next chance is the Closing Disclosure. You have to receive it at least three business days before you close. Put it next to your Loan Estimate and go line by line.

Some charges can't grow. The lender's own fees generally can't go up, unless something about your loan changed or your rate wasn't locked. Recording fees and services from the lender's list can rise by 10% in total. Prepaid interest, home insurance, and companies you picked yourself have no cap.

So if the origination fee went up and nothing changed on your side, you aren't haggling when you call. You're asking them to follow the rule.

At the table, you can still point out a mistake or a fee you never agreed to. A new interest rate is harder, since the paperwork has to be redone.

Three changes generally restart the three-day wait: a noticeably higher APR, a switch to a different kind of loan, or a prepayment penalty that wasn't there before.

You can also decline to sign. Know what that costs first, because your purchase contract may let the seller keep your deposit.

Read the Closing Disclosure the day it arrives. Three days is enough time to fix a problem, and an hour isn't.""",
"Refinancing your main home is different. With a new lender, you generally get three business days after signing to cancel for any reason. You don't get that when you're buying. Did anything on your closing paperwork surprise you?",
'(To "Can the seller pay some of my closing costs?") Yes, within limits set by the loan type. It has to be in the purchase contract, so ask while you\'re negotiating the price or after the inspection, not at the closing table.',
'(To "My rate lock ran out before closing. Now what?") Ask the lender to extend it. If the delay was theirs, ask them to cover the cost. Get the new rate and any fee in writing before the closing date.',
"Can you still negotiate mortgage terms at closing? Yes, but you have the least room that day. Shop Loan Estimates first, compare your Closing Disclosure 3 business days before closing, and question errors at the table. Lender fees can't grow, recording and lender-list fees can rise 10% in total, others have no limit.")
add('RJ-20261223-CHT-IRSINTEREST','savings',"""💵 If your tax refund is late enough, the IRS owes you interest on it. From January 1 to March 31, 2027, the rate is 8% a year, up from 7%.

The catch is how the IRS counts late. It gets 45 days, and the clock starts at the filing deadline, even if you filed in January.

For a 2026 return filed by April 15, 2027, the 45 days end on May 30. A refund issued by then earns nothing, no matter how long you waited.

After that, interest generally counts back to April 15. A $3,000 refund that shows up on June 30 would earn about $50 if the rate stays at 8%. The IRS sets a new rate every quarter.

If you file after April 15, the 45 days run from the day you filed. Without an extension, the interest starts that day too.

You don't have to request it. The IRS adds it to your refund or sends it separately.

The interest is taxable income, even though the refund itself isn't. You may get a Form 1099-INT for it, but you report it on the next year's return even if no form comes.

The simplest way to avoid the wait is to file electronically and choose direct deposit. Most of those refunds arrive within 21 days.

If yours is late, check Where's My Refund on IRS.gov before you call. And ignore any text or email offering to release your refund interest. The IRS doesn't start that conversation by text.""",
"The rate cuts both ways. If you owe the IRS and pay late, the same 8% applies to what you owe, plus penalties. The difference is that they get 45 days before interest is owed on your refund, and you don't get that when you pay late. What's the longest you've ever waited for a refund?",
'(To "I amended my return. Does this apply?") Interest can apply to a refund from an amended return too, but the counting is different, and those refunds take much longer. If a check comes with interest, the notice will show how it was figured.',
'(To "Mine was held for identity verification.") You may still get interest once it\'s released, since the return has to be in a form the IRS can process. Answer the letter quickly, because the delay is usually on that step.',
"Does the IRS pay interest on a late refund? Yes, at 8% a year from January 1 to March 31, 2027, but only after 45 days past the filing deadline. For returns filed by April 15, 2027, that is May 30. About $50 on a $3,000 refund paid June 30. The interest is taxable.")
add('RJ-20261223-CHT-HOBBYLOSS','savings',"""🃏 You paid $2,000 for a set of cards and sold it for $1,400. On your tax return, that $600 loss usually counts for nothing.

The IRS treats a collection you owned for enjoyment like your couch or your car. If you sell for more than you paid, the profit is taxable. If you sell for less, you can't write it off.

A loss on one item also can't cancel a gain on another. Sell one guitar at a $600 profit and another at a $600 loss, and you still have a $600 gain to report.

A hobby that costs more than it earns works much the same way. What it brings in is income. You can subtract the cost of the goods you sold, but expenses such as booth fees and mileage aren't deductible.

There are two exceptions.

If you bought collectibles as an investment, a loss can be a capital loss. It offsets your gains, then up to $3,000 of other income a year, or $1,500 if you're married filing separately. You'd need records that back you up: what you bought and why, how you stored it, and that you weren't using or displaying it mainly for fun.

If you run a real business, losses go on Schedule C. The IRS looks at whether you keep books, put in steady time, and change course when you're losing money. Making a profit in three of the last five years helps your case.

Collectibles you hold for more than a year can be taxed at up to 28% when you win, higher than the usual top rate for stocks.

Before you list anything online, find your receipts. A 1099-K reports what buyers paid you, and it knows nothing about what you spent.""",
"Inherited a collection? Your starting value is generally what it was worth on the day the person died, not what they paid decades ago. That can wipe out most of the taxable gain, so get a value in writing. What do you collect, and do you still have the receipts?",
'(To "I got a 1099-K for stuff I sold at a loss.") You don\'t owe tax on those sales, but don\'t ignore the form. The IRS gives you a way to report the amount and then back out personal items sold at a loss. Keep proof of what you paid.',
'(To "When does my hobby become a business?") There\'s no single line. The IRS looks at how you run it, the time you put in, your history of profit, and whether you depend on the income. Separate records and a bank account for it help.',
"Can you deduct a loss on a hobby or collection? Usually no. A collection you enjoyed: no. A hobby that cost more than it made: no. Collectibles held as an investment: yes, a capital loss. A real business that lost money: yes. A $600 loss does nothing for you, while a $600 gain is taxed, and the collectibles rate can be up to 28%.")
add('RJ-20261223-CHT-STATEREFUND','savings',"""🧾 Got a state tax refund this year? If you took the standard deduction on your last federal return, you don't owe federal tax on it, even when a 1099-G shows up.

The rule is about undoing a deduction. If you wrote off state income tax and then got some of it back, the IRS wants the part that saved you money.

Say you're single and got a $2,000 refund of your 2025 state tax. You itemized $17,000 that year, and the standard deduction was $15,750. Itemizing beat it by $1,250, so generally $1,250 of the refund is taxable and the other $750 isn't. It can be less if you could have deducted sales tax instead.

Two more cases come out in your favor.

If you itemized but chose to deduct sales tax instead of income tax, your state income tax refund generally isn't taxable.

If your state and local taxes were over the federal cap, part of what you paid never got deducted. That can shrink the taxable amount, sometimes to zero.

The 1099-G only reports what the state sent you. It doesn't know how you filed, and it doesn't mean you owe anything. States have to provide it by about February 1, and some only post it online.

Before you type that number into your tax software, pull last year's return. If there's no Schedule A, you're done. If there is, enter last year's figures and let the software run the worksheet, because the full refund isn't always the right answer.

One more: money you asked your state to apply to next year's tax still counts as a refund you received.""",
"If you use new tax software this year, it won't have last year's numbers, so it can tax the whole refund by mistake. Type in last year's itemized total and standard deduction when it asks. Did you itemize last year or take the standard deduction?",
'(To "Do I report it on my state return too?") Usually not. Most states with an income tax don\'t tax their own refund, and the form often has a line to subtract it. Check your state\'s instructions.',
'(To "I got the refund for an older year.") The same test applies, using the federal return for the year you deducted that tax. If you took the standard deduction that year, it isn\'t taxable.',
"Is a state income tax refund taxable on your federal return? Only if you itemized the year before and deducting that tax lowered your federal bill. Standard deduction: not taxable. Deducted sales tax: not taxable. Example: $2,000 refund, itemized $17,000 against a $15,750 standard deduction, so $1,250 is taxable.")
bad=0
for k,v in C.items():
    al=' '.join([v['cap'].replace(PS,''),v['fc'],v['rep'],v['alt'],re.sub(r'<[^>]+>',' ',open(f"h/{v['file']}.html").read().split('<main')[1].split('</main>')[0])])
    for pat in ('—','–',r'\bcrucial',r'dive into',r'unlock',r'navigat',r'quietly',r'nobody',r'free money',r'free cash',r'\bclaim your',r'everyone',r'here.s the thing',r'worth noting',r'\d{3}-\d{4}\b(?!-)'):
        for m in re.finditer(pat,al,re.I): bad+=1; print(k,pat,al[max(0,m.start()-40):m.end()+30].replace('\n',' '))
    for f,s in (('t/%s.txt',v['cap']),('t/%s.ig.txt',v['ig'])):
        if s: open(f%k,'w').write(s)
    print(k,len(v['cap']),len(v['ig']),len(v['alt']))
assert len(C)==20; json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
