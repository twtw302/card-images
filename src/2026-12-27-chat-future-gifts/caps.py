import json,re,hashlib,os
PS="""P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."""
DS="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
cap="""🎁 If the two SpaceX shares already landed in your child's Trump Account, what they could get next depends mostly on their birth year. Two more gifts have been promised to kids nationwide, and neither one has a date.

A child born from 2022 through 2026 is in line for both.

The first is one Anthropic share, from a co-founder of the company and his wife. On December 11 they said every child born in those five years will get one of their own shares. That's nearly 20 million kids. They haven't given an arrival date or explained the claim rules.

The second is one SpaceX share a year. On November 26, the company's CEO wrote that he'll donate another of his own shares "to all kids in America every year." He hasn't said when that starts. SpaceX itself hasn't promised to repeat the share it gave.

A child born from 2010 through 2021 would get only the yearly SpaceX share. It also has to arrive before the year they turn 18, so a kid born in 2010 has one year left for it to happen.

If your child was born in 2009, the shares they already have are probably the last. Their cutoff is December 31, and nobody has promised a transfer by then.

There's also a smaller gift. SpaceX's president said in October that she and her husband would give more shares to some 11- to 17-year-olds: kids in military families overseas, kids in foster care, and kids in certain Texas counties near their home. There's been no public confirmation that those have gone out.

You may have seen that SpaceX shares will go out "every month." Those are for accounts claimed after December 17, the cutoff for the first round. Kids in that group are promised the same two shares yours got, as long as the shares arrive before the year the child turns 18. It isn't two more a month for a child who already has them.

After that, it's only talk. An investor who pushed for these accounts told The New York Times he expects gifts from Amazon, Google, OpenAI, and Nvidia's CEO. He didn't share any amounts, it could be cash instead of stock, and it may not happen.

So I'd leave all of this out of your plans for now. A gift somebody posted about isn't money your child has yet. When shares do arrive, you'll get an email and a message in the app, and they'll be listed under Stock gifts.

At the December 24 close, one SpaceX share was about $155 and one Anthropic share was about $157. Both prices will move, and a few shares won't pay for college on their own.

#thewaystowealthkids

"""+PS+"\n\nR.J. Weiss, CFP®\n\n"+DS
fc="Donated shares generally stay locked for five years or until the year your child turns 18, whichever comes first. They also don't count toward the $5,000 a year family and friends can put in. Which row are your kids in, and did their first two shares show up?"
rep=["No, not under what's been announced. That gift is for children born from 2022 through 2026. A 10-year-old would be in line for the yearly SpaceX share only.",
"No. The program says you can't apply for a stock gift or request one. Once the account is claimed, a stock gift your child qualifies for goes in on its own. The Anthropic co-founder hasn't explained exactly how his will work yet."]
repq=["Does my 10-year-old get the Anthropic share?","Do I have to sign up for each gift?"]
ig="""🎁 If the two SpaceX shares already landed in your child's Trump Account, what they could get next depends mostly on their birth year. Two more gifts have been promised to kids nationwide, and neither one has a date.

Born 2022 to 2026: one Anthropic share, from a co-founder and his wife, plus one SpaceX share a year, from that company's CEO.

Born 2010 to 2021: the yearly SpaceX share only. It has to arrive before the year they turn 18.

Born 2009: probably nothing more. Their cutoff is December 31, and nobody has promised a transfer by then.

"Every month" is easy to misread. Monthly SpaceX transfers are for accounts claimed after December 17. It isn't two more a month for a child who already has them.

Some 11- to 17-year-olds (overseas military families, foster care, parts of Texas) were also promised a second gift from SpaceX's president. There's been no public confirmation that it has gone out.

An investor who pushed for these accounts also says he expects gifts from Amazon, Google, OpenAI, and Nvidia's CEO. That's only talk so far, and it could be cash.

Leave the promised shares out of your plans until they show up under Stock gifts in the app.

#thewaystowealthkids

R.J. Weiss, CFP®

"""+DS
alt="If your kids got the SpaceX shares, here's what could come next, by birth year. Two gifts are promised nationwide and neither has a date: one Anthropic share from a co-founder, and one SpaceX share a year from its CEO. Born 2022 to 2026: 1 Anthropic share and 1 SpaceX share a year. Born 2010 to 2021: 0 Anthropic, 1 SpaceX share a year, which has to arrive before the year they turn 18. Born 2009: 0 of each, with a December 31 cutoff and nothing scheduled. Accounts claimed after December 17, born 2010 to 2026: 2 SpaceX shares in a later round. Some ages 11 to 17 (overseas military families, foster care, parts of Texas): a second gift from SpaceX's president, no delivery confirmed. Only talked about: Amazon, Google, OpenAI, and Nvidia's CEO. Monthly transfers are for newly claimed accounts, not 2 more shares a month."
json.dump(dict(cap=cap,fc=fc,rep=rep,repq=repq,ig=ig,alt=alt),open('caps.json','w'),ensure_ascii=False,indent=1)
open('t/fb.txt','w').write(cap);open('t/ig.txt','w').write(ig)
al=cap+fc+' '.join(rep)+ig+alt
print(len(cap),len(ig),'dash',re.findall('[\u2013\u2014]',al),'banned',re.findall(r'(?i)quietly|crucial|dive|unlock|navigate|free|claim your|here\'s the thing|nobody tells|everyone|that is where|giveaway|prize|\bbonus|worth noting',al))
print('fb sha',hashlib.sha256(cap.encode()).hexdigest())
