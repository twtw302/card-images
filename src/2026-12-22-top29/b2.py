# 23 loans
def ln(i,a,b,c=''): return row('50px 1fr 180px',[f'<div class="lo" style="font-size:36px;color:#A51C30">{i}</div>',f'<div><div class="lo" style="font-size:25.5px;line-height:1.15">{a}</div>{b}</div>',f'<div class="lo" style="font-size:27px;text-align:right;line-height:1.05;color:#3e74b4">{c}</div>'],None)
rj('8-ways-student-loan-forgiven','8 Ways a Federal Student Loan Can Be Forgiven or Discharged','.gr{font-size:20.5px;line-height:1.25;padding-top:7.5px!important;padding-bottom:7.5px!important}.gr.sec{font-size:15px;padding-top:0!important;padding-bottom:0!important}.gt{margin-bottom:9px}',
pill('Everyday money')+H('8 Ways a Federal Student Loan','Can Be Forgiven or Discharged',s=58)
+gt(sec('After years of payments or service',30),ln(1,'Public service job','Full time for a government or qualifying nonprofit','120 payments'),ln(2,'Income-driven repayment','What is left at the end. Taxable again as of 2026','20 to 30 years'),ln(3,'Teaching at a low-income school','5 complete school years in a row','Up to $17,500'),
sec('When something happens',30),ln(4,'Total and permanent disability','Shown by the VA, Social Security, or a medical professional'),ln(5,'Death','Includes a Parent PLUS loan if the parent or the student dies'),ln(6,'Your school closed','While you were enrolled, or within 180 days after you withdrew'),ln(7,'Your school misled you','Called borrower defense to repayment'),ln(8,'You should not have been approved','The school falsely certified you, or someone forged your name'))
+pay('What changed in 2026','The SAVE plan is gone. The new plan, <b>RAP</b>, forgives after 30 years. If you were on SAVE, check which plan you are in now.')
+tk('Never pay for this','Every application is on StudentAid.gov at no charge. Private student loans qualify for none of these.')
+sr('Federal Student Aid and its servicers, checked Dec. 22, 2026. Eligibility depends on loan type and dates. Some discharges can be reviewed or reversed.'))
# 24 CR
K='Subaru 82;BMW 82;Genesis 80;Honda 78;Tesla 78;Porsche 76;Lexus 76;Acura 75;Cadillac 74;Kia 73;Toyota 73;Mazda 72;Buick 72;Nissan 72;Ford 71;Mini 71;Volvo 70;Rivian 69;Lincoln 69;Hyundai 68;Volkswagen 68;Lucid 67;Mitsubishi 64;Audi 64;Chevrolet 64;Mercedes-Benz 60;GMC 60;Alfa Romeo 57;Land Rover 53;Jeep 52'.split(';')
K=[(x.rsplit(' ',1)[0],int(x.rsplit(' ',1)[1])) for x in K]; assert len(K)==30 and [k[1] for k in K]==sorted([k[1] for k in K],reverse=True)
kr=lambda i: row('46px 190px 1fr 50px',[f'<div class="lo" style="font-size:23px">{i}</div>',nm(K[i-1][0]),f'<div style="height:15px;background:#eef0f5;border-radius:4px"><i style="display:block;height:100%;border-radius:4px;width:{K[i-1][1]}%;background:{"#3e74b4" if i<=5 else "#A51C30" if i>=26 else "#8a94ad"}"></i></div>',n(str(K[i-1][1]),'blu' if i<=5 else 'red' if i>=26 else '')],43.6)
rj('30-car-brands-consumer-reports-2027','30 Car Brands Ranked by Consumer Reports for 2027','.gr{font-size:23px;column-gap:8px;padding:0 14px}.num{font-size:28px}',
pill('Cars')+H('30 Car Brands Ranked by','Consumer Reports for 2027',s=65)+fr('Average score of the models it tested, out of 100. Released December 3.')
+'<div class="c2">'+gt(*[kr(i) for i in range(1,16)])+gt(*[kr(i) for i in range(16,31)])+'</div>'
+pay('Best brand is not the same as most reliable','<b>Honda</b> ranked first for new-car reliability and <b>Toyota</b> second. Toyota is 11th here because road tests, owner satisfaction, and safety count too.')
+tk('How to use this','Narrow the brand, then check the exact model and year.')
+sr('Consumer Reports 2027 brand report card. Scores combine road tests, predicted reliability, owner satisfaction, and safety. Tied scores are ranked by CR using unrounded numbers.'))
# 25 doc fees
Dd='''Alabama 516 0;Alaska 156 0;Arizona 583 0;Arkansas 107 129;California 66 85;Colorado 521 0;Connecticut 719 0;Delaware 596 0;Florida 900 0;Georgia 684 0;Hawaii 462 0;Idaho 346 0;Illinois 333 378;Indiana 207 262;Iowa 129 180;Kansas 432 0;Kentucky 505 0;Louisiana 264 436;Maine 507 0;Maryland 386 800;Massachusetts 490 0;Michigan 248 280;Minnesota 290 350;Mississippi 315 425;Missouri 428 621;Montana 265 0;Nebraska 212 0;Nevada 545 0;New Hampshire 558 0;New Jersey 687 0;New Mexico 168 0;New York 137 175;North Carolina 738 0;North Dakota 230 0;Ohio 347 398;Oklahoma 527 0;Oregon 151 250;Pennsylvania 394 490;Rhode Island 330 400;South Carolina 327 0;South Dakota 232 0;Tennessee 628 0;Texas 175 225;Utah 378 0;Vermont 475 0;Virginia 788 0;Washington 177 200;West Virginia 430 575;Wisconsin 363 0;Wyoming 430 0'''
Dd=[(x.rsplit(' ',2)[0],int(x.split()[-2]),int(x.split()[-1])) for x in Dd.split(';')]; assert len(Dd)==50; caps=sum(d[2]>0 for d in Dd); print('caps',caps)
C='1fr 92px 92px'
dr=lambda d: row(C,[nm(d[0]),n(f'${d[1]}','red' if d[1]>=600 else 'blu' if d[1]<200 else ''),n(f'${d[2]}' if d[2] else '<span style="color:#5b6478;font-weight:500">none</span>')],29)
hh=row(C,['State',n('Average'),n('Cap')],32,'hd')
rj('dealer-doc-fees-50-states','The Average Dealer Doc Fee in All 50 States, and Who Caps It','.gr{font-size:22px}.num{font-size:22px}',
pill('Cars')+H('The Average Dealer Doc Fee in','All 50 States, and Who Caps It',s=57)+fr('A charge for paperwork, set by the dealer. <b class="red">Red</b> is $600 or more. <b class="blu">Blue</b> is under $200.')
+'<div class="c2">'+gt(hh,*[dr(d) for d in Dd[:25]])+gt(hh,*[dr(d) for d in Dd[25:]])+'</div>'
+pay('The number to ask for',f'The <b>out-the-door price</b>, in writing. The fee rarely comes off, but the price of the car can come down by the same amount.')
+sr(f'CarEdge, State of Dealer Fees, quotes collected July 2025 to December 2026. {caps} states had a cap in its data. Some caps change every year, and small states have few dealers in the sample.'))
# 26 contractor
G=[('Before you meet',['State or local license, looked up yourself','Liability insurance, confirmed with the insurer','Workers\' comp, if they have employees','Complaints at the state board and BBB','3 references from similar jobs']),('In the written contract',['Every task, not just "kitchen remodel"','Materials by brand and grade','Start and finish dates','How changes get priced and approved','Who pulls the permits','Warranty on the work and on materials','How disputes get settled','How either side can cancel']),('When you pay',['Payments tied to finished work','A lien waiver with every payment','The last payment after the final walkthrough']),('Before work starts',['The names of all subcontractors','Who hauls away the debris'])]
assert sum(len(g[1]) for g in G)==18
k=0
def gp(t,l):
    global k; o=f'<div class="gp"><div class="gh">{t}</div>'
    for x in l: k+=1; o+=f'<div class="ci"><b class="lo">{k}</b><span>{x}</span></div>'
    return o+'</div>'
