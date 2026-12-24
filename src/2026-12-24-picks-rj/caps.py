import json,re
src=open('../2026-12-23-chat20/caps.py').read(); exec(src[:src.index("add('TW-20261223")])
R='RJ-20261224-CHT-'
add(R+'P9','savings',"""🔐 Your email is the first account to lock before tax season. A thief who gets into it can ask for a password reset on your tax software, your payroll site, and plenty of others, and those links land in the same inbox.

In Gmail, open your Google Account and tap Security & sign-in. Add a passkey, then check that your recovery phone is a number you still have. A passkey uses your fingerprint, face, or screen lock, so you aren't typing a password that a fake email could steal.

The IRS is next. If you sign in with IDMe, you can add a passkey there too. Then open Profile in your IRS account and turn on email notifications, so you get an email when there's new activity.

Your tax software holds your Social Security number, your income, and your bank details in one place. TurboTax keeps its two-step sign-in under Sign in & security in your Intuit Account. If you ever change the phone number there, go back and turn it on again, because the change switches it off.

At your payroll site, look at your mailing address first. If you didn't agree to get your W-2 online, it comes on paper, and it goes to the address your employer has. If the address is wrong, tell your payroll office too, because some payroll companies stop taking W-2 address changes at the end of December.

The refund account is worth two minutes. Make sure the bank account on your return is open and in your name. After you file, the IRS can't change it over the phone. If the bank sends the money back, your refund can be frozen while you sort it out.

Last, look at your credit freezes. If you lifted one for a loan or an apartment, make sure it went back on. You have to check Equifax, Experian, and TransUnion separately.

Do the email one today and the rest this weekend.""",
"The IRS says it won't call, text, or email you to ask for your bank account information. If a message about your refund wants those numbers, skip the link and sign in to your account yourself. Which of these seven have you gone the longest without checking?",
'(To "Should I get an IRS identity PIN too?") It\'s a good extra step. It\'s a six-digit number that goes on your tax return, and it helps stop someone else from filing with your Social Security number. You get one through your IRS online account. The IRS says that tool is offline until mid-January, so check back then. The number changes every year.',
'(To "I already filed with the wrong bank account. What now?") Call the IRS and ask if it can still stop the direct deposit. If the bank rejects the money, the IRS sends a notice called a CP53E, and you have 30 days to add a new account online. If it landed in somebody else\'s account, you have to work with that bank.',
"7 account settings to check before tax season, with where to tap: 1 IRS sign-in (passkey, email alerts), 2 state tax account, 3 tax software two-step sign-in, 4 your email, do this first, 5 payroll site address and W-2 delivery, 6 the bank account for your refund, 7 credit freezes at Equifax, Experian, and TransUnion.",1)
add(R+'P10','savings',"""📞 Somebody called Verizon, asked about discounts, and saw a two-line bill go from $135 to $90. It's one of 10 public reports on this card from people who asked for a lower price and got one.

These are user reports. Each row is one person's report, none of them has been confirmed with the company, and you may hear no.

The biggest numbers came from colleges. One family appealed at two schools. One said no, and the other came back with $4,000 more. Another parent asked for a discount on housing and got $3,000 a year off the dorm.

Most of the requests were plain. The Spectrum customer said $65 a month was too expensive and got $10 off. The Citi cardholder paid late by mistake, called, and got a $30 late fee and $71.36 of interest credited back.

Some of these don't last. The Dish price was good for one year. On the Verizon bill, $20 of the $45 runs out after 12 months.

So before you hang up, ask three things. How long does this price last? Does it start a new contract? Can you send it to me in writing?

A few of the posts are old. The hospital one is from 2010 and the propane one is from 2014. The prices have changed since then, but you can still ask.

Pick the bill you've complained about the longest and start there.""",
"The Dish customer's bill had just gone up by about $60 a month. The call took 101 minutes and got $50 a month of it back for a year, which is $600. Which of your bills went up the most this year?",
'(To "Won\'t they just cancel my service?") They might, if you say you want to cancel. Tell them up front that you\'d like to stay and you\'re asking about a lower price.',
'(To "How did the college one work?") The family appealed to two schools after the offers came in. One said it doesn\'t do that, and the other came back with $4,000 more. If you have a better offer from a similar school, send it along with your appeal.',
"10 bills people say they cut by asking, user-reported: college merit aid $4,000 more, college housing $3,000 a year, satellite TV $50 a month, rent $50 a month, cell phone $45, home internet $10 a month, late fee and interest $101, card interest rate 3.75 points, hospital stay 10% off, and propane 75 cents a gallon.",1)
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
for k,v in C.items():
    b=k.split('-')[-1]
    open(f't/{k}.txt','w').write(v['cap']); open(f't/{k}.ig.txt','w').write(v['ig'])
    open(f't/{k}.check.txt','w').write('CAPTION\n'+v['cap']+'\n\nINSTAGRAM CAPTION\n'+v['ig']+'\n\nFIRST COMMENT\n'+v['fc']+'\n\nAUTHOR REPLIES\n'+v['rep']+'\n\nALT TEXT\n'+v['alt'])
    allt=v['cap']+v['fc']+v['rep']+v['alt']
    print(k,len(v['cap']),'IG',len(v['ig']),'dash' if re.search('[\u2013\u2014]',allt) else 'nodash','.gov' if '.gov' in allt else '', re.findall(r"(?i)\b(bonus|promo|free|giveaway|prize|claim|apply now|limited|act now|send|deposit|DM|WhatsApp|everyone|quietly|crucial|unlock)\b",v['cap']))
