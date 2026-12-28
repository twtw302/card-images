import hashlib,os
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
END="R.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def fb(b,h,ps=True): return b.strip()+'\n\n'+h+'\n\n'+(PS+'\n\n' if ps else '')+END
T={}
T['TW-20261228-RER-02']=fb("""📋 Most of what a family owns can skip probate without a trust. This version adds two more routes people forget, the car and the small leftovers, so the list now covers almost everything in a typical estate.

Beneficiary designations come first because they cover the biggest accounts: IRAs, 401(k)s, life insurance, and annuities. The name on the form gets the money, whatever the will says.

Bank accounts and savings bonds can carry a payable-on-death beneficiary, and brokerage accounts a transfer-on-death one. You keep full use while you are alive, and the beneficiary collects with a death certificate.

A transfer-on-death deed does the same for a house, in the states that allow it. It does nothing while you are alive, and you can still sell or change it without asking anyone.

A Lady Bird deed, or enhanced life estate deed, is recognized in five states: Florida, Michigan, Texas, Vermont, and West Virginia.

Joint ownership with right of survivorship passes property to the surviving owner, but in many states the title has to say so.

Some states also let you name a beneficiary on a car title. California does it through the DMV and Ohio through a notarized form at the title office.

Whatever is left outside the forms can often pass with a small-estate affidavit instead of a full probate case, as long as it is under your state's dollar limit.

The tax treatment is not the same across these. A house or brokerage account gets a step-up in basis at death. An IRA, a 401(k), or the gain inside an annuity does not.

And because every one of these beats the will, an old form can undo the plan.""",'#thewaystowealthestate')
T['TW-20261227-RER-01']=fb("""📈 Every line on this card is now a 2027 number: the 0% rate on long-term gains covers up to $102,100 of taxable income for a married couple and $51,050 for a single filer. Whether your gain lands under that line depends less on the sale than on everything else you take out that year.

When you sell an investment you have held for more than a year, the profit is taxed at 0%, 15%, or 20%, depending on your total taxable income after deductions.

For 2027, gains are taxed at 15% above those lines, and at 20% above $633,600 for a married couple or $563,200 single.

The order is what catches people. Ordinary income, meaning pensions, IRA withdrawals, wages, interest, and the taxable part of Social Security, fills the brackets first. Gains stack on top of it. Only the 0% room left over shelters the gain.

Take the example on the card. A couple under 65 with $90,000 of pension and IRA income takes the $33,200 standard deduction, leaving $56,800 of taxable income. That leaves $45,300 of room under the $102,100 line, so a $45,300 long-term gain would owe no federal income tax.

Add a $30,000 Roth conversion in the same year and the room shrinks to $15,300. The other $30,000 of the gain is now taxed at 15%: $4,500, for a sale that did not change.

Turning 65 adds $1,700 per spouse to the standard deduction in 2027, and the senior deduction can add more for those who qualify, so the room grows. Social Security income adds a second effect, because a gain can make more of a benefit taxable.

Higher earners can also owe a separate 3.8% tax on investment income above $250,000 of modified adjusted gross income for a couple, $200,000 single.""",'#thewaystowealthtaxes')
T['TW-20261227-RER-02']=fb("""📁 The day you need these papers is usually the worst day to look for them. This version adds two more that a hospital or an executor asks for early: the insurance cards and the last two tax returns.

The call can come on an ordinary day: a fall, a stroke, a bank teller who will not talk to you about your mother's account. What decides whether you can step in is mostly paper, and five of these twelve have a deadline.

The five on the left need your parent's signature, and a signature only counts while they have the legal capacity to make that decision. A dementia diagnosis does not end capacity on its own, so an early diagnosis is a reason to call an estate planning attorney this month, not a reason to assume it is too late.

The durable financial power of attorney lets you pay bills and manage accounts. Without one, the usual route is a guardianship or conservatorship case in court, which takes months, costs money, and becomes public record.

The healthcare power of attorney names who decides when your parent cannot, and the living will records what they would want. The HIPAA authorization lets doctors and insurers talk to the family members your parent names. Many healthcare power of attorney forms already include that language, so check before signing a second form.

The seven on the right are about finding things. Beneficiary designations override the will, so a form filled out decades ago can send an IRA somewhere no one intended. The insurance cards tell a hospital who pays. The tax returns and the 1099s behind them point to the accounts that pay interest or dividends, which is often the fastest way to build the account map.

Social Security is a separate gap. It pays benefits to a representative payee, and a power of attorney does not make someone one. Your parent can name up to three people in advance, in their my Social Security account, by phone, or at a local office.

These are U.S. rules, and document names and forms differ by state.""",'#thewaystowealthcaregiving')
pap="""🗂️ January is when the new statements and tax forms start piling up, so here is the FTC's full keep-and-shred list in one place. Every item is on the card, grouped by how long it should stay.

The keep-forever group holds the papers that are hardest to replace. The FTC says to lock up birth certificates, Social Security cards, passports, wills, and powers of attorney, somewhere secure that a family member can reach if they ever need to.

The 3-year rule for tax returns is the starting point. The IRS says to keep records 6 years if you left out income worth more than 25% of what your return shows, 7 years if you claimed a loss from worthless securities or a bad debt, and indefinitely if you never filed.

For the one-year papers, the FTC says that if you can see them online, you can shred the paper copies.

The shred list is the one that builds up: credit offers, ATM receipts, old cards and IDs. Each one carries enough of your information to be useful to someone going through your trash.

If you don't have a shredder, the FTC suggests looking for a local shred day in your community."""
T['RJ-20261228-RER-01']=fb(pap,'#thewaystowealthsavings',False)
T['RJ-20261228-RER-01.ig']=T['RJ-20261228-RER-01']
T['RJ-20261227-RER-01']=fb("""👶 A C-section in Alaska has a median in-network cost of $42,044. In Alabama the same surgery runs $11,281. This version adds the C-section figure for every state beside the vaginal delivery, so you can see both ends of what a birth can cost.

FAIR Health looked at commercial insurance claims. The national median is $15,728 for a vaginal birth and $19,911 for a C-section.

Alaska is the highest for both. Alabama is the lowest for both. New Jersey, New York, and Connecticut all sit above $21,000 for a vaginal birth.

Those figures cover the whole bill: the hospital stay, the delivery room, anesthesia, ultrasounds, lab work, fetal monitoring, even the breast pump.

They are not what you pay. They are what your plan and you pay together. Your share comes from three numbers on your plan: the deductible, the coinsurance, and the out-of-pocket maximum.

For most families with insurance, the out-of-pocket maximum is the number that matters. It is the most you would pay for in-network care in the plan year, so it is the worst case to plan around, whichever way the baby arrives. If the baby is born in one plan year and the follow-up care runs into the next, you can hit the maximum twice.

Two calls before the due date: ask the plan for your out-of-pocket maximum, and confirm the hospital and your delivering doctor are both in network. If an out-of-network anesthesiologist works at an in-network hospital, the No Surprises Act limits you to in-network cost sharing.""",'#thewaystowealthsavings')
T['RJ-20261227-RER-01.ig']=fb("""👶 A C-section in Alaska has a median in-network cost of $42,044. In Alabama the same surgery runs $11,281. This version adds the C-section figure for every state beside the vaginal delivery.

FAIR Health looked at commercial insurance claims. The national median is $15,728 for a vaginal birth and $19,911 for a C-section. Alaska is the highest for both, Alabama the lowest.

Those figures cover the whole bill: the stay, the delivery room, anesthesia, ultrasounds, lab work, and fetal monitoring. They are what your plan and you pay together.

Your share comes from the deductible, the coinsurance, and the out-of-pocket maximum. For most insured families the out-of-pocket maximum is the worst case to plan around, whichever way the baby arrives. If the birth and follow-up care fall in two plan years, you can hit it twice.

Two calls before the due date: ask the plan for your out-of-pocket maximum, and confirm the hospital and your delivering doctor are both in network. If an out-of-network anesthesiologist works at an in-network hospital, the No Surprises Act limits you to in-network cost sharing.""",'#thewaystowealthsavings',False)
for k,v in T.items():
    assert '\u2014' not in v and '\u2013' not in v
    p=os.path.abspath('t/'+k+'.txt'); open(p,'w').write(v); print(k,len(v),'sha256:'+hashlib.sha256(v.encode()).hexdigest()+':'+p)
