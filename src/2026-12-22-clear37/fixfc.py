import re
def ed(fn,L):
    s=open(fn).read()
    for a,b in L:
        assert a in s,(fn,a); s=s.replace(a,b)
    open(fn,'w').write(s)
s=open('b3.py').read()
sd=re.search(r"SD\|[^;']*",s)[0]; print(sd); cat=sd.split('|')[-1]
ed('b3.py',[(re.search(r"NE\|Warren Buffett[^;]*",s)[0],'NE|Not yet named|n/a|n/a|'+cat),("==49","==48"),
("Ten of the 49 got there selling things people buy:","Ten of the 48 fortunes came from selling things people buy:"),
("*Each.  Forbes could not identify South Dakota\\'s.","*Each. Warren Buffett led Nebraska until he died Dec. 1; Forbes has not named a successor. It could not identify South Dakota\\'s."),
("*Each. South Dakota is not shown because Forbes could not identify its richest resident.","*Each. Not shown: South Dakota, which Forbes could not identify, and Nebraska, led by Warren Buffett until he died Dec. 1."),
("Every cost below is common.","Some families face every cost below."),
("so families do, or long-term care insurance does.","Families, insurance, or Medicaid pay."),
("<b>more than 7.15% every year</b>, after tax,","<b>average more than 7.15% a year</b>, after tax,"),
("an investment has to earn ","an investment has to "),
("You get 30 days to fix it before a paper check is delayed.","You get 30 days to fix it, or a paper check comes about six weeks later."),
])
s=open('b3.py').read(); s=s.replace("does not pay for a long stay, Families,","does not pay for a long stay. Families,")
s=re.sub(r"what households 65 and older spend now","what households 65 and older spent in 2025",s); open('b3.py','w').write(s)
print(re.search(r".{60}Families, ins.{60}",s)[0]); print(re.search(r"The same retirement each time.{200}",s)[0])
ed('b2.py',[("13 Restaurant Chains","12 Restaurant Chains"),("d('IHOP','55+ menu','Lower-price section'),",""),
("AARP member benefits, dennys.com, and ihop.com,","AARP member benefits and dennys.com,"),
("<b>\"Do you have a senior discount?\"</b> before you order, and have your ID ready.","<b>\"Do you have a senior discount?\"</b> before you order. Many IHOPs, for one, have a 55+ menu."),
("(\"Denny's and IHOP:\",'55+ menus with smaller-price meals')","(\"Denny's and many IHOPs:\",'55+ menus with lower-price meals')"),
("A national directory with more than 7,000 resources.","A national directory of low-cost clinics and aid programs."),
("Costco caps its markup","The markup is small"),("It says a Kirkland item is marked up no more than 15% over cost.","Costco reportedly adds no more than 15% to a Kirkland item\\'s cost."),
("A Digital Costco Shop Card comes after you travel.","A Digital Costco Shop Card comes about 10 days into the trip."),
("</b> of Costco spending to break even.","</b> of eligible Costco spending to break even. Gas does not count."),
])
ed('caps.py',[("Cost Plus adds $5.25 per order, whether the box holds one bottle or four.","Cost Plus adds $5.25 to an order of one or two prescriptions, and a little more for three or four."),
("We kept only the 13 chains","We kept only the 12 chains"),
("Two of them, Denny's and IHOP, need only your age. Both print a 55+ section with lower-priced meals.","One of them, Denny's, needs only your age. Its 55+ menu has lower-priced meals."),
("Ask whether they can be combined at your location. Many will not.","Denny\\'s says discounts cannot be combined, so order whichever comes out lower."),
("Table of 13 restaurant chains with a published senior or AARP discount, including 55+ menus at Denny\\'s and IHOP and","Table of 12 restaurant chains with a published senior or AARP discount, including the 55+ menu at Denny\\'s and"),
("Costco says it marks a Kirkland item up no more than 15% over what it paid.","Costco reportedly marks a Kirkland item up no more than 15% over what it paid."),
("The 15% cap is Costco\\'s own statement about its markup. It does not mean","The 15% figure is widely reported, not a published Costco promise. It does not mean"),
("it takes $3,250 of spending to come out even","it takes $3,250 of eligible spending, not counting gas, to come out even"),
("a Digital Costco Shop Card that arrives after you travel","a Digital Costco Shop Card, emailed about 10 days after the trip starts"),
("The fall numbers come out in the new year.","The July through September numbers should come out in early 2027."),
("Paying off one car or card raises your limit without a move.","Below $60,000, paying off a car or card can raise your limit without a move."),
("Forbes could not identify the richest person in South Dakota this year.","Two states are open. Forbes could not identify the richest person in South Dakota. Warren Buffett led Nebraska until he died on December 1, and Forbes has not named who is next."),
("You can ask the lender to drop it once you reach 80% of the original value, which would help the 5% side somewhat.","You can ask the lender to drop it at 80% of the original value. On this payment schedule that comes in year 11, so it does not change these results unless you pay extra."),
("A year of physical work after 55 earns 2 points.","A year of physical work at 55 or older earns 2 points."),
("Twelve of the 49 richest state residents made it in technology. Ten made it selling things people buy every week.","Twelve of the 48 richest state residents on this card are there because of technology. Ten of the fortunes came from selling things people buy."),
("Finance accounts for eight states.","Finance accounts for seven states."),
("South Dakota is missing because Forbes could not identify its richest resident.","Two states are missing. Forbes could not identify South Dakota's richest resident, and Warren Buffett led Nebraska until he died on December 1."),
("Lists of the richest person in 49 states","Lists of the richest person in 48 states"),("finance 8,","finance 7,"),
("The family is made up, but the costs are ordinary.","The family is made up, but some families face each of these costs."),
("after a qualifying hospital visit","after a qualifying inpatient hospital stay"),
("That is what households 65 and older spend on average.","That is what households 65 and older spent on average in 2025, adjusted to 2026 dollars."),
("your money has to earn more than that every year after tax","your money has to average more than that a year after tax"),
("Most IRS letters start with a computer that could not match two numbers. Seven small mistakes cause many of them, and all seven are easy to check before you file.","Many IRS letters start with a computer that could not match two numbers. Seven small mistakes can bring one, and all seven are easy to check before you file."),
("Most are about one item, and many are settled by mail.","Many are about one item and can be settled by mail."),
])
