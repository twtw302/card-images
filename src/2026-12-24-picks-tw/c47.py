from capkit import *
b="""🏠 On most fixed-rate loans, the loan payment stays the same for as long as you have the loan. A fixed rate does nothing for the part of your payment that goes to property taxes and insurance.

That part sits in an escrow account. Your servicer collects a slice of the yearly bills each month, pays them when they come due, and redoes the math once a year.

When the bills go up, the payment can rise by more than the bills did. In this example, taxes and insurance rise by $1,200 a year. That adds $100 a month going forward. The yearly review also finds the account $1,200 short, because last year's payments were set for the old bills. Catching up adds another $100 a month for 12 months.

So a $2,000 payment becomes $2,200. After a year the catch-up ends, and it drops to $2,100 if the bills hold steady.

Your own shortage could be larger or smaller. It depends on when the bills were paid and whether your servicer raised its cushion. Federal rules let it hold up to one-sixth of a year's escrow bills as extra, or about two months' worth.

Check the two bills first. Compare the tax figure with your local tax bill, and look for a homestead or senior exemption that dropped off. Then compare the premium with your policy. If your coverage lapsed, the servicer may have bought insurance for you, and that usually costs more than a policy you find yourself.

If the shortage is at least one month's escrow payment, your servicer can't demand it all at once. When it asks you to repay, it has to spread that over at least 12 months. A negative balance follows a different rule and can be collected faster. You can also ask to pay a shortage sooner, which removes the catch-up but not the higher bills.

If a number looks wrong, call first. Then send a written notice of error to the address your servicer uses for errors, which may not be the one you send payments to.

A payment can also change because of an adjustable rate, a temporary buydown that ended, or a change in mortgage insurance."""
ig="""🏠 On most fixed-rate loans, the loan payment stays the same. A fixed rate does nothing for the part of your payment that goes to property taxes and insurance.

That part sits in an escrow account. Your servicer collects a slice of the yearly bills each month, pays them when they come due, and redoes the math once a year.

When the bills go up, the payment can rise by more than the bills did. In this example, taxes and insurance rise by $1,200 a year. That adds $100 a month going forward. The yearly review also finds the account $1,200 short, because last year's payments were set for the old bills. Catching up adds another $100 a month for 12 months.

So a $2,000 payment becomes $2,200. After a year the catch-up ends, and it drops to $2,100 if the bills hold steady.

Check the two bills first. Compare the tax figure with your local tax bill, and look for an exemption that dropped off. Then compare the premium with your policy. If your coverage lapsed, the servicer may have bought insurance for you, and that usually costs more.

If the shortage is at least one month's escrow payment, your servicer can't demand it all at once. When it asks you to repay, it has to spread that over at least 12 months. A negative balance follows a different rule and can be collected faster. You can also ask to pay a shortage sooner, which removes the catch-up but not the higher bills.

If a number looks wrong, call first, then send your servicer a written notice of error."""
add('P4','twtw-cht-mortgage-payment-went-up-4-checks-2026-12-24',"Why Your Mortgage Payment Went Up When Your Rate Didn't, and 4 Things to Check",'home-escrow-shortage-payment-increase',b,'#thewaystowealthhome',
"Paying off the shortage only lowers the payment for a year. A lower insurance premium, or a property tax exemption you haven't applied for, lowers it for as long as it lasts.\n\nWhich went up more at your house this year, the taxes or the insurance?",
["Sometimes. It depends on your loan and your lender, and many want a certain amount of equity first. You'd then have to pay the tax and insurance bills yourself when they come due.",
 "That's a surplus. If you're current on the loan and the yearly review finds $50 or more in escrow beyond what it needs, cushion included, the servicer has to refund it within 30 days."],
"Waterfall chart of a mortgage payment. Old payment $2,000: a $1,500 loan payment that doesn't change plus $500 escrow. Add $100 for higher taxes and insurance and $100 to repay last year's shortage. New payment $2,200 for 12 months. Four things to check: the tax bill, the insurance premium, the cushion (capped at one-sixth of a year's escrow bills), and the shortage.",ig,ltag='SLATE BROAD')
b="""💍 If you were married for at least 10 years, your ex's work record may be worth a monthly check to you, even if you haven't spoken in decades.

The most it pays is half of your ex's full benefit, which is the amount they'd get at full retirement age. On a full benefit of $2,000, that's $1,000 a month if you wait until 67, or $650 if you start at 62. The cut for starting early is permanent.

Waiting past full retirement age doesn't help. Your own benefit keeps growing until 70, but this one stops at half.

It also isn't paid on top of your own benefit. When you file, you're generally treated as applying for both. Social Security pays yours first, then adds the difference if your ex's record would pay more.

That's what the fourth rule is about. If your own full benefit is at least half of your ex's, their record adds nothing while they're alive.

Your claim doesn't lower your ex's check, or one paid to their current spouse. Your ex doesn't have to have filed yet, either. If they haven't, they need to be 62 or older, and you need to have been divorced at least two years.

If you remarry, you generally can't collect on a former spouse's record unless that later marriage ends.

The rules change if your ex has died. You may get 71.5% of their benefit at 60, rising to 100% at your full retirement age, and remarrying after 60 doesn't cost you that.

If you're still working, the earnings limit applies to this check too. In 2027, Social Security holds back $1 for every $2 you earn over $25,560 if you're under full retirement age all year.

Have your marriage certificate and divorce decree ready when you apply. If you don't know your ex's Social Security number, their date and place of birth and their parents' names can help."""
add('P5','twtw-cht-ex-social-security-record-2027-5-rules-2026-12-24',"What Your Ex's Social Security Record Can Pay You in 2027, and the 5 Rules to Qualify",'ss-divorced-spouse-benefit',b,'#thewaystowealthsocialsecurity',
"Your half is based on your ex's full benefit, not the check they get. If your ex claimed at 62, their check is smaller than the number your share is based on. If they waited until 70, their check is bigger.\n\nDid you know about the 10-year rule when you were getting divorced?",
["You apply on your own, and your ex doesn't have to sign or agree to anything. It doesn't change their check.",
 "The 10 years run up to the day the divorce became final. At nine years and eight months, this benefit isn't available on that ex's record. If another marriage lasted 10 years, check that one."],
"Table of what an ex's Social Security record can pay per month at 62, 65, and 67. Ex's full benefit $1,500: $487, $625, $750. $2,000: $650, $833, $1,000. $2,500: $812, $1,041, $1,250. $3,000: $975, $1,250, $1,500. $4,188, the maximum for a worker retiring at full retirement age in 2027: $1,361, $1,745, $2,094. Five rules: married at least 10 years, 62 or older, not married now, own full benefit less than half of the ex's, and the ex already gets Social Security retirement or disability, or is 62 or older with the divorce at least 2 years old.",ltag='CHAT')
b="""🎓 On your kid's 18th birthday, a lot of the access you've had for years goes away.

In most states, 18 makes them a legal adult. Their medical, school, tax, and bank information belongs to them, even while they're on your insurance and you're paying the tuition.

You aren't completely shut out. A doctor can still talk with you if you're involved in your child's care and they don't object. A college can share records with you if your child is your tax dependent. But in both cases they're allowed to, not required to. The IRS can also talk with you if your child is on the call and agrees.

The health care power of attorney matters most in an emergency. Without one, state law usually decides who speaks for your child. In Illinois, for example, a spouse comes ahead of a parent.

A HIPAA authorization is narrower. It lets a doctor or hospital share information with you, but it doesn't let you make decisions.

For taxes, Form 8821 lets you see your child's IRS information. Form 2848 lets you represent them, and a parent doesn't have to be an accountant to do it.

For money, ask the bank which form it accepts before you count on a general power of attorney.

The federal student aid account is different. No form lets you use your child's login. They sign the FAFSA with their own account, and you use yours for the parent section.

Your child has to sign every one of these, so talk about it before they head back to school. They can say no, and they can cancel most of these later."""
add('P6','twtw-cht-kid-turned-18-6-signed-forms-2026-12-24','Your Kid Turned 18, and 6 Things You May Need a Signed Form to Do','family-child-18-what-parents-lose-access-to',b,'#thewaystowealthfamily',
"Check the witness rules before you print the health care form. In Illinois, it takes one adult witness, and that person can't be a parent or another relative of the one signing.\n\nIf your kid is already 18, which of these six do you have on file?",
["You may still see some of the mail from the plan, but the insurer can ask for your child's written permission before it talks with you about their care. Ask it for its authorization form.",
 "It depends on your state. A custodial account usually passes to your child at 18 or 21, and later in some states. After that it's theirs, like any other account in their name."],
"Table of 6 things a parent may need a signed form to do after a child turns 18. Medical updates: HIPAA authorization from the doctor or hospital. Emergency decisions: health care power of attorney, the state's official form. College grades and bills: FERPA release from the college. Bank account: power of attorney or a joint account, from the bank. IRS: Form 8821 to see, 2848 to act. Student loans: a release form from the loan servicer. No form lets a parent use the child's federal student aid account.",b,ltag='CHAT')
b="""🌱 The Treasury puts $1,000 in a Trump Account for a U.S. citizen born from 2025 through 2028, once someone requests it. This table shows what a deposit that size could look like by 18 if it grew at a steady 4%, 6%, or 8% a year.

It's an illustration, not a forecast. Until the year your child turns 18, these accounts have to hold funds that track mostly U.S. stocks, and stocks don't move in straight lines. A child born in 2011 has only two years before 18, and a two-year stretch can end lower than it started.

Time does most of the work here. At 6%, the same $1,000 becomes about $1,338 for a child born in 2014 and about $2,693 for one born in 2026.

If your child was born before 2025, the $1,000 won't come from the Treasury. It would be money your family adds, and it counts toward the $5,000 a year that family, friends, and an employer can put in combined.

Where the money came from also changes the tax. After-tax dollars from your family come back out untaxed, and only the growth is taxable. The Treasury's $1,000 and everything it earns are taxed as income.

Your child doesn't have to take the money out at 18. Starting January 1 of that year, regular IRA rules mostly apply, so it can stay put. A withdrawal before 59½ can bring a 10% penalty on the taxable part unless an exception fits, such as college costs.

The $1,000 doesn't show up on its own. Treasury now opens accounts automatically, but someone still has to request the deposit on Form 4547. Treasury says a parent or guardian also has to claim the account for that money to arrive. The account has to be claimed and activated before family can add money, too."""
add('P7','twtw-cht-1000-trump-account-by-18-by-birth-year-2026-12-24',"What $1,000 in Your Child's Trump Account Could Be by Age 18, by Birth Year",'family-trump-account-1000-once-by-birth-year',b,'#thewaystowealthfamily',
"Inflation isn't in the table. If prices rose 3% a year, $2,693 in 17 years would buy about what $1,629 buys today.\n\nWould you want your child to leave the account alone at 18, or use it for school?",
["Yes, there's still time. A U.S. citizen born from 2025 through 2028 can get it once someone who expects to claim them as a dependent requests it on Form 4547. Treasury says the account has to be claimed, too.",
 "Yes. Family, friends, and an employer can add up to $5,000 a year combined in 2026 and 2027. Each extra $1,000 added on the same date would follow the same row of the table."],
"Illustration, not a forecast, of one $1,000 deposit on January 1, 2027, valued on January 1 of the year a child turns 18, at 4%, 6%, and 8% a year. Born 2010: $1,040, $1,060, $1,080. Born 2015: $1,265, $1,419, $1,587. Born 2020: $1,539, $1,898, $2,332. Born 2025: $1,873, $2,540, $3,426. Born 2026: $1,948, $2,693, $3,700. The Treasury pays the $1,000 for U.S. citizens born 2025 to 2028 once someone requests it. For other years, the family adds it.",b,ltag='CHAT')
