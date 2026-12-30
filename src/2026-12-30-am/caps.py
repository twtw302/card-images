import json
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
END="R.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
i='RJ-20261230-CHT-KIDSSN'
B="""🧒 If you do one thing from this list, freeze your child's credit. Children rarely have a credit report, so nobody is watching, and a misused number can go unnoticed until they apply for something at 18.

The parent of a child under 16 can request the freeze at no charge, and it stays on until someone asks to remove it. You'll need to prove who you are and that you're the parent, so have copies ready of your ID, a bill with your address, your child's birth certificate, and their Social Security card.

Before the freeze goes on, ask each bureau to run a manual search for the number. For most kids under 18, the good answer is that nothing comes back. Equifax creates a file for a child in order to freeze it, so a later search may find that one.

The easiest number to protect is the one you never hand out. If a school, camp, or doctor's office has a line for it on a form, ask the three questions in number 3 before you fill it in.

Number 7 takes some paperwork. An IRS identity PIN is a six-digit number tied to your child's Social Security number, and for a child under 18 you request it with Form 15227. If the form doesn't work for you, make an appointment at an IRS office. Your child gets a new PIN each year, and you'll need it to e-file when you claim them.

If one of the warning signs shows up, call the fraud department at each company that opened an account. Ask them to close it and to confirm in writing that your child isn't responsible. Then have the bureaus take it off the report. If the sign is an IRS letter, follow its instructions. If a benefit was denied, call the agency that runs it.

A rejected return isn't always theft. Check for a typo first, then ask whether an ex, a grandparent, or your teen's own return used the number.

#thewaystowealthsavings
"""
P={i:dict(head="7 Things Every Parent Should Do Before Their Child's SSN Leaks",t='01-05 18:41',ig='01-06 14:46',
cap=B+"\n"+PS+"\n\n"+END,igcap=B+"\n"+END,
fc="The freeze process for a child isn't the same as yours. Experian has an online form you upload or mail with your documents, TransUnion wants the request by mail, and Equifax has its own form to mail in. Plan on three separate requests. Does your child's school have their full Social Security number on file?",
rp=["(My return was rejected because someone already claimed my child. Can I still e-file?) Yes, for 2024 and later returns. The IRS accepts an e-filed return with a dependent someone else already claimed, as long as the taxpayer listed first on your return includes an identity protection PIN. If your child has a PIN, enter that too. The online PIN tool is down for maintenance until mid-January 2027. You can also file on paper.","(My kid is 17. Can I freeze it for them?) No, the parent request is for a child under 16. At 16 and 17 they can request the freeze themselves, and they can also remove it. Do it together, and lift it before they apply for a loan or credit card."],
alt="7 things every parent should do before their child's Social Security number leaks. 1: check for a credit file. 2: freeze their credit at all three bureaus. 3: question every form that wants it. 4: lock up the card. 5: shred papers. 6: wipe old phones and computers. 7: request an IRS identity PIN. Warning signs: a bill collector, an IRS letter, a denied benefit or loan, a rejected e-filed return.")}
T="""✈️ You get to the airport and the PreCheck mark isn't on your boarding pass. Until now, that usually meant the regular line. TSA has a new app that's meant to fix that.

It's called MyTSA PreCheck ID. TSA announced it on December 29, and it doesn't cost anything. It shows an officer who you are and that you have PreCheck.

Set it up a few days before you leave, not in the security line. Put in your name, your birth date, and your Known Traveler Number, then take a selfie. Your details have to match what you used when you enrolled. If you have Global Entry, your number is your PASSID, and you'll need your passport number, too.

Then there's one step for every trip. Within 24 hours of your flight, open the app and enter the airport you're leaving from.

You still check in with your airline, and you still bring your physical ID. TSA says to carry it in case an officer asks.

There's an older TSA app called MyTSA, and it's not the same one. Look for PreCheck ID in the name, with Transportation Security Administration as the developer.

The other change is the face-scan line, called Touchless ID. You used to turn it on with each airline. If you joined PreCheck directly and had your photo taken when you enrolled, TSA says you're already in, at 65 airports. With Global Entry, NEXUS, or SENTRI, add your passport first. If you don't want your picture taken, tell the officer and show your ID instead.

Keep your Known Traveler Number in your airline reservation, too. The app is a backup for when it doesn't show up.

#thewaystowealthsavings
"""
P['RJ-20261230-CHT-TSAAPP']=dict(head="5 Things to Know About TSA's New PreCheck App Before You Fly",t='12-31 18:41',ig='12-31 19:11',cap=T+"\n"+PS+"\n\n"+END,igcap=T+"\n"+END,
fc="If your PreCheck mark goes missing a lot, check your airline reservation. Your name, birth date, and Known Traveler Number should match what you used for PreCheck. Has your PreCheck ever not shown up on your boarding pass?",
rp=["(Do my kids need it?) No. The app is for travelers 18 and older.","(Is this the same as the digital ID in my phone's wallet?) No. This one comes from TSA and also shows your PreCheck status. Apple Wallet, Google Wallet, and some state apps can hold a digital ID, too. With any of them, bring your physical ID."],
alt="TSA's new PreCheck app, MyTSA PreCheck ID, announced December 29, 2026. $0 on iPhone or Android, accepted in PreCheck lanes at 340+ U.S. airports. 1: it shows you have PreCheck even if your boarding pass doesn't show it. 2: you set it up before the trip, with a selfie. 3: you reopen it within 24 hours of every flight. 4: you still bring your physical ID. 5: Global Entry members can use it, too. Also new: Touchless ID is automatic at 65 airports for people who joined PreCheck directly and had a photo taken.")
json.dump(P,open('plan.json','w'),indent=1,ensure_ascii=False)
for k,v in P.items(): print(len(v['cap']),len(v['igcap']))
import re
print(re.findall(r'—|–|\.gov|free |claim your|\d{3}-\d{4}',B+T))
