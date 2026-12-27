import json,re,hashlib,os
END="\n\nR.J. Weiss, CFP®\n\nThe content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
PS="\n\nP.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
BODY="""📬 If you claimed your child's Trump Account around Christmas and the SpaceX shares aren't there, you didn't do anything wrong. The first transfer only covered accounts claimed by December 17.

That group was 9.2 million kids, and each one got two shares on December 21. The news sent a lot of other parents to the app. The Treasury says one million accounts were claimed in a single day afterward, and all of those missed the cutoff.

On Saturday night, SpaceX's CEO said the company will send two shares to each child whose account was claimed after that first transfer. He didn't give a date. The program's own help page says there are no firm timelines yet.

If your child already has two shares, this round doesn't add more. It's for the kids who weren't in the first one.

If you haven't claimed the account, start there. The Treasury opened accounts for more than 60 million kids on its own, so your child probably has one waiting. That isn't the same as claiming it. A parent or guardian has to verify who they are and claim the account, in the official app or on the program's website, before these shares can go in.

Most families have time. A child born from 2012 through 2026 qualifies if the account is claimed by December 2028.

Older teens have less. The shares have to arrive before the year the child turns 18. If your child was born in 2009 and doesn't have the shares yet, that means by December 31, and nobody has promised a transfer by then.

Two shares were worth about $310 at the December 24 close. They generally can't be sold for five years or until your child turns 18, whichever comes first. It's one company's stock, so that number will move.

I claimed my own kids' accounts, and I still put our savings for them in a 529 first. Claiming the account doesn't commit you to adding money to it.

You also can't ask for these shares or move up in line. If a text or a call offers to help with that, ignore it and open the app yourself."""
IG="""📬 If you claimed your child's Trump Account around Christmas and the SpaceX shares aren't there, you didn't do anything wrong. The first transfer only covered accounts claimed by December 17.

Those 9.2 million kids got two shares each on December 21. The Treasury says one million accounts were claimed in a single day afterward, and all of those missed the cutoff.

On Saturday night, SpaceX's CEO said the company will send two shares to each child whose account was claimed after that first transfer. He didn't give a date.

If your child already has two shares, this round doesn't add more.

If you haven't claimed the account, start there. The Treasury opened accounts for more than 60 million kids on its own, but that isn't the same as claiming one. A parent or guardian has to do that in the official app or on the program's website before these shares can go in.

A child born from 2012 through 2026 qualifies if the account is claimed by December 2028. Older teens have less time, because the shares have to arrive before the year the child turns 18. If your child was born in 2009 and doesn't have the shares yet, that means by December 31, and nobody has promised a transfer by then.

You can't ask for these shares or move up in line. If a text or a call offers to help with that, ignore it and open the app yourself."""
C=dict(cap=BODY+"\n\n#thewaystowealthkids"+PS+END, ig=IG+"\n\n#thewaystowealthkids"+END,
fc="These shares don't count toward the $5,000 a year that family and friends can put in, so getting them doesn't use up any of that room. Was your child's account claimed by December 17, or after?",
rep=['(To "I claimed it on December 19. Which group is my child in?") It should be the next one. The first transfer stopped at accounts claimed by December 17, and SpaceX says children born by the end of 2026 are eligible once the account is claimed. Nobody has spelled out December 18 to 20 by name, and there\'s no date yet.',
'(To "Do I have to put my own money in?") No. You can claim the account and never add a dollar. The two shares don\'t depend on what you contribute.'],
alt="Breaking news, December 27, 2026. Elon Musk announces 2 SpaceX shares for kids who missed the first round, for Trump Accounts. Claimed by December 17: 0 new shares, already got 2 on December 21. Claimed December 18 or later: 2, next in line, no date set. Not claimed yet: 0 until a parent or guardian claims the account. Deadlines: born 2009, shares in the account by December 31, 2026; born 2010, by December 31, 2027; born 2011, by December 31, 2028; born 2012 to 2026, account claimed by December 2028.")
json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
for f,k in(('fb.txt','cap'),('ig.txt','ig')):
    open('t/'+f,'w').write(C[k]); print(f,len(C[k]),'sha256:'+hashlib.sha256(C[k].encode()).hexdigest()+':'+os.path.abspath('t/'+f))
print(re.findall(r'[—–]|quietly|crucial|unlock|navigate|\.gov|\.com|giveaway|prize|free|claim your|Musk|bonus|act now',json.dumps(C,ensure_ascii=False)),len(C['alt']))
