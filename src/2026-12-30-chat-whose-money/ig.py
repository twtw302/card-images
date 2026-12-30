IG="""📄 The IRS finalized its rules this week on the $1,000 for Trump Accounts, and confirmed how it's taxed. Your kid doesn't owe tax on it when it goes in. They'll owe income tax on it when they take it out.

The donated SpaceX shares work the same way, so they won't add anything to your 2026 federal tax bill. Everything the account earns is also taxed only when it comes out.

What you, a grandparent, or a friend adds is the exception. You already paid tax on that money, so your kid gets it back without paying tax on it again.

Say $1,000 goes in, grows to $2,000, and your kid takes it all out after 59½. If the Treasury or a donor put it in, your kid is taxed on the full $2,000. If you did, it's only the $1,000 of growth.

If your family does add money, your kid can't pull those dollars out first. Every withdrawal is a mix, so keep a record of what your family adds.

Taking money out before 59½ can also mean a 10% penalty on the taxed part. College costs and up to $10,000 for a first home are two of the exceptions, but your kid would still owe the income tax.

I set up the accounts for my own three kids, and all three got the shares. I'm not planning to add my own money, because their 529s come first.

#thewaystowealthkids

R.J. Weiss, CFP®

The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."""
print(len(IG))
s=open('captions.md').read(); i=s.index('\nALT TEXT\n')
s=s[:i]+'\nIG YES (family card with a new rule, task-rules 10 rule 6)\nIG CAPTION ('+str(len(IG))+' characters)\n'+IG+'\n'+s[i:]
open('captions.md','w').write(s)
