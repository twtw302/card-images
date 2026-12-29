exec(open('base.py').read())
sm='<span style="font-size:18px;color:#5b6478">'
# NET
nc={'V':chip('Verizon',NV),'T':chip('T-Mobile',BL),'A':chip('AT&amp;T','#BAC5C6',NV)}
g='1fr 290px 270px'
tile=lambda n,t,c,f='#FAF9F7':f'<div style="flex:1;background:{c};color:{f};border-radius:14px;text-align:center;padding:9px 6px 11px"><b style="font-family:Lora,serif;font-size:42px;line-height:1.05;display:block">{n}</b><span style="font-size:20px;font-weight:700">{t}</span></div>'
rj(J+'NET','rj-rer-network-budget-phone-carrier-'+D,'Which Network Your Budget Phone Carrier Runs On','EVERYDAY MONEY',
H(62,'Which Network Your Budget','Phone Carrier Runs On')+fr('8 cheaper carriers, whose towers they use, and who owns them.')+
f'<div style="display:flex;gap:12px;margin-bottom:12px">{tile(4,"use Verizon",NV)}{tile(2,"use T-Mobile",BL)}{tile(1,"uses AT&amp;T","#BAC5C6",NV)}{tile(1,"uses two",  "#F4EDCA",NV)}</div>'+
cd(hd(g,['Carrier','Runs on','Owned by'])+rows(g,[('',(f'<b style="font-size:26px">{a}</b>',' '.join(nc[z] for z in b_),c)) for a,b_,c in [('Visible','V','Verizon'),('Total Wireless','V','Verizon'),('Straight Talk','V','Verizon'),('Spectrum Mobile','V','Charter'),('Mint Mobile','T','T-Mobile'),('Metro by T-Mobile','T','T-Mobile'),('Cricket Wireless','A','AT&amp;T'),('Consumer Cellular','AT','Private company')]]))+
pn('Before you switch',"<b>Look up your home and your work on that network's coverage map,</b> not the carrier's name.")+
fn("Left off because we couldn't confirm the network on their own sites: Tracfone, Xfinity Mobile, Google Fi, Tello, US Mobile, PureTalk, and Boost Mobile. Sources: each carrier's site; Verizon, T-Mobile, and Charter filings and releases. Checked Dec. 28, 2026."),'.rw{padding:6px 24px}.pn .x{font-size:25px}')
# ENER
e=lambda n,u,a,b_,c,my=0:f'<div style="flex:1;display:grid;grid-template-columns:104px 1fr;column-gap:14px;align-items:center;padding:7px 16px;border-top:1px solid #e5e2dc"><div style="text-align:center"><b style="font-family:Lora,serif;font-size:31px;line-height:1.05;color:{c};display:block">{n}</b><span style="font-size:15px;font-weight:600;color:#5b6478">{u}</span></div><div style="font-size:20px;line-height:1.24;color:#3f4a64">'+(chip('Myth',NV,'#FAF9F7',14).replace('4px 14px','1px 9px')+' ' if my else '')+f'<b style="color:{NV}">{a}</b> {b_}</div></div>'
two=lambda h1,c1,q1,h2,c2_,q2:f'<div style="flex:1;display:flex;gap:16px;min-height:0">'+''.join(f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;font-family:Lora,serif;font-weight:700;font-size:27px;padding:9px 20px">{h_}</div>{"".join(q)}</div>' for h_,c,q in((h1,c1,q1),(h2,c2_,q2)))+'</div>'
rj(J+'ENER','rj-rer-cuts-energy-bill-raises-it-'+D,'What Cuts Your Energy Bill, and What Raises It','EVERYDAY MONEY',
H(64,'What Cuts Your Energy Bill,','and What Raises It')+fr('Six things that help, two that cost you, and four myths.')+
two('Cuts it',BL,[
e('15%','average','Seal leaks and insulate the attic.','Off heating and cooling.',BL),
e('10%','up to','Turn it down 7 to 10 degrees for 8 hours a day.','Off heating and cooling. Heat pumps differ.',BL),
e('$50','a year','A smart thermostat.','About 8% off heating and cooling.',BL),
e('75%','less power','LED bulbs.','They last up to 25 times longer, too.',BL),
e('90%','is heat','Wash clothes in cold.','Most of a washer\'s energy heats the water.',BL),
e('$550','a year','A heat pump water heater.','For a family of 4, vs. a standard electric tank.',BL)],
'Raises it',RD,[
e('$100','up to, a year','Things left plugged in.','They use 5% to 10% of a home\'s energy.',RD),
e('1x','a month, check','A dirty furnace filter.','Change it when it looks dirty.',RD),
e('$220','a year','"Washing by hand is cheaper."','An ENERGY STAR dishwasher costs less.',RD,1),
e('No','faster','"Crank it to heat up quicker."','It just runs longer.',RD,1),
e('No','harm','"Turning LEDs off wears them out."','Turn them off when you leave.',RD,1),
e('No','savings','"The quick cycle saves energy."','It saves time.',RD,1)])+
pn('Do this first','<b>Seal the leaks and insulate the attic.</b> EPA puts the average savings at 15% off heating and cooling.')+
fn("The $220 compares an ENERGY STAR dishwasher with washing by hand. Your savings depend on your home and your weather. Sources: U.S. Department of Energy, Energy Saver; EPA ENERGY STAR. Checked Dec. 28, 2026."),'.pn .x{font-size:24px}.pn{padding:11px 24px 13px}')
# USED
F='''Audi A4 allroad 33.7
Lexus RX 450h+ 35.0
Audi Q4 Sportback e-tron 36.3
Mercedes-Benz G-Class 36.4
Audi Q6 e-tron 36.5
Hyundai Ioniq 5 37.0
Lexus UX 300h 37.5
Lexus RZ 300e 37.7
Kia EV9 37.8
BMW i5 38.1
Lexus LC 500 Convertible 38.4
Audi Q4 e-tron 38.6
Lexus RX 350h 38.7
Toyota Grand Highlander Hybrid 38.9
Volkswagen ID. Buzz 39.0
Tesla Cybertruck 39.1
Lexus ES 300h 39.1
Tesla Model 3 39.5
Kia EV6 39.6
Rivian R1S 39.7
Lexus RZ 450e 39.7
BMW M8 39.8
Subaru Solterra 39.8
Tesla Model Y 39.8
Toyota bZ4X 39.9'''.split('\n')
W='''Cadillac Escalade IQ 134.3
Ford Escape Plug-In Hybrid 127.3
Lincoln Corsair (hybrid) 114.0
Chevrolet Silverado EV 107.5
Dodge Charger 103.1
Mercedes-Benz S-Class (hybrid) 101.6
Dodge Charger (electric) 98.2
Acura ADX 94.0
Jeep Wrangler 92.3
Cadillac Escalade-V ESV 91.3
Subaru Forester (hybrid) 89.5
Jeep Gladiator 87.7
Cadillac Escalade-V 85.8
Jeep Compass 85.4
GMC Hummer EV (SUV) 84.9
Nissan Z 84.1
Land Rover Discovery 83.3
Jeep Grand Cherokee L 81.1
Audi S5 80.9
Ford Mustang (convertible) 80.4
Volvo S90 79.5
Ford Explorer Hybrid 78.1
Cadillac CT4 77.7
Jeep Grand Cherokee 76.5
Chrysler Voyager 76.0'''.split('\n');assert len(F)==len(W)==25
def uc(q,h_,c,t): return f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;font-weight:700;font-size:20px;padding:8px 18px;display:flex;justify-content:space-between"><span>{h_}</span><span>Days</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:28px 1fr 64px;align-items:center;padding:0 18px;border-top:1px solid #eeece7;font-size:19.5px;line-height:1.05;{"background:"+t if i<3 else ""}"><span style="font-size:15px;color:#5b6478;font-weight:600">{i+1}</span><span style="color:{NV};font-weight:500">{l.rsplit(" ",1)[0]}</span><b style="text-align:right;color:{c}">{l.rsplit(" ",1)[1]}</b></div>' for i,l in enumerate(q))+'</div>'
rj(J+'USED','rj-rer-25-fastest-25-slowest-used-cars-'+D,'The 25 Fastest-Selling and 25 Slowest-Selling Used Cars','CARS',
H(60,'The 25 Fastest-Selling and','25 Slowest-Selling Used Cars')+fr('Average days a 1- to 5-year-old car sat before it sold, October 2026.')+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+uc(F,'Fastest to sell',BL,'#e3ecf5')+uc(W,'Slowest to sell',RD,'#fcf2f3')+'</div>'+
pn('Buying one?','<b>The longer a car sits, the more room you may have to bargain.</b> The average used car sells in 59.5 days.')+
fn("Used electric cars sold in 45.6 days, hybrids in 54.5, and gas cars in 61.0. These are national averages for one month. Source: iSeeCars study of more than 1.1 million sales, published Nov. 20, 2026. Checked Dec. 28, 2026."),'.pn{padding:9px 24px 11px;margin-top:11px}.pn .x{font-size:23px}.fr{margin-bottom:9px;font-size:22px}.fn{font-size:14px;margin:8px 4px 5px}')
# CARD
bx=lambda h_,a,b_,t,c,p:f'<div class="cd" style="flex:1 1 0"><div style="background:{c};color:#FAF9F7;font-weight:700;font-size:21px;padding:10px 22px">{h_}</div><div style="padding:14px 22px 18px;font-size:23px;line-height:1.45;color:#3f4a64;flex:1;display:flex;flex-direction:column"><span>Old card: <b style="color:{NV}">{a}</b><br>Other card: <b style="color:{NV}">{b_}</b><br>You owe: <b style="color:{NV}">$3,000</b></span><div style="margin-top:auto"><b style="font-family:Lora,serif;font-size:100px;line-height:1.05;color:{c}">{t}</b><br><span style="font-size:20px">{p}</span><div style="height:20px;border-radius:9px;background:#eef0f5;overflow:hidden;margin-top:10px"><div style="width:{t};height:100%;background:{c}"></div></div></div></div></div>'
rj(J+'CARD','rj-rer-close-oldest-card-hurts-score-'+D,'What Actually Hurts Your Score When You Close Your Oldest Card','CREDIT CARDS',
H(58,'What Actually Hurts','Your Score When You Close','Your Oldest Card')+fr("It isn't the card's age. <b>It's the credit limit you give up.</b>")+
'<div style="flex:1;display:flex;gap:16px;min-height:0">'+bx('Before you close it','$6,000 limit','$4,000 limit','30%',BL,'of your credit used')+bx('After you close it','Closed','$4,000 limit','75%',RD,'of your credit used')+'</div>'+
'<div class="cd fx" style="margin-top:14px">'+rows('200px 1fr',[
('',('<b>Its age</b>','A closed card in good standing can stay on your report for up to 10 years, so you don\'t lose the history right away.')),
('',('<b>If you owe $0</b>','You used 0% before and 0% after. Closing it usually does very little.')),
('b',('<b>If there\'s a fee</b>','Ask to switch to a card with no annual fee. Some issuers let you keep the account history.'))])+'</div>'+
pn('Before you call','<b>Pay your other cards down first.</b> If you\'re about to apply for a mortgage or a car loan, wait until after it closes.')+
fn("How much you owe, which includes the share of your limits you're using, is about 30% of a FICO Score. How long you've had credit is about 15%. Sources: myFICO; Experian; CFPB. Checked Dec. 28, 2026."),'.rw{padding:9px 22px;font-size:22px}.pn .x{font-size:25px}')
# WAL
rj(J+'WAL','rj-rer-8-things-save-before-wallet-stolen-'+D,'8 Things to Save Before Your Wallet Gets Stolen',"DON'T GET TAKEN",
H(66,'8 Things to Save Before','Your Wallet Gets Stolen')+fr('Keep them somewhere you can open <b>without your wallet.</b>')+
cd(rows('42px 330px 1fr',[('',(f'<div class="n">{i}</div>',f'<b style="font-size:25px">{a}</b>',b_)) for i,(a,b_) in enumerate([
('Your list of cards','The bank, the last 4 digits, and the number to call'),
("Your bank's fraud line",'It may not be the number on your card'),
("Your driver's license",'The number and the date it expires'),
('Your health plan','Your member ID and group number'),
('Your car insurance','The policy number and claims line'),
('The small cards','Transit, pharmacy, and store cards'),
('Your credit freeze logins','And any PINs you were given'),
('A spare card at home','So you can buy groceries that week')],1)]))+
'<div class="cd fx" style="margin-top:14px">'+sec("If it's gone, do these in order",'',RD,'#FAF9F7')+rows('42px 1fr',[('',(f'<div class="n" style="background:{RD}">{i}</div>',x)) for i,x in enumerate(['<b>Lock every card in its app,</b> then call to replace them.','<b>Put a fraud alert on your credit at one bureau.</b> It has to tell the other two.','<b>Freeze your credit at all three.</b> You do each one yourself. It costs $0.','<b>File a police report, then replace your license.</b>'],1)])+'</div>'+
fn("Never save full card numbers, security codes, or your Social Security number in a phone note. A fraud alert lasts one year. A freeze stays until you lift it. Sources: FTC; Consumer Financial Protection Bureau. Checked Dec. 28, 2026."),'.rw{padding:6px 22px;font-size:22px}')
# LEASE
g='1fr 195px 205px 205px'
nn=lambda t,s_=33,c='':f'<b class="v {c}" style="font-size:{s_}px">{t}</b>'
rj(J+'LEASE','rj-rer-real-math-leasing-a-car-'+D,'The Real Math on Leasing a Car','CARS',
H(66,'The Real Math on Leasing a Car')+fr('The same $29,500 SUV, three ways, after 3 years.')+
cd(hd(g,['','Lease','Loan','Cash'],20)+rows(g,[
('',('<b>Each month</b>',nn('$399'),nn('$824'),nn('$0'))),
('',('<b>What you paid in all</b>',nn('$17,364'),nn('$32,664'),nn('$29,500'))),
('',('<b>What the car is worth</b>','You hand it back',nn('$19,000'),nn('$19,000'))),
('hi',('<b style="font-size:25px">What it really cost</b>',nn('$17,364',36,'rd'),nn('$13,664',36),nn('$10,500',36))),
('',('<b>Do you own it?</b>','Only if you buy it','<b>Yes</b>','<b>Yes</b>')),
('',('<b>Mile limit</b>','About 12,000 a year','None','None'))]))+
hero('$3,700','more for the lease over three years, even though <b>the payment is less than half.</b>','font-size:70px').replace('margin-bottom:14px','margin:14px 0 0')+
warm('Check this before you turn it in',"<b>Your buyout price was set when you signed.</b> If the car is worth more than that, you can buy it, sell it, and keep what's left after taxes and fees.")+
pn('When a lease makes sense','<b>The maker is paying part of it to move slow cars,</b> or you want a new car every 3 years and accept the cost.')+
fn("An example, not a quote. $3,000 due at signing for both, 36 months, a 7.5% loan, and a car that loses about 36%. The Federal Reserve's average for a 60-month new car loan at banks was 7.54% in Q3 2026. Cash leaves out what the money could have earned. Checked Dec. 28, 2026."),'.rw{padding:8px 22px;font-size:21px}.hd{letter-spacing:0;text-transform:none}.pn{margin-top:12px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 5px}.hero{padding:10px 26px;margin-top:14px!important;margin-bottom:0!important}')
# GROC
G='''Costco -21.4
BJ's -21.0
Lidl -8.5
Aldi -8.3
WinCo -3.3
H-E-B -0.2
Market Basket 1.2
Target 5.9
Wegmans 7.6
King Soopers 7.9
Safeway 8.8
Food 4 Less 9.0
Meijer 9.9
Food Lion 12.5
Hannaford 13.2
Kroger 14.8
Stater Bros. 15.6
Save A Lot 19.3
Publix 20.3
Fiesta 21.7
Ralphs 21.9
Stop & Shop 22.2
Piggly Wiggly 22.6
Harris Teeter 23.5
Trader Joe's 24.6
Albertsons 24.8
Tom Thumb 25.4
Big Y 26.2
Vons 26.6
Mariano's 27.6
Jewel-Osco 29.7
El Rancho 30.1
Shaw's 31.9
Whole Foods 39.7'''.split('\n');assert len(G)==34
def gr(i,l):
    n_,x=l.rsplit(' ',1);x=float(x);c=BL if x<0 else RD
    return f'<div style="flex:1;display:grid;grid-template-columns:30px 168px 1fr 128px;align-items:center;padding:0 16px;border-top:1px solid #eeece7;font-size:20px"><span style="font-size:15px;color:#5b6478;font-weight:600">{i}</span><b style="color:{NV}">{n_.replace("&","&amp;")}</b><div><div style="height:12px;border-radius:6px;background:{"#4E84C4" if x<0 else RD};width:{max(3,abs(x)/40*100):.0f}%"></div></div><b style="text-align:right;color:{c}">{abs(x)}% {"less" if x<0 else "more"}</b></div>'
wm=f'<div style="flex:1;display:flex;justify-content:space-between;align-items:center;padding:0 16px 0 46px;background:#efece7;font-size:20px;font-weight:700;color:{NV}"><span>Walmart</span><span>The baseline</span></div>'
L=[gr(i+1,l) for i,l in enumerate(G)]
rj(J+'GROC','rj-rer-34-grocery-chains-vs-walmart-'+D,'34 Grocery Chains Ranked Against Walmart on Price','THE PRICE DECODE',
H(62,'34 Grocery Chains Ranked','Against Walmart on Price')+
f'<div style="background:{NV};border-radius:14px;padding:10px 26px;display:flex;align-items:center;gap:22px;margin-bottom:12px;color:#FAF9F7"><b style="font-family:Lora,serif;font-size:58px;line-height:1;white-space:nowrap">6 of 34</b><span style="font-size:23px;line-height:1.28">were <b>cheaper than Walmart</b> for the same kind of cart, priced in stores in six metro areas in late summer 2025.</span></div>'+
f'<div style="flex:1;display:flex;gap:14px;min-height:0"><div class="cd" style="flex:1 1 0">{"".join(L[:6])}{wm}{"".join(L[6:17])}</div><div class="cd" style="flex:1 1 0">{"".join(L[17:])}<div style="flex:1;display:flex;align-items:center;padding:0 16px;border-top:1px solid #eeece7;font-size:17px;color:#5b6478">Sam\'s Club wasn\'t part of the study.</div></div></div>'+
warm("Don't forget the fee",'<b>Costco and BJ\'s charge for a membership,</b> and these prices leave that out. Try your own cart at two or three stores near you.')+
fn("Each chain is averaged over the metro areas where it was priced. Sale and loyalty card prices counted. Price only, not quality. Source: Consumer Reports and Strategic Resource Group, February 2026. Checked Dec. 28, 2026."),'')
# SUBS
SB={'Streaming':"Apple TV+|50% off 2 months;Audible|3 months at $0;Disney+|$11 for 3 months;Hallmark+|$2.99 a month;HBO Max|$5 off a month;Hulu|$3.99 for 6 months;Paramount+|50% off 1 year;Peacock|$3 for 3 to 6 months;SiriusXM|$1 to $6 a month;Spotify|2 months at $0;Starz|Discount offered;YouTube Premium|2 months at $0",
'News':"Boston Globe|Discount offered;Consumer Reports|$39 to $29 a year;New York Times|50% off 1 year;The Atlantic|Discount offered;Washington Post|Discount offered;Wall Street Journal|Discount offered",
'Health and fitness':"Fabletics|Discount offered;Noom|3 lower offers;WeightWatchers|Discount offered",
'Home and security':"ADT|$75 to $40 a month;American Home Shield|Discount offered;SimpliSafe|6-month discount",
'Shopping and delivery':"HelloFresh|$165 off 6 weeks;Instacart+|50% off 3 months;Panera Sip Club|Discount offered;Thrive Market|Up to 1 year at $0;Uber One|$3 for 3 months;Walmart+|50% off a year",
'Software and learning':"Adobe Acrobat|50% off;Adobe Creative Cloud|30% to 40% off;Canva|Discount offered;ChatGPT|1 month at $0;Coursera|Discount offered;ExpressVPN|Discount offered;LinkedIn Premium|Discount offered;Quicken|20% to 30% off",
'Internet, TV, and phone':"Cox Cable|Loyalty discount;DirecTV|$50 credit, 12 months;Rise Broadband|Lower rate;Spectrum|50% off;Verizon Wireless|$20 a line, 12 months",
'Everything else':"Ancestry|50% off;ClassPass|Discount, 3 months;Clear|3 months at $0;OnStar|Loyalty discount"}
assert sum(len(x.split(';')) for x in SB.values())==47
def sbl(ks): return '<div style="flex:1;display:flex;flex-direction:column">'+''.join(f'<div style="background:#e9ecf3;color:{NV};font-size:17px;font-weight:700;padding:3px 12px;border-radius:7px;margin-top:4px">{k}</div>'+''.join(f'<div style="flex:1;display:flex;justify-content:space-between;align-items:center;padding:0 12px;border-bottom:1px solid #e5e2dc;font-size:19px;line-height:1.1"><b style="color:{NV}">{a.split("|")[0]}</b><span style="color:{"#5b6478" if "offered" in a else BL};font-weight:{500 if "offered" in a else 700}">{a.split("|")[1]}</span></div>' for a in SB[k].split(';')) for k in ks)+'</div>'
ks=list(SB)
rj(J+'SUBS','rj-rer-47-subscriptions-drop-price-'+D,'47 Subscriptions Readers Say Drop Their Price When You Cancel','THE PRICE DECODE',
H(56,'47 Subscriptions Readers Say Drop','Their Price When You Cancel')+fr('What readers say they were offered. <b>The companies haven\'t confirmed any of it.</b>')+
'<div style="flex:1;display:flex;gap:26px;min-height:0">'+sbl(ks[:4])+sbl(ks[4:])+'</div>'+
pn('What readers did','<b>Start to cancel, say it costs too much, and wait.</b> Several got a better offer after turning down the first one.')+
fn("Offers depend on your account and may have changed. Only start if you're willing to lose the service. Source: a Reddit r/Frugal thread and comments from readers of this page, March and April 2026. Not checked with the companies."),'.fr{font-size:22px;margin-bottom:6px}.pn{padding:10px 24px 12px;margin-top:11px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 5px}')
# AIR
rj(J+'AIR','rj-rer-6-situations-airline-must-refund-'+D,'6 Situations When the Airline Must Refund You','TRAVEL',
H(68,'6 Situations When the','Airline Must Refund You')+fr("Say no to the new flight or the voucher, and it's <b>your money back.</b>")+
cd(rows('42px 1fr',[('',(f'<div class="n">{i}</div>',f'<b class="k" style="font-size:30px">{a}</b><br>{b_}')) for i,(a,b_) in enumerate([
('They cancel your flight','For any reason, even weather.'),
("You'd get there 3 hours late",'On a U.S. flight. It also counts if they move it 3 hours earlier.'),
("You'd get there 6 hours late",'On an international flight. Or they move it 6 hours earlier.'),
('They change your airport','Where you leave from, or where you land.'),
('Your bag shows up late','More than 12 hours after a U.S. flight lands. You get the bag fee back if you report it to the airline.'),
("You paid for something you didn't get",'Like Wi-Fi that didn\'t work, or a seat you picked and lost.')],1)]))+
f'<div style="flex:0 0 auto;display:flex;gap:14px;margin-top:14px"><div class="hero" style="flex:1;margin:0;padding:12px 24px"><div class="a" style="font-size:66px">7</div><div class="w" style="font-size:22px"><b>business days</b><br>if you paid by credit card</div></div><div class="hero" style="flex:1;margin:0;padding:12px 24px"><div class="a" style="font-size:66px">20</div><div class="w" style="font-size:22px"><b>calendar days</b><br>if you paid another way</div></div></div>'+
pn("Don't do this if you want the money",'<b>Take the new flight.</b> Once you fly it, the ticket refund is gone.')+
fn("More connections or a lower class of seat count, too. A flight that only gets a new number isn't treated as canceled right now. Bags on international flights get 15 or 30 hours. This is for flights to, from, or inside the U.S. Source: U.S. Department of Transportation, 14 CFR Part 260. Checked Dec. 28, 2026."),'.rw{padding:7px 22px;font-size:21px}.pn{margin-top:12px}.pn .x{font-size:25px}')
# PRE
g='175px 1fr 1fr'
rj(J+'PRE','rj-rer-tsa-precheck-vs-touchless-id-'+D,'TSA PreCheck vs. PreCheck Touchless ID','TRAVEL',
H(72,'TSA PreCheck vs.','PreCheck Touchless ID')+fr('Already have PreCheck? <b>There\'s a faster line, and it costs nothing extra.</b>')+
cd(hd(g,['','PreCheck','Touchless ID'],20)+rows(g,[
('',('<b>Cost</b>',v('$79.75','for 5 years, new, at IDEMIA',34),v('$0 extra','once you have PreCheck',34,'bl'))),
('',('<b>At the desk</b>','You hand over your ID','<b>A camera checks your face</b>')),
('',('<b>Where</b>','More than 200 U.S. airports','More than 60, at some checkpoints')),
('',('<b>Airlines</b>','Dozens','Alaska, American, Delta, Hawaiian, Southwest, and United')),
('',('<b>Kids</b>','12 and under come with you. 13 to 17 need the PreCheck mark on their own pass','American and Southwest only sign up adults')),
('',('<b>Your ID</b>','Bring it','Bring it. They can still ask'))]))+
'<div class="cd fx" style="margin-top:14px">'+sec('Turn it on in 3 steps','Before you leave for the airport',BL,'#FAF9F7')+rows('42px 1fr',[('',(f'<div class="n" style="background:{BL}">{i}</div>',x)) for i,x in enumerate(['<b>Add your PreCheck number and passport</b> to your airline profile.','<b>Opt in to Touchless ID</b> there. Do it again for each airline you fly.','<b>Check in on the app,</b> and look for the Touchless ID mark on your boarding pass.'],1)])+'</div>'+
pn('Have Global Entry?','<b>You already have PreCheck,</b> so you can turn this on, too.')+
fn("Your PreCheck number is your Known Traveler Number. Enrollment prices vary a little by company. Sources: TSA; IDEMIA; American, Alaska, Delta, Southwest, and United. Checked Dec. 28, 2026."),'.rw{padding:7px 22px;font-size:22px}.hd{letter-spacing:0;text-transform:none}.pn{padding:11px 24px 13px;margin-top:12px}')
# PW
pw=lambda a,b_,t,w,c,k='':(k,(f'<b style="font-size:25px">{a}</b><br><span style="font-size:19px">{b_}</span>',f'<div style="display:flex;align-items:center;gap:12px"><div style="flex:0 0 auto;width:{w}px;height:32px;border-radius:0 7px 7px 0;background:{c};color:#FAF9F7;font-weight:700;font-size:22px;display:flex;align-items:center;padding-left:14px">{t if w>300 else ""}</div>'+(f'<b style="font-size:24px;color:{c}">{t}</b>' if w<=300 else '')+'</div>'))
rj(J+'PW','rj-rer-password-length-more-than-symbols-'+D,'Why Your Password Needs Length More Than Symbols',"DON'T GET TAKEN",
H(68,'Why Your Password Needs','Length More Than Symbols')+fr('How long each one lasts against 10,000 guesses a second.')+
cd(rows('400px 1fr',[
pw('Password123!','The classic','4 seconds',18,RD),
pw('YankeesFan','A favorite team','31 seconds',52,RD),
pw('Y@nk33sFan','Swap in symbols','2 minutes',74,RD,'hi'),
pw('YankeesFan1986','Add a year','4 hours',150,RD),
pw('Y@nk33sFan1986!','All of that','4 months',255,RD),
pw('<span style="font-size:23px;white-space:nowrap">Fabulous-Jimmy-Outrank-Dose</span>','Four random words','Centuries',480,'#3e74b4','b')]))+
'<div class="cd fx" style="margin-top:14px">'+sec('What to do, strongest first','',NV,'#FAF9F7')+rows('42px 1fr',[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(['<b>Use a passkey</b> anywhere it\'s offered. There\'s no password to steal.','<b>Use an app for login codes,</b> not texts. A thief can take over your number.','<b>Let a password manager</b> make a different one for every account.','<b>For the few you memorize,</b> use four or more random words.'],1)])+'</div>'+
fn("Bars use a log scale. Times come from zxcvbn, an open-source tool, and assume a thief has a stolen password file and can guess 10,000 times a second. Faster computers cut every time shown. Don't use these examples. Checked Dec. 28, 2026."),'.rw{padding:8px 22px;font-size:22px}')
# UPG
HV=361000
u=lambda i,a,b_,p,s_='',k='':(k,(f'<b class="v" style="font-size:26px">{i}</b>',f'<b style="font-size:22px">{a}</b><br><span style="font-size:18px">{b_}</span>',f'<div style="text-align:right">'+(f'<b class="v rd" style="font-size:28px">{p}</b><br><span style="font-size:17px">{s_}</span>' if s_ else f'<b style="font-size:20px;color:#5b6478">{p}</b>')+'</div>'))
dl=lambda x:f'${round(HV*x/100,-1):,.0f}'
print([dl(x) for x in(3,2,.5,.9,1.18,2.5,.4)])
rj(J+'UPG','rj-rer-12-upgrades-lose-money-sell-home-'+D,'12 Upgrades That May Not Pay Off When You Sell Your Home','HOME',
H(62,'12 Upgrades That May Not Pay','Off When You Sell Your Home')+fr('Dollar amounts are for a <b>$361,000 home,</b> about the typical U.S. value.')+
cd(rows('38px 1fr 250px',[
u(1,'Stripping out all the personality','Bland and gray everywhere',dl(3),'3% you may miss'),
u(2,'Laminate countertops','Buyers want quartz or granite',dl(2.5),'2.5% less'),
u(3,'Marble floors','Buyers see upkeep','About '+dl(2),'nearly 2% less'),
u(4,'A bedroom turned into an office','You lose a bedroom',dl(1.18),'1.18% less'),
u(5,'A garage turned into a bedroom','A garage adds 0.9%',dl(.9),'the 0.9% you give up'),
u(6,'A bedroom turned into a closet','You lose a bedroom',dl(.5),'0.5% less'),
u(7,'A metal roof','The cost may not come back',dl(.4),'0.4% less'),
u(8,'An all-white kitchen','Charcoal could add this much','$1,373','you may miss'),
u(9,'An in-ground pool','Unless all the neighbors have one','Rarely pays you back'),
u(10,'A media room','One use, and only one','Fewer views and saves'),
u(11,'Home repairs done badly','Uneven tile makes buyers worry','Comes off the offer'),
u(12,'$3,000 designer faucets','Buyers see a $300 faucet','You don\'t get it back')]))+
pn('What does sell','<b>A clean house where everything works.</b> Move-in ready homes sold for 2.9% more than expected.')+
fn("National averages from Zillow's look at which features go with higher or lower sale prices. A feature going with a lower price doesn't prove it caused it. Sources: Zillow, July 2026; Zillow Home Value Index, November 2026. Checked Dec. 28, 2026."),'.rw{padding:1px 22px;line-height:1.13}.pn{padding:9px 24px 11px;margin-top:10px}.pn .x{font-size:23px}.fr{margin-bottom:8px}.fn{font-size:14px;margin:8px 4px 5px}')
# CASH
g='1fr 230px 300px'
rj(J+'CASH','rj-rer-cash-keep-home-card-readers-down-'+D,'How Much Cash to Keep at Home If the Card Readers Go Down','EVERYDAY MONEY',
H(62,'How Much Cash to Keep at Home','If the Card Readers Go Down')+fr('FEMA says to keep <b>a small amount, in small bills.</b> Here\'s a way to size it.')+
cd(hd(g,['What you spend in a month','A day','Keep at home'],19)+rows(g,[('b' if a==3000 else '',(nn(f'${a:,}',37),f'<b class="v" style="font-size:29px;color:#5b6478">${a//30:,}</b>',nn(f'${a//10:,}',46,'bl'))) for a in(1500,3000,4500,6000,9000)])+'<div style="padding:10px 22px;font-size:20px;color:#5b6478;border-top:1px solid #e5e2dc">That\'s about 3 days of everyday spending. It\'s a rule of thumb, not FEMA\'s number.</div>')+
'<div class="cd fx" style="margin-top:14px">'+rows('200px 1fr',[
('',('<b>What to count</b>','Groceries, gas, medicine, and meals out. Skip bills that pay themselves.')),
('',('<b>What to keep</b>','Mostly $20s and smaller. A store may not have change.')),
('',('<b>Where</b>','Somewhere safe that you can reach in the dark.'))])+'</div>'+
pn("Don't overdo it",'<b>A typical homeowners policy covers only about $200 in cash.</b> Bigger emergencies belong in the bank.')+
fn("Sources: FEMA, Ready.gov financial preparedness; New York State Department of Financial Services, homeowners coverage. Checked Dec. 28, 2026."),'.rw{padding:9px 22px;font-size:22px}.hd{letter-spacing:0;text-transform:none}')
# AMEX
g='275px 1fr 1fr'
rj(J+'AMEX','rj-rer-amex-pay-over-time-locked-on-'+D,'Amex Pay Over Time Gets Locked On Starting February 1, 2027','THE ALERT',
H(60,'Amex Pay Over Time Gets','Locked On Starting','February 1, 2027')+fr('For Green, Gold, and Platinum cards that have it. <b>You won\'t be able to turn it off.</b>')+
cd(hd(g,["If yours is off now",'Until then','From February 1'],19)+rows(g,[
('',('<b>The setting</b>','You pick on or off','<b>On, for good</b>')),
('',('<b>New purchases</b>','Due in full each month','They can carry over')),
('',('<b>Your bill</b>','Pay it all','Shows a minimum payment, too')),
('b',('<b>Pay it all on time</b>','<b class="bl">No interest</b>','<b class="bl">No interest</b>')),
('r',('<b>Pay part of it</b>','Not an option','<b class="rd">Interest from the day you bought each thing</b>'))]))+
'<div class="cd fx" style="margin-top:14px">'+sec('Two things to do before February 1','',NV,'#FAF9F7')+rows('42px 1fr',[
('',('<div class="n">1</div>','<b>Open AutoPay and pick Statement Balance.</b> If it\'s on Minimum Payment Due, Amex says it stays there.')),
('',('<div class="n">2</div>','<b>Pay your statement in full before then,</b> so new charges that month don\'t pick up interest.'))])+'</div>'+
pn('Already have it on?','<b>Amex says nothing about how you pay will change.</b>')+
fn("Your Membership Rewards points work the same either way. Source: American Express, Pay Over Time page and terms effective February 1, 2027. Checked Dec. 28, 2026."),'.rw{padding:10px 22px;font-size:22px}.hd{letter-spacing:0;text-transform:none}')
# SAI
T_=[(40,-1500,-1500,7395),(50,-1235,-1235,7395),(60,743,2063,6650),(70,2511,3831,4885),(80,4278,5684,3115),(90,6193,7900,1200),(100,8566,10703,0),(110,11517,14193,0),(120,15150,17970,0),(130,18853,21673,0),(150,25466,28286,0),(175,33733,36553,0),(200,41999,44819,0),(250,58420,61240,0)]
g='1fr 210px 230px 210px'
mm=lambda x:f'{x:,}'.replace('-','&minus;')
rj(J+'SAI','rj-rer-your-student-aid-index-2027-28-'+D,'Your 2027-28 Student Aid Index by Family Income','COLLEGE',
H(68,'Your 2027-28 Student Aid','Index by Family Income')+fr("It's the FAFSA number colleges use. <b>Cost minus this number is the aid you can ask for.</b>")+
cd(hd(g,["Parents' 2025 income",'Your number, no savings','With $50,000 saved','Pell, no savings'],17)+rows(g,[('b' if i<2 else '',(nn(f'${a},000',27),nn(mm(s_),29),f'<span style="font-size:24px">{mm(t)}</span>',f'<b class="bl" style="font-size:24px">${p_:,}</b>' if p_ else '<span style="color:#5b6478">None</span>')) for i,(a,s_,t,p_) in enumerate(T_)]))+
pn("What doesn't count",'<b>The home you live in, and your 401(k) or IRA.</b> $50,000 in savings adds $2,820 at most.')+
fn("Married parents who both work, two kids, one in college, wages only, standard deduction, $2,700 in child tax credits, and a student with no income or savings. Pell uses the 2026-27 maximum of $7,395, since the 2027-28 amount isn't set. My math from Federal Student Aid's 2027-28 guide and the June 2, 2026 Federal Register tables. Checked Dec. 28, 2026."),'.rw{padding:2px 22px}.hd{letter-spacing:0;text-transform:none;line-height:1.2;align-items:end}.fr{font-size:22px;margin-bottom:10px}.pn{padding:11px 24px 13px;margin-top:12px}.pn .x{font-size:25px}.fn{font-size:14px;margin:8px 4px 5px}')
# BUR
g='1fr 250px 210px'
rj(J+'BUR','rj-rer-fourth-credit-bureau-freeze-'+D,'The Fourth Credit Bureau Most Freeze Advice Leaves Out',"DON'T GET TAKEN",
H(62,'The Fourth Credit Bureau','Most Freeze Advice Leaves Out')+fr("It's called <b>Innovis,</b> and it keeps your name, address, Social Security number, and account history.")+
cd(hd(g,['Bureau','Your report','A freeze'],20)+rows(g,[
*[('',(f'<b class="k" style="font-size:29px">{b_}</b>','$0, every week','<b>$0</b>')) for b_ in('Equifax','Experian','TransUnion')],
('r',('<b class="k rd" style="font-size:32px;color:#A51C30">Innovis</b>','<b>$0, when you ask</b>','<b>$0</b>'))]))+
'<div class="cd fx" style="margin-top:14px">'+sec('Do it in this order','',NV,'#FAF9F7')+rows('42px 1fr',[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(['<b>Freeze Equifax, Experian, and TransUnion.</b> Most lenders check these.','<b>Then freeze Innovis.</b> It mails you a 10-digit PIN. Keep it.','<b>Ask Innovis for your report,</b> and look for accounts you don\'t know.','<b>Stop the preapproved card offers</b> with one opt-out, good for 5 years.'],1)])+'</div>'+
warm('Two more files to check','<b>ChexSystems</b> covers checking accounts. <b>NCTUE</b> covers phone and utility accounts. Both will freeze your file if you ask.')+
pn('Will it hurt your score?','<b>No.</b> Neither does checking your own report. Lift the freeze when you apply for credit.')+
fn("Sources: CFPB list of consumer reporting companies; Innovis; FTC pages on freezes, credit reports, and prescreened offers. Checked Dec. 28, 2026."),'.rw{padding:8px 22px;font-size:22px}.hd{letter-spacing:0;text-transform:none}.pn{padding:11px 24px 13px;margin-top:12px}')
# WARR (new)
WG=[('Engine and transmission, 10 years or 100,000 miles','Everything else, 5 years or 60,000 miles',['Genesis','Hyundai','Kia','Mitsubishi','Ram*'],BL),
('Battery and motor, 8 years','Everything else, 4 years or 50,000 miles',['Lucid','Polestar','Rivian*','Tesla'],BL),
('Engine and transmission, 6 years or 70,000 miles','Everything else, 4 years or 50,000 miles',['Acura','Cadillac','Infiniti*','Lexus','Lincoln'],NV),
('Engine and transmission, 5 years or 60,000 miles','Everything else, 3 years or 36,000 miles',['Buick','Chevrolet','Chrysler','Dodge','Ford','GMC','Honda','Jeep','Mazda','Nissan','Subaru','Toyota'],NV),
('Almost everything, 4 years or 50,000 miles','',['Alfa Romeo','Audi','BMW','Land Rover','Mercedes-Benz','Mini','Porsche','Volkswagen','Volvo'],RD)]
assert sum(len(x[2]) for x in WG)==35
def wg(t,n_,q,c):
    k=4 if len(q)==4 else 5
    return f'<div style="background:{c};color:#FAF9F7;padding:7px 20px 8px;flex:0 0 auto"><div style="font-weight:700;font-size:23px;line-height:1.2">{t}</div>'+(f'<div style="font-size:18px;font-weight:500;opacity:.95;line-height:1.25">{n_}</div>' if n_ else '')+'</div>'+''.join('<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);align-items:center;padding:3px 20px;border-top:1px solid #e5e2dc">'+''.join(f'<b style="color:{NV};font-size:22px;white-space:nowrap;letter-spacing:-0.3px">{a}</b>' for a in q[i:i+5])+'</div>' for i in range(0,len(q),5))
rj(JS+'WARR','rj-slt-new-car-warranty-35-brands-'+D,'How Long Your New-Car Warranty Lasts at 35 Brands','CARS',
H(64,'How Long Your New-Car','Warranty Lasts at 35 Brands')+fr('Find your brand. Coverage ends at the years or the miles, <b>whichever comes first.</b>')+
cd(''.join(wg(*w) for w in WG))+
pn('Buying it used?','<b>At Hyundai, Kia, Genesis, and Mitsubishi, the second owner gets 5 years or 60,000 miles,</b> not 10 years. The clock starts the day the car was first sold.')+
fn("*Different on everything else: Ram gets 3 years or 36,000 miles, Infiniti 4 years or 60,000 miles, and Rivian's Quad models 5 years or 60,000 miles. The 10-year coverage is for the first owner, at Ram too. Battery miles vary. Some trims, diesels, and electric models have longer coverage. A dealer can't void your warranty just because another shop changed your oil. Sources: each brand's warranty booklet or site, 2026 models; Cars.com, Jan. 2026; FTC. Checked Dec. 28, 2026."),'.fr{font-size:22px}.pn .x{font-size:23px}.pn{padding:11px 24px 13px;margin-top:12px}.fn{font-size:14px;margin:8px 4px 5px}')
json.dump(OUT,open('out_rj.json','w'),indent=1)