g=[gp(*x) for x in G]
rj('18-checks-contractor-quote','18 Things to Check Before You Sign a Contractor Quote','.gp{background:#fff;border:1px solid var(--hairline);border-radius:14px;overflow:hidden;margin-bottom:13px;padding-bottom:9px;box-shadow:0 8px 20px rgba(41,51,82,.06)}.gh{background:#293352;color:#fff;font-size:18px;font-weight:700;letter-spacing:.8px;padding:10px 18px;margin-bottom:7px}.ci{display:grid;grid-template-columns:44px 1fr;padding:5.8px 18px;font-size:22px;line-height:1.24;color:#3f4a64;align-items:baseline}.ci .lo{color:#A51C30;font-size:25px}',
pill('Home')+H('18 Things to Check Before You','Sign a Contractor Quote',s=60)+fr('Go through all 18 before any money changes hands.')
+f'<div class="c2" style="align-items:start"><div>{g[0]}{g[2]}</div><div>{g[1]}{g[3]}</div></div>'
+pay('The one people miss is number 15','Pay in full and you can still get a lien if a subcontractor was not paid. Get a waiver from the contractor and from each subcontractor.')
+tk('Signed at your kitchen table?','Federal law gives you <b>3 business days</b> to cancel most sales over $25 made at your home. Emergency repairs you asked for are different.')
+sr('Federal Trade Commission, home improvement scams and the Cooling-Off Rule (16 CFR 429). Licensing, deposit limits, and lien rules vary by state.'))
# 27 IIHS
I=[('Mazda',9,'3 hatchback, 3 sedan, CX-30, CX-5, CX-50, CX-70, CX-70 PHEV, CX-90, CX-90 PHEV'),('Audi',7,'A5, A6, A6 Sportback e-tron, Q5, Q5 Sportback, Q6 e-tron, Q6 Sportback e-tron'),('Hyundai',7,'Ioniq 5, Ioniq 9, Kona, Palisade, Santa Fe, Sonata, Tucson'),('Genesis',5,'G80, GV60, GV70, Electrified GV70, GV80'),('Kia',5,'EV9, K4 sedan, Sorento, Sportage, Telluride'),('Subaru',5,'Ascent, <b>Crosstrek</b>, Crosstrek Hybrid, Forester, Outback'),('BMW',4,'<b>iX3</b>, X1, X3, X5'),('Nissan',3,'Murano, Pathfinder, Sentra'),('Ford',2,'<b>Explorer, Mustang Mach-E</b>'),('Honda',2,'HR-V, Passport'),('Infiniti',2,'QX60, <b>QX65</b>'),('Tesla',2,'Cybertruck, Model Y'),('Toyota',2,'Camry, Prius'),('Lexus',1,'NX'),('Lincoln',1,'<b>Nautilus</b>'),('Mercedes-Benz',1,'<b>GLE-Class</b>'),('Rivian',1,'R1S'),('Volkswagen',1,'<b>Atlas</b>'),('Volvo',1,'EX90')]
assert sum(x[1] for x in I)==61
rj('61-vehicles-iihs-top-award','The 61 Vehicles With IIHS\'s Top Safety Award for 2026','.gr{font-size:20.5px;line-height:1.2}.gr b{color:#3e74b4}.gt{margin-bottom:9px}',
pill('Cars')+H('The 61 Vehicles With IIHS\'s','Top Safety Award for 2026',s=61)+fr('Final list for the year. <b class="blu">Blue</b> was added December 17.')
+gt(*[row('188px 48px 1fr',[nm(a,'' ) .replace('class="nm "','class="nm" style="font-size:22.5px"'),f'<div class="lo" style="font-size:28px;color:#A51C30">{b}</div>',c],52 if b>=7 and len(c)>60 else 36) for a,b,c in I])
+pay('Before you shop used or new','Check the <b>model year and build date</b>. The Crosstrek counts only if built after November 2026, and the QX65 after July 2026.')
+sr('Insurance Institute for Highway Safety, 2026 TOP SAFETY PICK+ winners, as of Dec. 17, 2026. Not every vehicle is tested. No Chevrolet, GMC, Jeep, Ram, or Dodge is on this list.'))
# 28 rental
rj('6-ways-pay-less-rental-car','6 Ways to Pay Less for a Rental Car','.gr{font-size:23px;line-height:1.3;padding-top:14px!important;padding-bottom:14px!important}',
pill('Travel')+H('6 Ways to Pay Less','for a Rental Car',s=72)+fr('The price on the search page is rarely the price at the counter.')
+gt(step(1,'Price a branch in town','Airport locations add fees that a branch a short ride away often does not. Count the ride both ways.'),step(2,'Book pay-later, then check again','You can usually cancel without a fee. If the price drops, book the new one, then cancel the old one.'),step(3,'Try your memberships','Costco Travel, AAA, AARP, and USAA. Compare the total with taxes, not the daily rate.'),step(4,'Price a full week','Seven days can cost less than five. Ask what happens if you bring it back early.'),step(5,'Know your coverage first','Many credit cards cover damage to the car if you decline the counter waiver. Read yours before the trip.'),step(6,'Fill the tank yourself','The refueling charge is usually well above the price at the pump. Save the receipt.'))
+pay('What a card usually does not cover','Injuries, or damage to <b>someone else\'s car</b>. Check your own auto policy before you say no to everything.')
+tk('Two minutes in the parking lot','Walk around the car with your phone and record every side, the wheels, the roof, and the fuel gauge. Do it again when you return it.')
+sr('Rates, fees, and card coverage vary by company, location, and issuer. Read the rental agreement and your card\'s guide to benefits.'))
# 29 sales tax
Q='''Louisiana 5 10.13;Tennessee 7 9.61;Washington 6.5 9.57;Arkansas 6.5 9.48;Alabama 4 9.46;Oklahoma 4.5 9.06;California 7.25 9.03;Illinois 6.25 8.98;Kansas 6.5 8.71;New York 4 8.54;Arizona 5.6 8.54;Missouri 4.225 8.44;Nevada 6.85 8.24;Texas 6.25 8.20;Minnesota 6.875 8.14;Colorado 2.9 7.89;New Mexico 4.875 7.68;Georgia 4 7.56;South Carolina 6 7.49;Utah 6.1 7.42;Ohio 5.75 7.29;North Carolina 4.75 7.10;North Dakota 5 7.09;Mississippi 7 7.06;Indiana 7 7;Rhode Island 7 7;Nebraska 5.5 6.98;Florida 6 6.98;Iowa 6 6.94;New Jersey 6.625 6.60;West Virginia 6 6.60;Vermont 6 6.43;Connecticut 6.35 6.35;Pennsylvania 6 6.34;Massachusetts 6.25 6.25;South Dakota 4.2 6.11;Idaho 6 6.03;Kentucky 6 6;Maryland 6 6;Michigan 6 6;Virginia 5.3 5.77;Wisconsin 5 5.72;Maine 5.5 5.5;Wyoming 4 5.39;Hawaii 4 4.5;Alaska 0 1.82;Delaware 0 0;Montana 0 0;New Hampshire 0 0;Oregon 0 0'''
Q=[(x.rsplit(' ',2)[0],float(x.split()[-2]),float(x.split()[-1])) for x in Q.split(';')]; assert len(Q)==50
print('local>state',[q[0] for q in Q if q[2]-q[1]>q[1]])
rk=lambda i: 1+sum(q[2]>Q[i][2]+1e-9 for q in Q)
RK={'Arizona':11,'Florida':28,'West Virginia':31}
C='38px 1fr 82px 96px'
sr_=lambda i: row(C,[f'<div style="font-size:16px;font-weight:600">{RK.get(Q[i][0],rk(i))}</div>',nm(Q[i][0]),n(f'{Q[i][2]:.2f}%'),n(f'${Q[i][2]*10:.2f}' ,'red' if Q[i][2]>9 else 'blu' if Q[i][2]==0 else '')],28.8)
hh=row(C,['#','State',n('Rate'),n('On $1,000')],32,'hd')
rj('sales-tax-all-50-states','What You Really Pay in Sales Tax, Ranked for All 50 States','.gr{font-size:21.5px;column-gap:8px;padding:0 13px}.num{font-size:21px}.gr.hd div{letter-spacing:.4px}',
pill('Everyday money')+H('What You Really Pay in Sales','Tax, Ranked for All 50 States',s=58)+fr('State rate plus the average local tax, and the tax on a $1,000 purchase.')
+'<div class="c2">'+gt(hh,*[sr_(i) for i in range(25)])+gt(hh,*[sr_(i) for i in range(25,50)])+'</div>'
+pay('Before a big purchase','The rate can change at a county line. Look up the <b>delivery address</b>, since that usually sets the tax on something shipped to you.')
+sr('Tax Foundation, State and Local Sales Tax Rates, Midyear 2026, as of July 1, 2026. Local rates are averages weighted by population. States differ on taxing groceries, clothing, and vehicles.'))
