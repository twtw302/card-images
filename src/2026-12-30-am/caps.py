import json
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
END="R.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
i='RJ-20261230-CHT-KIDSSN'
B="""🧒 If mail about a bill, a tax balance, or a loan shows up in your child's name, don't toss it as a mistake. Children rarely have a credit report, so nobody is watching, and a misused number can go unnoticed until they apply for something at 18.

You can check now. Ask Equifax, Experian, and TransUnion to run a manual search for your child's Social Security number. For most kids under 18, the good answer is that nothing comes back.

If a file does come back, call the fraud department at each company that opened an account. Ask them to close it and to confirm in writing that your child isn't responsible. Then have each bureau take the account off the report.

A freeze is worth doing even when the search is clean. The parent of a child under 16 can request one at no charge, and it stays on until someone asks to remove it. You'll need to prove who you are and that you're the parent, so have copies ready of your ID, a bill with your address, your child's birth certificate, and their Social Security card.

Sign 4 is the one to watch for this tax season. When your e-filed return is rejected because your child was already claimed, check the number for a typo first. Then ask whether an ex or a grandparent claimed them, or whether your teen filed their own return. If none of those explains it, your child's number may have been stolen, and the IRS has a form for reporting it (Form 14039).

The easiest number to protect is the one you never hand out. If a school, camp, or doctor's office has a line for it on a form, ask why they need it, and whether another ID or the last four digits would do.

#thewaystowealthsavings
"""
P={i:dict(head="5 Signs Someone Is Using Your Child's Social Security Number, and What to Do",t='01-05 18:41',ig='01-05 19:11',
cap=B+"\n"+PS+"\n\n"+END,igcap=B+"\n"+END,
fc="The freeze process for a child isn't the same as yours. Experian has an online form you upload or mail with your documents, TransUnion wants the request by mail, and Equifax has its own form to mail in. Plan on three separate requests. Does your child's school have their full Social Security number on file?",
rp=["(My return was rejected because someone already claimed my child. Can I still e-file?) Yes, for 2024 and later returns. The IRS accepts an e-filed return with a dependent someone else already claimed, as long as the taxpayer listed first on your return includes an identity protection PIN. The online PIN tool is down for maintenance until mid-January 2027. You can also file on paper.","(My kid is 17. Can I freeze it for them?) No, the parent request is for a child under 16. At 16 and 17 they can request the freeze themselves, and they can also remove it. Do it together, and lift it before they apply for a loan or credit card."],
alt="5 signs someone is using your child's Social Security number. 1: a bill collector contacts you. 2: a benefit gets turned down. 3: the IRS writes to your child. 4: your e-filed tax return is rejected. 5: your child is denied a student loan. What to do: ask the three credit bureaus for a manual search, close the fake accounts, freeze your child's credit, and report it to the FTC.")}
json.dump(P,open('plan.json','w'),indent=1,ensure_ascii=False)
for k,v in P.items(): print(len(v['cap']),len(v['igcap']))
import re
print(re.findall(r'—|–|\.gov|free |claim your|\d{3}-\d{4}',B))
