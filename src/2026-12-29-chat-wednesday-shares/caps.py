import json
DISC='''R.J. Weiss, CFP®

The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation.'''
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
cap=f'''⏰ Parents are being told to claim a Trump Account by Wednesday to get the SpaceX shares. For most kids, Wednesday isn't the real deadline. For a child born in 2009, treat it like it is.

On Monday, the Treasury secretary said about four million accounts have been claimed since the first round, and two shares will go into each of them this Wednesday, December 30. SpaceX's CEO followed with the reminder to claim by then.

If you miss Wednesday, the program's own rule covers most kids. A child born by the end of 2026 can still get the two shares if the account is claimed by December 2028. You'd be waiting for a later deposit, and that one doesn't have a date.

Older teens are on a shorter clock. The shares have to be deposited before the year the child turns 18. A child born in 2010 has through the end of 2027. A child born in 2009 has through this Thursday, December 31, and Wednesday is the only deposit announced before then.

If that's your kid and the account isn't claimed, I'd do it today. No cutoff has been published for Wednesday's deposit, and the first round only counted accounts claimed at least four days before it went out. Claiming today improves the odds but doesn't guarantee the shares.

The Treasury started opening these accounts on its own in October, so your child probably has one already. That isn't the same as claiming it. A parent or guardian has to go into the official app or website, verify who they are and how they're related to the child, and accept the terms. The IRS says the names, Social Security numbers, and birth dates you enter should match Social Security's records, or it can slow you down.

If your child already has the two shares, this round doesn't add more. If you claimed between December 18 and Monday, there's no form to fill out. You can't request the shares, so skip any call or text offering to help you get them.

Two shares were worth about $309 at Monday's close. They generally have to stay in the account for five years or until your child turns 18, whichever comes first, and the price of one company's stock can move a lot in that time.

I claimed the accounts for my own kids, and I don't plan to add money to them. You can do the same. Claiming it doesn't commit you to contributing.

#thewaystowealthkids

{PS}

{DISC}'''
fc='''When the shares arrive, the program sends an email and a message in the app, and they're listed under Stock gifts on the Investing tab. If you claimed after December 17, that's the place to look Wednesday night. Which row is your child in, and is the account claimed yet?'''
repq=['My daughter turns 18 in March. Is it too late?','I claimed on December 19. Am I in this round?']
rep=['''Not yet. She was born in 2009, so the shares have to be in her account by December 31, and Wednesday is the only deposit announced before then. If it isn't claimed, do that today. It's not a guarantee, because no cutoff has been published and the first round closed four days before its deposit.''',
'''It looks that way. The first round stopped at accounts claimed by December 17, and Wednesday's deposit is for the accounts claimed since then. Nobody has named December 18 to 20 specifically, so check Stock gifts Wednesday night to be sure.''']
ig=f'''⏰ Parents are being told to claim a Trump Account by Wednesday to get the SpaceX shares. For most kids, Wednesday isn't the real deadline. For a child born in 2009, treat it like it is.

The Treasury secretary said Monday that two shares will go into each account claimed since the first round, about four million of them, this Wednesday, December 30.

Miss it, and a child born by the end of 2026 can still get the shares if the account is claimed by December 2028. The next deposit doesn't have a date.

Older teens are on a shorter clock, because the shares have to be deposited before the year the child turns 18. Born in 2010, that's the end of 2027. Born in 2009, it's this Thursday, December 31, and Wednesday is the only deposit announced before then.

If that's your kid and the account isn't claimed, I'd do it today. No cutoff has been published, and the first round closed four days before its deposit, so it isn't a guarantee.

An account the Treasury opened on its own still has to be claimed. A parent or guardian does that in the official app or website.

You can't request the shares, so skip any call or text offering to help you get them.

#thewaystowealthkids

{DISC}'''
alt='''What to do by Wednesday if your kid missed the first SpaceX shares. Next deposit: Wednesday, December 30. Not claimed yet: claim it today; no cutoff was given, and round one closed 4 days before its deposit. Claimed December 18 to 28: nothing to do, 2 shares expected Wednesday. Already has the 2 shares: nothing to do, this round doesn't add more. Latest date by birth year. 2009: Wednesday, claimed; the shares have to be in by December 31 and no other deposit is scheduled. 2010: December 31, 2027, claimed with the shares in it. 2011: December 2028, claimed with the shares in it. 2012 to 2026: claimed by December 2028; the shares can follow. A parent or guardian claims it in the official app or website.'''
C=dict(cap=cap,fc=fc,repq=repq,rep=rep,ig=ig,alt=alt); json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
import re
for k in ('cap','fc','ig','alt'): 
    t=C[k]; print(k,len(t), re.findall('[\u2013\u2014]|\\.gov|\\.com|free|claim your|quietly|crucial|unlock|navigate',t))
