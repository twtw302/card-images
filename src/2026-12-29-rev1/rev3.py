src=open('rev.py').read(); exec(src[:src.index('# 2 LOOP')])
o=open('../2026-12-28-picks/rj.py').read()
seg=lambda a,b:o[o.index(a):o.index(b)]
nn=lambda t,s_=33,c='':f'<b class="v {c}" style="font-size:{s_}px">{t}</b>'
num=lambda i:f'<div class="n">{i}</div>'
# WARR
s=seg('# WARR (new)','json.dump(OUT')
for a,b in [("'Everything else, 5 years or 60,000 miles'","'Basic coverage, 5 years or 60,000 miles (Ram, 3 years or 36,000)'"),("('Battery and motor, 8 years','Everything else, 4 years or 50,000 miles'","('Battery and motor, 8 years','Basic coverage, 4 years or 50,000 miles'"),
("miles','Everything else, 4 years or 50,000 miles',['Acura'","miles','Basic coverage, 4 years or 50,000 miles (Infiniti, 4 years or 60,000)',['Acura'"),("'Everything else, 3 years or 36,000 miles'","'Basic coverage, 3 years or 36,000 miles'"),("'Almost everything, 4 years or 50,000 miles',''","'Basic coverage and engine, 4 years or 50,000 miles',''"),
("'Ram*'","'Ram (2026)'"),("'Rivian*'","'Rivian'"),("'Infiniti*'","'Infiniti'"),
("not 10 years. The clock starts the day the car was first sold.","not 10 years. Buy one at 4 years and 52,000 miles, and you get at most a year or 8,000 miles."),
("*Different on everything else: Ram gets 3 years or 36,000 miles, Infiniti 4 years or 60,000 miles, and Rivian's Quad models 5 years or 60,000 miles. The 10-year coverage is for the first owner, at Ram too.","The clock starts the day the car was first sold or leased. Basic coverage is for defects, not tires, brakes, or upkeep. The 10-year coverage is for the first owner. Ram's is for 2026 models only. Its 2027 trucks go back to 5 years or 60,000 miles. A certified used car can come with more."),('Checked Dec. 28','Checked Dec. 29')]:
    assert a in s,a; s=s.replace(a,b)
