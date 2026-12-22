ADD={
'twtw-rer-ship-counselor-every-state':'The help is the same whether you are new to Medicare or have had it for 20 years.',
'twtw-rer-20-worst-states-retire':'A cheap house in a place you do not like is not a bargain. You will spend the savings on plane tickets to somewhere else.',
'twtw-rer-4-retirement-rules-update':'If the total surprises you, that is useful too. It is much easier to adjust at 58, while you are still working, than at 72.',
'twtw-rer-renting-vs-buying-400k-home':'If you will probably move within five years, renting deserves a hard look, even when friends tell you it is throwing money away.',
'twtw-rer-lost-your-home-tomorrow':'If you do have to file a claim one day, you will be tired and upset. The video does the remembering for you, and you can watch it as many times as you need.',
'twtw-rer-best-day-to-retire-2027':'If you are married and your spouse is on your health plan, ask about their coverage in the same meeting. An older worker often has Medicare to turn to. A 61-year-old spouse does not.',
'twtw-rer-85000-retirement-income-2015-2027':'And if you are helping a parent with taxes this spring, check that the age 65 add-on is on the return. It is one line, and it is easy to miss.',
'twtw-rer-va-aid-attendance-assisted-living':'It is worth one phone call to find out.',
'twtw-rer-debit-vs-credit-card-fraud':'If you help an older parent, set up the same alert on their account and have it go to both of you.',
'twtw-rer-when-americans-claim-social-security':'If you are married, do this part together. The best age for one of you often depends on what the other one does, and most couples plan it as two separate decisions.',
'twtw-rer-nursing-home-day-1-21-101':'It is an easier talk at the kitchen table than in a hospital hallway.',
'twtw-rer-5-things-will-not-protect':'Look at retirement accounts from old jobs, life insurance through work, and any bank account you opened years ago.',
'twtw-rer-10000-ira-withdrawal-costs-2700':'If you use a tax preparer, ask for this comparison before December, while there is still time to change the plan. In April it is only an explanation.',
'twtw-rer-mortgage-rate-year-you-bought':'Only eight of them, in fact, and all between 2012 and 2021. You can hope for it. I would not build a plan around it. Buy when the payment fits your budget at the rate you can get today, and treat a lower rate later as a bonus.',
'twtw-rer-mortgage-when-homeowner-dies':'Put that note with the insurance policy and the will, where someone can find it.',
'twtw-rer-medicaid-long-term-care-plan-6':'If your parents are healthy, start with the easiest question. Ask whether they have given away anything large in the past five years, and write down the date and the amount. It will matter later.',
'rj-rer-12-jobs-burnout-runs-high':'If someone you love does one of these jobs, dinner on a work night goes a long way.',
'rj-rer-16-store-brands-name-brand-makers':'The dates and codes are listed there, and most stores will refund you even without a receipt when an item is part of a recall. It takes a minute to check, and it is worth doing before the kids pour a bowl.',
'rj-rer-costco-price-tags-codes':'And the lowest price in the building is still too much for something you will throw away. Before a bulk markdown goes in the cart, ask whether you will finish it before it expires. That is where the savings disappear for a small household.',
'rj-rer-how-long-your-password-lasts':'It is a good way to spend a slow afternoon over the holidays. Write down the new email password once, on paper, and put it with your important documents until you are sure the password manager is working.',
'rj-rer-29-car-brands-upkeep-cost':'If your own car is past year five and running well, this table is also a good argument for keeping it. The next repair is usually cheaper than a new payment. Get two quotes on anything over $500, and ask each shop what would happen if you wait six months.',
'rj-rer-30-car-brands-consumer-reports-2027':'Nothing on this list beats having no car payment. If you are trading in, get an offer online from two other places first, so you know what yours is worth before anyone at the dealership tells you.',
'rj-rer-61-vehicles-iihs-top-award':'You can filter it by price, and many of the picks cost far less than a new car. Check for open recalls on the same visit, since those repairs are done at no charge. Bring the full list with you, because a dealer may only point you to what is on the lot that day, new or used.',
'rj-rer-6-ways-pay-less-rental-car':'Keep the video until the final receipt comes in.',
'rj-rer-sales-tax-all-50-states':'If you are retired and deciding where to live, sales tax is one line on that list. Property tax, income tax on your pension, and insurance usually matter more. Add up all of them for your own household before you compare two different states side by side.',
}
for k,x in ADD.items():
    v=C[k]; p=v['body'].rsplit('\n\n',1); b=p[0]+'\n\n'+x+'\n\n'+p[1]
    for f in('text','igtext'): v[f]=v[f].replace(v['body'],b)
    v['body']=b
