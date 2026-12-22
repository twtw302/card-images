import re
F={f:open(f).read() for f in ['a.py','a2.py','b.py','b2.py','caps.py','caps2.py','caps3.py','caps4.py']}
def r(f,x,y):
    x1=x.replace("'","\\'") if x not in F[f] else x
    assert F[f].count(x1)==1,(f,F[f].count(x1),x[:60])
    F[f]=F[f].replace(x1,y.replace("'","\\'") if "\\'" not in y else y)
cap={}
def rc(x,y,strs=False):
    fs=[f for f in ('caps.py','caps2.py','caps3.py','caps4.py') if x in F[f] or x.replace("'","\\'") in F[f]]
    assert len(fs)==1,(fs,x[:50]); f=fs[0]
    esc=x not in F[f]; x1=x.replace("'","\\'") if esc else x
    assert F[f].count(x1)==1,x[:50]
    F[f]=F[f].replace(x1,y.replace("'","\\'"))
rc("The test got harder this year. The institute put more weight on protecting people in the back seat, and that is where several popular models fell short.","The award got harder to earn this year. Cars now need a good score for avoiding pedestrians and at least an acceptable score in a newer test for avoiding other vehicles at higher speeds. Good back-seat protection is still required.")
rc("Recall notices have to. So I went through","Recall notices name the company responsible. So I went through")
rc("also makes or packs a brand","also makes, packs, or imports a brand")
r('b.py',"Recall notices have to name the maker. That is how we know.","Recall notices name the company responsible. That is how we know.")
r('b.py',"'Made or packed by'","'Made, packed, or imported by'") if False else None
F['b.py']=F['b.py'].replace("Made or packed by","Made, packed, or imported by")
r('a2.py',"dy('Days 1 to 20','Medicare pays'","dy('Days 1 to 20','You pay nothing'") if False else None
F['a2.py']=F['a2.py'].replace("'Days 1 to 20','Medicare pays'","'Days 1 to 20','You pay nothing'")
r('a2.py',"The market has not been much lower since, so compare your own rate with a real quote before paying to refinance.","The weekly average dipped to 5.98% in February 2026 and was 7.15% on December 17. Compare your own rate with a real quote before paying to refinance.")
r('b2.py',"EV9, K4, Sorento","EV9, K4 sedan, Sorento")
r('a.py',"Bathing, dressing, eating, a nursing home stay, or very poor eyesight.","Bathing, dressing, eating, a nursing home stay, or very poor eyesight. The veteran must also be 65 or older or disabled.")
rc("did not need to have served in combat.","did not need to have served in combat. A veteran generally has to be 65 or older, or have a permanent and total disability.")
rc("up to $500 if you take longer.","up to $500 if you take longer. If only the number was copied and you still have the card, the 60-day deadline is the one that matters most.")
rc("The renter's figure is before any tax on investment gains. Homeowners can also exclude a lot of gain from tax when they sell, which would help the buyer a little more.","Neither figure counts income tax. The renter could owe tax on investment gains, while homeowners can often exclude a large gain on a sale, so taxes would tilt this toward the buyer.")
rc("would each move the crossover earlier","could each move the crossover earlier")
rc("the buyer wins by a wide margin.","the buyer comes out ahead, and the gap grows every year.")
r('b2.py',"The waiver is your proof.","Get a waiver from the contractor and from each subcontractor.")
rc("Ask for one each time you hand over a check.","Ask for one from the contractor and each subcontractor every time you hand over a check.")
r('b.py',"Setup before a shift, after-hours email, and working through lunch usually count.","If you can earn overtime, early setup, after-hours email, and working through lunch usually count.")
r('b.py',"Punishing you for using these rights is its own violation.","Punishing you for using most of these rights is its own violation.")
r('b.py',"Not a ranking. Each survey asked a different question. All workers: Gallup, third quarter 2026. AMA figures are for physicians at participating organizations.","Not a ranking. Each survey asked a different question. Years are when results came out. The officer survey was taken in 2020 and included supervisors, the EMS survey in 2022. All workers: Gallup, third quarter 2026.")
rc("Write down who the mortgage company is and where the login is kept. Would your family know?","Write down who the mortgage company is and where the login is kept.\n\nWould your family know?")
rc("Put it with the insurance policy and the will, where someone can find it.","Put that note with the insurance policy and the will, where someone can find it.")
r('a.py',"Your pension and Social Security do not care about the date. Your last paycheck and vacation payout do.","Social Security and most pensions pay about the same either way. Your last paycheck and vacation payout may not.")
r('a.py',"You have likely used most of the 2026 limit.","You may have already used much of the 2026 limit.")
r('b2.py',"because road tests count too","because road tests, owner satisfaction, and safety count too")
rc("Brands missing from the list, such as Mitsubishi and Land Rover, did not have enough survey data in this update.","Consumer Reports did not list every brand in this update. Mitsubishi and Land Rover are two that are missing.")
rc("just told you which one is on its way out","may have just told you which one is marked down")
rc("Most of what happened in between was avoidable","Some of what happened in between was avoidable")
r('b2.py','<b class="red">Red</b> is $600 or more.','<b class="red">Red</b> is $600 or more. <b class="blu">Blue</b> is under $200.')
rc("It deserves its own list, and I have one coming.","It has its own list on this page.")
F['a.py']=F['a.py'].replace("State\\'s Number',s=57","State\\'s Number',s=55")
for f,s in F.items(): open(f,'w').write(s)