exec(s)
# NET
grpn=lambda n,c,f,q,sub:f'<div class="cd" style="flex:{1.0+.55*(len(q)>2)} 1 0;margin-bottom:14px"><div style="background:{c};color:{f};padding:9px 24px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-family:Lora,serif;font-size:36px">{n}</b><span style="font-size:20px;font-weight:600">{sub}</span></div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;align-items:center;padding:6px 24px">'+''.join(f'<b style="font-size:30px;color:{NV}">{x}</b>' for x in q)+'</div></div>'
rj(J+'NET','rj-rer-network-budget-phone-carrier-'+D,'Which Network Your Budget Phone Carrier Runs On','EVERYDAY MONEY',
H(62,'Which Network Your Budget','Phone Carrier Runs On')+fr('The main cell network behind 7 lower-cost brands.')+
grpn('Verizon',NV,'#FAF9F7',['Visible','Total Wireless','Straight Talk','Spectrum Mobile'],'4 of the 7')+grpn('T-Mobile',BL,'#FAF9F7',['Mint Mobile','Metro by T-Mobile'],'2 of the 7')+grpn('AT&amp;T','#BAC5C6',NV,['Cricket Wireless'],'1 of the 7')+
warm('Same network, different plan','Two plans on the same towers can differ in <b>roaming, hotspot data, and how fast they are when the network is busy.</b>')+
pn('Before you switch',"<b>Check that network's coverage map</b> for your home, your job, and the drive between them.")+
fn("Spectrum Mobile also uses Wi-Fi. We left off brands whose network we couldn't confirm on their own sites, or that use more than one. Sources: each carrier's site; Verizon and Charter filings and releases. Checked Dec. 29, 2026."),'.pn .x{font-size:25px}')
# ENER
er=lambda k,a,b_:('',(LF(k,40,BL),f'<b style="font-size:24px;color:{NV}">{a}</b><br><span style="font-size:21px;line-height:1.25">{b_}</span>'))
rj(J+'ENER','rj-rer-what-lowers-your-energy-bill-'+D,'What Can Actually Lower Your Energy Bill?','EVERYDAY MONEY',
H(66,'What Can Actually Lower','Your Energy Bill?')+fr('Start with what you already own.')+
cd(sec('Costs little or nothing','',BL,'#FAF9F7')+rows('150px 1fr',[
er('90%','Wash clothes in cold water','About 90% of the energy a washer uses goes to heating the water.'),
er('10%','Turn the heat down 7 to 10 degrees for 8 hours a day','Up to 10% a year off your heating bill. Many heat pumps do better left alone in winter.'),
er('Monthly','Check the furnace filter','Change it when it looks dirty.').__class__(er('Monthly','Check the furnace filter','Change it when it looks dirty.')),
er('Full','Run the dishwasher full','Skip the heated dry when you can.')])+
sec('Worth doing over time','',NV,'#FAF9F7')+rows('150px 1fr',[
er('90%','Swap old bulbs for LEDs','They use up to 90% less energy than incandescent bulbs.'),
er('15%','Seal air leaks and add insulation','EPA\'s average for heating and cooling costs, in attics, crawl spaces, and basements.')])).replace('font-size:40px','font-size:38px').replace('>Monthly<','><span style="font-size:29px">Monthly</span><')+
f'<div class="hero" style="padding:14px 26px;gap:24px;margin:14px 0 0"><div style="text-align:center">{LF("$550",74,BL)}<div style="font-size:19px;font-weight:600;color:#5b6478">a year</div></div><div class="w" style="font-size:24px"><b>If your electric water heater is dying,</b> price a heat pump one. That\'s the savings for a family of four going from a standard electric tank.</div></div>'+
pn('Don\'t add these up','<b>They overlap, and your house is different.</b> Pick the one that fits what you own.')+
fn("Estimates, not promises. They depend on your home, your fuel, your prices, and how you use things. Check installation costs and rebates first. Sources: U.S. Department of Energy, Energy Saver; EPA ENERGY STAR. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px}.pn{padding:11px 24px 13px;margin-top:12px}')
# USED
s=seg('# USED','# CARD')
for a,b in [("'<b>The longer a car sits, the more room you may have to bargain.</b> The average used car sells in 59.5 days.'","'<b>Look up the listing date and price history for that car.</b> The average used car sells in 59.5 days, so one that\\'s sat longer may leave you room to bargain.'"),("'Mercedes-Benz S-Class (hybrid) 101.6","'Mercedes S-Class (hybrid) 101.6"),("Mercedes-Benz S-Class (hybrid)","Mercedes S-Class (hybrid)"),('Checked Dec. 28','Checked Dec. 29'),("national averages for one month.","national averages for one month, not a price or a promise for any one car.")]:
    if a in s: s=s.replace(a,b)
exec(s)
# CARD
s=seg('# CARD','# WAL')
for a,b in [("It isn't the card's age. <b>It's the credit limit you give up.</b>","It's usually <b>the credit limit you give up,</b> not the card's age."),
("Old card: <b style=\"color:{NV}\">{a}</b><br>Other card: <b style=\"color:{NV}\">{b_}</b><br>You owe: <b style=\"color:{NV}\">$3,000</b>","Old card: <b style=\"color:{NV}\">{a}</b><br>Other card: <b style=\"color:{NV}\">{b_}</b>"),
("bx('Before you close it','$6,000 limit','$4,000 limit'","bx('Before you close it','$6,000 limit, $0 owed','$4,000 limit, $3,000 owed'"),("bx('After you close it','Closed','$4,000 limit'","bx('After you close it','Closed','$4,000 limit, $3,000 owed'"),
("'of your credit used')+bx","'used. $3,000 of $10,000')+bx"),("RD,'of your credit used')","RD,'used. $3,000 of $4,000')"),
("so you don\\'t lose the history right away.","and FICO can keep counting its age."),("You used 0% before and 0% after. Closing it usually does very little.","You used 0% before and 0% after, so this part doesn\\'t change."),
("How much you owe, which includes the share of your limits you're using, is about 30% of a FICO Score. How long you've had credit is about 15%.","You didn't borrow another dollar in this example. How much a score moves depends on the rest of your report."),('Checked Dec. 28','Checked Dec. 29')]:
    assert a in s,a; s=s.replace(a,b)
exec(s)
# WAL
W=[('Your list of cards','The bank and the last 4 digits'),('The number to report each one','From the bank\'s own site or the back of the card'),('Your driver\'s license','The number and the date it expires'),('Your health plan','Your member ID and group number'),('Your car insurance','The policy number'),('The small cards','Transit, pharmacy, and store cards'),('A way into your credit bureau accounts','So you can freeze your credit'),('A backup card at home','So you can still buy groceries')]
rj(J+'WAL','rj-rer-8-things-save-before-wallet-stolen-'+D,'8 Things to Save Before Your Wallet Gets Stolen',"DON'T GET TAKEN",
H(64,'8 Things to Save Before','Your Wallet Gets Stolen')+
f'<div class="cd fx" style="margin-bottom:14px"><div style="background:{RD};color:#FAF9F7;padding:11px 24px;font-family:Lora,serif;font-weight:700;font-size:29px">Already gone? Report every card right now</div><div style="padding:12px 24px 14px;font-size:23px;line-height:1.3;color:#3f4a64"><b style="color:{NV}">Call the bank, debit card first.</b> Tell them within 2 business days and the most you can lose on a debit card is $50. Locking a card in the app helps, but it may not tell the bank it was stolen.</div></div>'+
cd(sec('Save these today','Where you can get to them without your wallet or phone',NV,'#FAF9F7')+rows('42px 390px 1fr',[('',(num(i),f'<b style="font-size:23px;color:{NV};line-height:1.15">{a}</b>',f'<span style="font-size:21px;line-height:1.22">{b}</span>')) for i,(a,b) in enumerate(W,1)]))+
pn('After you\'ve called','<b>Freeze your credit at all three bureaus.</b> It costs nothing. Then ask your state about a new license.')+
fn("Don't save full card numbers, PINs, security codes, or your Social Security number on this list. Keep it in a password manager or a locked drawer. After 2 business days, you could lose up to $500 on a debit card, or more if you wait past 60 days after your statement. Sources: FTC; Consumer Financial Protection Bureau; Regulation E. Checked Dec. 29, 2026."),FNC+'.rw{padding:6px 22px}.pn{padding:11px 24px 13px;margin-top:12px}')
# LEASE
s=seg('# LEASE','# GROC')
for a,b in [("$17,364","$16,965"),("$32,664","$32,675"),("$13,664","$13,675"),("hero('$3,700'","hero('$3,290'"),
("('',('<b>Each month</b>',nn('$399'),nn('$824'),nn('$0'))),","('',('<b>The day you sign</b>','$3,000, with your first payment in it','$3,000 down','$29,500')),\n('',('<b>After that</b>','35 payments of <b>$399</b>','36 payments of <b>$824</b>','Nothing')),"),
("('',('<b>Mile limit</b>','About 12,000 a year','None','None'))","('',('<b>Mile limit</b>','Often 10,000 to 15,000 a year','None','None'))"),
("$3,000 due at signing for both, 36 months, a 7.5% loan, and a car that loses about 36%. The Federal Reserve's average for a 60-month new car loan at banks was 7.54% in Q3 2026.","Assumes the lease's $3,000 at signing includes the first payment. If yours doesn't, add $399. The loan is $26,500 at 7.5% for 36 months, and the car loses about 36%. Leaves out taxes, fees, insurance, and upkeep."),('Checked Dec. 28','Checked Dec. 29'),
("Check this before you turn it in',\"<b>Your buyout price was set when you signed.</b> If the car is worth more than that, you can buy it, sell it, and keep what's left after taxes and fees.","Ask before you sign',\"<b>What's due the day I sign, and how many payments are left after that?</b> Then ask for the buyout price.")]:
    assert a in s,a[:60]; s=s.replace(a,b)
exec(s)
# GROC
s=seg('# GROC','# SUBS')
i=s.index('def gr(');j=s.index('wm=f')
s=s[:i]+'''def gr(i,l):
    n_,x=l.rsplit(' ',1);x=float(x);c=BL if x<0 else RD
    return f'<div style="flex:1;display:grid;grid-template-columns:30px 1fr 122px 88px;align-items:center;padding:0 16px;border-top:1px solid #eeece7;font-size:20px"><span style="font-size:15px;color:#5b6478;font-weight:600">{i}</span><b style="color:{NV}">{n_.replace("&","&amp;")}</b><span style="text-align:right;color:#5b6478;font-size:18px">{abs(x)}% {"less" if x<0 else "more"}</span><b style="text-align:right;color:{c};font-family:Lora,serif;font-size:21.5px">${100+x:.2f}</b></div>'
gh=f'<div style="display:grid;grid-template-columns:30px 1fr 122px 88px;padding:7px 16px;background:{NV};color:#FAF9F7;font-size:15.5px;font-weight:700"><span></span><span>Chain</span><span style="text-align:right">vs. Walmart</span><span style="text-align:right">Same cart</span></div>'
'''+s[j:]
for a,b in [('<span>The baseline</span>','<span style="font-family:Lora,serif;font-size:21.5px">$100.00</span>'),('min-height:0"><div class="cd" style="flex:1 1 0">{"".join(L[:6])}','min-height:0"><div class="cd" style="flex:1 1 0">{gh}{"".join(L[:6])}'),('<div class="cd" style="flex:1 1 0">{"".join(L[17:])}','<div class="cd" style="flex:1 1 0">{gh}{"".join(L[17:])}'),
("were <b>cheaper than Walmart</b> for the same kind of cart, priced in stores in six metro areas in late summer 2025.","were <b>cheaper than Walmart.</b> Here\\'s what a $100 Walmart cart works out to at each one. Priced in late summer 2025."),
("Each chain is averaged over the metro areas where it was priced. Sale and loyalty card prices counted.","In-store prices in six metro areas. Each chain is averaged over the areas where it was priced, and carts varied by store. Sale and loyalty card prices counted. The dollar figures apply the study's percentages to $100."),('Checked Dec. 28','Checked Dec. 29')]:
    assert a in s,a[:60]; s=s.replace(a,b)
exec(s)
# SUBS
rj(J+'SUBS','rj-rer-before-you-accept-discount-subscription-'+D,'Before You Accept a Discount to Keep a Subscription, Check These 3 Things','THE PRICE DECODE',
H(60,'Before You Accept a Discount','to Keep a Subscription,','Check These 3 Things')+fr('You go to cancel a $20 plan. They offer you <b>half off for 3 months.</b>')+
f'<div style="flex:0 0 auto;display:flex;gap:16px;margin-bottom:14px"><div class="cd" style="flex:1"><div style="background:{BL};color:#FAF9F7;font-weight:700;font-size:22px;padding:9px 22px">If you were going to keep it</div><div style="padding:14px 22px 16px">{LF("You save $30",50,BL)}<div style="font-size:22px;line-height:1.28;color:#3f4a64;margin-top:6px">$10 a month for 3 months, not $20.</div></div></div><div class="cd" style="flex:1"><div style="background:{RD};color:#FAF9F7;font-weight:700;font-size:22px;padding:9px 22px">If you really wanted out</div><div style="padding:14px 22px 16px">{LF("You spend $30",50,RD)}<div style="font-size:22px;line-height:1.28;color:#3f4a64;margin-top:6px">And then it goes back to $20 a month.</div></div></div></div>'+
cd(sec('Ask these before you say yes','',NV,'#FAF9F7')+rows('56px 1fr',[('',(num(1),f'{LF("What will I pay each month?",31)}<br><span style="font-size:23px">Get the number after tax, not the percent off.</span>')),
('',(num(2),f'{LF("When does the full price come back?",31)}<br><span style="font-size:23px">Put a reminder on your phone for a week before.</span>')),
('',(num(3),f'{LF("Does this start a new contract?",31)}<br><span style="font-size:23px">Some offers lock you in or add a fee if you cancel early.</span>'))]))+
warm('Say yes to that offer and forget about it','<b>You\'d pay $210 over the next year.</b> That\'s 3 months at $10 and 9 at $20.')+
pn('Try this','<b>Ask yourself if you\'d sign up for it today at the lower price.</b> If not, finish canceling and save the confirmation.')+
fn("An example, not an offer from any company. Prices are before tax. Source: Federal Trade Commission guidance on subscriptions and free trials that renew on their own. Checked Dec. 29, 2026.".replace('free trials','trial offers')),FNC)
# AIR
def pnl(t,sub,c,rs): return cd(f'<div style="background:{c};color:#FAF9F7;padding:10px 24px"><b style="font-family:Lora,serif;font-size:31px">{t}</b><br><span style="font-size:21px;font-weight:500">{sub}</span></div>'+rows('44px 1fr',[('',(num(i),f'<b style="font-size:24px;color:{NV}">{a}</b>'+(f'<br><span style="font-size:21px;line-height:1.24">{b}</span>' if b else ''))) for i,a,b in rs]),'margin-bottom:14px')
rj(J+'AIR','rj-rer-airline-refund-even-if-you-flew-'+D,'When Can You Get an Airline Refund Even if You Flew?','TRAVEL',
H(64,'When Can You Get an Airline','Refund Even if You Flew?')+
pnl('If you don\'t take the new flight','You get back the part of your ticket you didn\'t use',NV,[(1,'They cancel your flight','For any reason, even weather.'),(2,'They move it 3 hours or more','You\'d leave that much earlier or arrive that much later. It\'s 6 hours on international trips.'),(3,'They change your airport, add a stop, or move you to a lower class','')])+
pnl('If you do fly','You can still get these back',BL,[(4,'They put you in a lower class','You get the difference in the fare.'),(5,'Your bag is really late','More than 12 hours on a U.S. flight. File a report with the airline, and you get the bag fee back.'),(6,'You paid for something you didn\'t get','Like Wi-Fi that didn\'t work, or a seat you picked.')])+
f'<div style="flex:0 0 auto;display:flex;gap:14px"><div class="cd" style="flex:1;flex-direction:row;align-items:center;gap:16px;padding:9px 22px">{LF("7",52)}<span style="font-size:22px;line-height:1.2;color:#3f4a64"><b style="color:{NV}">business days</b><br>if you paid by credit card</span></div><div class="cd" style="flex:1;flex-direction:row;align-items:center;gap:16px;padding:9px 22px">{LF("20",52)}<span style="font-size:22px;line-height:1.2;color:#3f4a64"><b style="color:{NV}">calendar days</b><br>if you paid another way</span></div></div>'+
pn('At the counter','<b>Say no to the voucher and the new flight if you want the money.</b> Once you fly the new one, the ticket refund is usually gone.')+
fn("For flights to, from, or within the U.S. International bags get 15 hours on flights up to 12 hours, and 30 hours on longer ones. A flight that only gets a new number usually doesn't count. Source: U.S. Department of Transportation, 14 CFR Part 260. Checked Dec. 29, 2026."),FNC+'.rw{padding:7px 22px}.pn{padding:11px 24px 13px;margin-top:14px}')
# PRE
rj(J+'PRE','rj-rer-already-have-precheck-touchless-id-'+D,'Already Have TSA PreCheck? Look for This No-Cost Option','TRAVEL',
H(64,'Already Have TSA PreCheck?','Look for This No-Cost Option').replace('font-size:64px','font-size:60px')+fr("It's called <b>Touchless ID.</b> A camera checks your face, so no handing over your ID.")+
cd(sec('Set it up in 3 steps','Do this at home, not at the airport',BL,'#FAF9F7')+rows('72px 1fr',[
('',(LF('1',60,BL),f'{LF("Open your airline profile",31)}<br><span style="font-size:23px;line-height:1.28">Add your PreCheck number and your passport. Your PreCheck number is your Known Traveler Number.</span>')),
('',(LF('2',60,BL),f'{LF("Turn on Touchless ID",31)}<br><span style="font-size:23px;line-height:1.28">Opt in with each airline you fly. On Android, you can also use Google Wallet.</span>')),
('',(LF('3',60,BL),f'{LF("Check in on your phone",31)}<br><span style="font-size:23px;line-height:1.28">Look for the Touchless ID mark on your boarding pass. No mark, no touchless lane.</span>'))]))+
f'<div class="cd fx" style="margin-top:14px">'+rows('230px 1fr',[('',('<b style="font-size:23px">Where it works</b>','<span style="font-size:22px">More than 60 airports, at some checkpoints. Regular PreCheck is at more than 200.</span>')),('',('<b style="font-size:23px">Flying with kids</b>','<span style="font-size:22px">Check your airline\'s rule first. A child who can use PreCheck with you may need a different line.</span>')),('',('<b style="font-size:23px">Global Entry</b>','<span style="font-size:22px">It counts, too. Use your PASSID as your number.</span>'))])+'</div>'+
pn('Bring your ID anyway','<b>An officer can still ask to see it.</b> You can also say no to the camera and show your ID instead.')+
fn("It has no extra fee once you have PreCheck. It doesn't promise a shorter wait. Airlines with their own sign-up: Alaska, American, Delta, Hawaiian, Southwest, and United. Google Wallet works with other PreCheck airlines, too. Sources: TSA; American, Delta, and Southwest. Checked Dec. 29, 2026."),FNC+'.rw{padding:9px 22px}')
# PW
rj(J+'PW','rj-rer-first-4-accounts-to-secure-'+D,'The First 4 Accounts to Secure If You Reuse Passwords',"DON'T GET TAKEN",
H(64,'The First 4 Accounts to Secure','If You Reuse Passwords').replace('font-size:64px','font-size:60px')+fr('Start with the ones a thief could use to <b>get into all the others.</b>')+
cd(rows('72px 1fr',[
('b',(LF('1',66,BL),f'{LF("Your email",38)}<br><span style="font-size:24px;line-height:1.3">Almost every other account sends its "reset your password" link here. Turn on a passkey if they offer one. Check that the backup email and phone number are yours.</span>')),
('',(LF('2',58,NV),f'{LF("Your password manager",32)}<br><span style="font-size:23px;line-height:1.28">Give it one long password you don\'t use anywhere else, and a second step to sign in.</span>')),
('',(LF('3',58,NV),f'{LF("Your bank and credit cards",32)}<br><span style="font-size:23px;line-height:1.28">A different password for each one. Turn on alerts for every charge.</span>')),
('',(LF('4',58,NV),f'{LF("Your cell phone carrier",32)}<br><span style="font-size:23px;line-height:1.28">Ask how to lock your number so nobody can move it to another phone.</span>'))]))+
f'<div class="hero" style="padding:14px 26px;gap:24px;margin:14px 0 0"><div style="text-align:center">{LF("16",84,BL)}<div style="font-size:19px;font-weight:600;color:#5b6478">or more</div></div><div class="w" style="font-size:24px"><b>random characters in every password.</b> Let your password manager make them up and remember them. Swapping an "a" for an @ doesn\'t do much.</div></div>'+
pn('Strongest way to sign in','<b>A passkey, then an app code, then a text code.</b> A text is still a lot better than nothing.')+
fn("The order is our suggestion. CISA says to start with email, then your money accounts. Keep your old sign-in method up to date, too, since a thief can still try it. Sources: CISA; NIST; FCC. Checked Dec. 29, 2026."),FNC+'.rw{padding:11px 22px}')
# UPG
rj(J+'UPG','rj-rer-before-bedroom-into-office-'+D,'Before You Turn a Bedroom Into an Office, Check One Thing','HOME',
H(64,'Before You Turn a Bedroom','Into an Office, Check One Thing').replace('font-size:64px','font-size:60px')+
f'<div class="cd fx" style="margin-bottom:14px"><div style="padding:16px 26px;text-align:center"><div style="display:flex;justify-content:center;align-items:center;gap:26px"><div>{LF("4",96,BL)}<div style="font-size:21px;font-weight:600;color:#5b6478">bedrooms</div></div><div style="font-size:44px;color:#8a8f9c">&rarr;</div><div>{LF("3",96,RD)}<div style="font-size:21px;font-weight:600;color:#5b6478">bedrooms</div></div></div><div style="font-size:27px;line-height:1.3;color:{NV};font-weight:600;margin-top:10px">Would a buyer who searches for 4 bedrooms still find your house?</div></div></div>'+
cd(hd('1fr 1fr',['Easy to undo','Hard to undo'],20)+rows('1fr 1fr',[('',('A desk and shelves you can move out','A wall you take down')),('',('Paint','Built-ins where the bed would go')),('',('Keeping the closet','Taking the closet out'))])+
sec('Ask the same thing before these','A local agent can tell you',NV,'#FAF9F7')+rows('300px 1fr',[('',('<b>Garage into a room</b>','Do buyers here expect a garage? Will the city sign off on it?')),('',('<b>A pool</b>','Do the houses around you have one?')),('',('<b>Fancy finishes</b>','Would a buyer notice, or is it only for you?'))]))+
pn('If you\'re staying for years','<b>Do what you\'ll use.</b> Just don\'t count on the next buyer to pay you back for it.')+
fn("Zillow's research finds that some features go with higher or lower sale prices, but it can't tell you what one project will do to your house. Ask an agent to compare recent sales of 3- and 4-bedroom homes near you. Source: Zillow, July 2026. Checked Dec. 29, 2026."),FNC+'.rw{padding:8px 22px;font-size:23px}.hd{letter-spacing:0;text-transform:none}')
# CASH
rj(J+'CASH','rj-rer-how-much-cash-power-outage-'+D,'How Much Cash Would You Need in a Power Outage?','EVERYDAY MONEY',
H(66,'How Much Cash Would You Need','in a Power Outage?').replace('font-size:66px','font-size:60px')+fr('Add up what you might have to <b>buy in the next 3 days</b> if cards don\'t work.')+
cd(sec('One family\'s list','Use your own prices',NV,'#FAF9F7')+rows('1fr 170px',[
('',(f'<b style="font-size:29px;color:{NV}">Groceries and water</b><br><span style="font-size:22px">What you don\'t already have at home</span>',f'<div style="text-align:right">{LF("$70",44)}</div>')),
('',(f'<b style="font-size:29px;color:{NV}">Gas or a ride</b><br><span style="font-size:22px">Less if your tank is full</span>',f'<div style="text-align:right">{LF("$50",44)}</div>')),
('',(f'<b style="font-size:29px;color:{NV}">Medicine and other needs</b><br><span style="font-size:22px">A copay, diapers, batteries</span>',f'<div style="text-align:right">{LF("$30",44)}</div>')),
('b',(f'<b style="font-family:Lora,serif;font-size:36px;color:{NV}">Cash to keep at home</b>',f'<div style="text-align:right">{LF("$150",62,BL)}</div>'))]))+
f'<div class="cd fx" style="margin-top:14px">'+rows('190px 1fr',[('',('<b style="font-size:23px">Leave out</b>','<span style="font-size:22px">Your mortgage, tuition, and anything that pays itself.</span>')),('',('<b style="font-size:23px">Keep</b>','<span style="font-size:22px">Small bills. A store may not be able to make change.</span>')),('',('<b style="font-size:23px">Where</b>','<span style="font-size:22px">Somewhere safe that you can reach in the dark.</span>'))])+'</div>'+
pn('Don\'t overdo it','<b>Home insurance often limits what it pays for lost cash.</b> Check your policy, and keep the rest in the bank.')+
fn("FEMA suggests keeping some cash in small bills because ATMs and cards may not work after a disaster. It doesn't give an amount. The 3 days and the prices here are an example. Sources: FEMA, Ready.gov; New York State Department of Financial Services. Checked Dec. 29, 2026.".replace('FEMA, Ready.gov','FEMA')),FNC+'.rw{padding:10px 24px}')
# AMEX
rj(J+'AMEX','rj-rer-check-amex-autopay-before-feb-1-2027-'+D,'Check Your Amex AutoPay Setting Before February 1, 2027','THE ALERT',
H(64,'Check Your Amex AutoPay','Setting Before February 1, 2027').replace('font-size:64px','font-size:58px')+fr('For cards with <b>Pay Over Time turned off.</b> Amex is turning it on for good.')+
f'<div style="flex:1;display:flex;gap:16px;min-height:0"><div class="cd" style="flex:1"><div style="background:{RD};color:#FAF9F7;font-size:21px;font-weight:700;padding:10px 22px">If AutoPay says</div><div style="padding:16px 22px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px">{LF("Minimum",48,RD)}{LF("Payment Due",48,RD)}<div style="font-size:24px;line-height:1.3;color:#3f4a64"><b style="color:{NV}">It stays that way.</b> You\'d pay a small part and owe interest on the rest.</div></div></div><div class="cd" style="flex:1"><div style="background:{BL};color:#FAF9F7;font-size:21px;font-weight:700;padding:10px 22px">Change it to</div><div style="padding:16px 22px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px">{LF("Statement",48,BL)}{LF("Balance",48,BL)}<div style="font-size:24px;line-height:1.3;color:#3f4a64"><b style="color:{NV}">You pay it all each month,</b> with no interest on purchases. If you have a payment plan, pick Adjusted Balance.</div></div></div></div>'+
f'<div class="cd fx" style="margin-top:14px">'+sec('What changes February 1')+rows('290px 1fr',[('',('<b>If yours is off now</b>','It turns on, and you can\'t turn it back off.')),('',('<b>If yours is already on</b>','Your payment choices stay the same.')),('',('<b>Your points</b>','You earn them the same way.'))])+'</div>'+
pn('Do this, too','<b>Pay your statement balance in full before February 1.</b> Then check the amount and date of your next AutoPay.')+
fn("For U.S. personal cards that have Pay Over Time, such as many Green, Gold, and Platinum cards. Look for the notice from Amex to see if yours is one. Fees, cash advances, and a balance you already carry can have their own rules. Source: American Express, Pay Over Time page and terms effective February 1, 2027. Checked Dec. 29, 2026."),FNC+'.rw{padding:9px 22px;font-size:23px}')
# SAI
s=seg('# SAI','# BUR')
s=s[:s.index("g='1fr 210px")].replace('(60,743,2063,','(60,743,743,').replace('(175,33733,36553,','(175,33732,36552,')
exec(s)
g='1fr 220px 230px 190px'
mm=lambda x:f'{x:,}'.replace('-','&minus;')
rj(J+'SAI','rj-rer-your-student-aid-index-2027-28-'+D,'Your 2027-28 Student Aid Index by Family Income','COLLEGE',
H(66,'Your 2027-28 Student Aid','Index by Family Income')+fr('Married parents who both work, two kids, one in college. <b>Lower means more need.</b>')+
cd(hd(g,["Parents' 2025 pay",'With no savings','With $50,000 saved','Savings add'],18)+rows(g,[('',(nn(f'${a},000',27),nn(mm(s_),29),f'<span style="font-size:25px">{mm(t)}</span>',f'<b class="{"rd" if t-s_ else ""}" style="font-size:24px">{"+"+format(t-s_,",") if t-s_ else "0"}</b>')) for a,s_,t,p_ in T_]))+

pn("It isn't your aid amount",'<b>It\'s one number schools use to measure need.</b> What you\'re offered depends on the school and your other aid. Your home and your 401(k) or IRA don\'t count.')+
fn("Estimates for a student with no income or savings, parents with wages only, the standard deduction, and $2,700 in child and dependent credits. Savings don't count if the family got a benefit like the earned income tax credit, SNAP, or Medicaid in 2025 or 2026. Your own number can be off by a little from rounding, or a lot if your family is different. My math from Federal Student Aid's 2027-28 guide and the June 2, 2026 Federal Register tables. Checked Dec. 29, 2026."),'.rw{padding:2px 22px}.hd{letter-spacing:0;text-transform:none;line-height:1.2;align-items:end}.fr{font-size:22px;margin-bottom:10px}.pn{padding:10px 24px 12px;margin-top:11px}.pn .x{font-size:24px}.fn{font-size:14px;margin:8px 4px 5px}')
# BUR
rj(J+'BUR','rj-rer-already-froze-credit-check-innovis-'+D,'Already Froze Your Credit? Check Your Innovis File Too',"DON'T GET TAKEN",
H(64,'Already Froze Your Credit?','Check Your Innovis File Too').replace('font-size:64px','font-size:62px')+fr("Freezing the big three <b>doesn't freeze this one.</b>")+
f'<div class="cd fx" style="margin-bottom:14px"><div style="display:grid;grid-template-columns:repeat(3,1fr);padding:13px 10px;text-align:center">'+''.join(f'<div>{LF(x,31)}<div style="font-size:19px;color:#5b6478;font-weight:600">you froze this</div></div>' for x in ['Equifax','Experian','TransUnion'])+f'</div><div style="background:{RD};color:#FAF9F7;padding:13px 26px;display:flex;justify-content:space-between;align-items:center"><b style="font-family:Lora,serif;font-size:46px;line-height:1.1">Innovis</b><span style="font-size:23px;font-weight:600;text-align:right;line-height:1.25">A separate file, with your<br>address and account history</span></div></div>'+
cd(rows('56px 1fr',[('',(num(1),f'{LF("Ask for your Innovis report",30)}<br><span style="font-size:23px;line-height:1.27">It costs nothing. Look for accounts or addresses you don\'t know.</span>')),
('',(num(2),f'{LF("Freeze it",30)}<br><span style="font-size:23px;line-height:1.27">That costs nothing, too. Save the 10-digit PIN they send you.</span>')),
('',(num(3),f'{LF("Applying for a loan later?",30)}<br><span style="font-size:23px;line-height:1.27">Ask which report the lender will pull, and lift only that freeze for a few days.</span>'))]))+
f'<div class="cd fx" style="margin-top:14px">'+sec('Two more files you can freeze')+rows('230px 1fr',[('',('<b style="font-size:24px">ChexSystems</b>','<span style="font-size:22px">Banks check it when you open a checking account.</span>')),('',('<b style="font-size:24px">NCTUE</b>','<span style="font-size:22px">Phone and utility accounts.</span>'))])+'</div>'+
pn('Will it hurt your score?','<b>No.</b> A freeze doesn\'t, and neither does checking your own report.')+
fn("A freeze stops most new accounts in your name. It doesn't stop charges on a card you already have, so keep your alerts on. Sources: Innovis; ChexSystems; NCTUE; Consumer Financial Protection Bureau; FTC. Checked Dec. 29, 2026."),FNC+'.rw{padding:9px 22px}')
json.dump(OUT,open('out3.json','w'),indent=1)
