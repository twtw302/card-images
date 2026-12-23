import re
def ap(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert s.count(a)>=1,(fn,a); s=s.replace(a,b)
    open(fn,'w').write(s)
ap('cards.py',[
("Travelers says about $1,500 to $5,000 is typical. Sources: Nebraska Department of Insurance; NAIC; Travelers; Farmers.","Travelers says some run about $1,500 to $5,000 per item, and others cap all your jewelry together. Sources: Nebraska Department of Insurance; Travelers."),
("30 after delivery if it\\'s not as described'","30 after delivery if it\\'s not as described, whichever is sooner'"),
("28,300","28,400"),
("Taking a honeymoon was linked to 13% lower risk, whatever it cost.","The 32% figure is weaker evidence and was strongest among women. Taking a honeymoon was linked to about 13% lower risk, a weaker result."),
("Example only; leaves out closing costs.","Example only; assumes the loan stays at 90% of value and leaves out closing costs."),
("A lower rate means new paperwork, and probably a new date.","A lower rate means new paperwork, but it doesn\\'t restart the 3-day wait by itself."),
("The lender\\'s own fees, unless your situation changed","The lender\\'s own fees and required services you couldn\\'t shop for, unless something changed or your rate wasn\\'t locked"),
("Interest then counts from the day you filed.","Interest then counts from the day you filed, or from April 15 if you had an extension."),
("Hobby costs aren\\'t deductible now, and what it brought in is still income.","Expenses aren\\'t deductible now. You can subtract what the items you sold cost you. The rest is income."),
("The $600 gain is taxed, at up to 28% if you held it over a year.","The $600 gain is taxed. For collectibles held over a year, the rate can be up to 28%."),
("up to $3,000 of other income a year.","up to $3,000 of other income a year ($1,500 if married filing separately)."),
("Example: single, $2,000 state refund","Example: single, under 65, $2,000 state refund")])
ap('caps.py',[
("If you choose friends and family, it doesn't.","If you choose friends and family, it doesn't. And if you pick the item up in person, a claim that it never arrived usually isn't covered."),
("28,300","28,400"),
("the risk was 32% higher.\n","the risk was 32% higher, though that result was weaker and showed up mainly among women.\n"),
("in a study of 3,151 Americans who had married, the smallest","in a study of 3,151 Americans who had married, once income, age, and other differences were accounted for, the smallest"),
(", after accounting for income, age, education, and other differences.","."),
("The study shows an average difference in risk, and most marriages at every budget in it aren\\'t explained by the wedding bill.","The study shows an average difference in risk. It can\\'t tell you how any one marriage turns out."),
("so ask the lender and the title company about both.","so ask the lender and the title company about both. In a community property state, some loans, such as FHA, count your spouse's debts even if only you apply."),
("Their credit reaches you only through accounts you share.","Their credit usually reaches you through accounts you share."),
("A low appraisal can cost you $18,000 on a $400,000 house,","A low appraisal can mean bringing $18,000 more cash to a $400,000 purchase,"),
("Now the lender will go to 90% of $380,000, or $342,000.","If you keep the same 10% down loan, the lender goes to 90% of $380,000, or $342,000."),
("because you'd start out having paid more than the home appraised for.","because you'd start out having paid more than the home appraised for. You can also ask whether you qualify to put less down, which usually means more mortgage insurance and a higher payment."),
("The lender's own fees generally have to match, unless something about your loan changed.","The lender's own fees generally can't go up, unless something about your loan changed or your rate wasn't locked."),
("If you file late, the 45 days run from the day you filed, and so does the interest.","If you file after April 15, the 45 days run from the day you filed. Without an extension, the interest starts that day too."),
("The IRS mails a Form 1099-INT when the interest is $10 or more, and you report it on the next year's return.","You may get a Form 1099-INT for it, but you report it on the next year's return even if no form comes."),
("A refund that arrives before then earns nothing,","A refund issued by then earns nothing,"),
("So a refund delay costs them what a late payment costs you, minus the penalties.","The difference is that they get 45 days before interest is owed on your refund, and you don't get that when you pay late."),
("What it brings in is income, and the supplies, booth fees, and mileage aren't deductible.","What it brings in is income. You can subtract the cost of the goods you sold, but expenses such as booth fees and mileage aren't deductible."),
("up to $3,000 of other income a year.","up to $3,000 of other income a year, or $1,500 if you're married filing separately."),
("while a $600 gain is taxed at up to 28%.","while a $600 gain is taxed, and the collectibles rate can be up to 28%."),
("so $1,250 of the refund is taxable. The other $750 isn't.","so generally $1,250 of the refund is taxable and the other $750 isn't. It can be less if you could have deducted sales tax instead."),
])
