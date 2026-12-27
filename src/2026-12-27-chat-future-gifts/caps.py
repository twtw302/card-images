import json,re,hashlib,os
PS="""P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."""
DS="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
cap="""🎁 Your child may have more stock on the way in a Trump Account, even if the two SpaceX shares already showed up. Three gifts have been promised so far, and none of them has a date.

The first is another round of SpaceX shares. It's two shares for each child who missed the December 21 transfer, once a parent or guardian has claimed the account. If your child already has those two, this round isn't for them.

The second one is broader. On November 26, SpaceX's CEO wrote that he'll donate another of his own shares "to all kids in America every year." He hasn't said when that starts, and SpaceX itself hasn't promised to repeat the share it gave.

The third comes from an Anthropic co-founder and his wife. On December 11 they said every child born from 2022 through 2026 will get one of their own Anthropic shares. That's nearly 20 million kids. They haven't given an arrival date or explained the claim rules.

After that, it's only talk. The investor who pushed for these accounts told The New York Times he expects gifts from Amazon, Google, and OpenAI, and he believes Nvidia's CEO will give at some point. He didn't share any amounts. It could be cash instead of stock, and it may not happen.

One line from SpaceX's CEO is easy to misread. He said shares will go out "every month." That's for accounts claimed since the last transfer. It isn't two new shares a month for the same child.

If you haven't claimed your child's account, do that first. For the SpaceX shares, a child born by December 31, 2026 generally has until December 2028. Older teens have less time, because the shares have to arrive before the year they turn 18.

Then leave the promised shares out of your plans. A gift somebody posted about isn't money your child has yet. When shares do arrive, you'll get an email and a message in the app, and they'll be listed under Stock gifts.

One SpaceX share closed at about $155 on December 24. An Anthropic share was near $120 the day that gift was announced. Both prices will move, and a few shares won't pay for college on their own.

#thewaystowealthkids

"""+PS+"\n\nR.J. Weiss, CFP®\n\n"+DS
fc="Donated shares generally stay locked for five years or until the year your child turns 18, whichever comes first. They also don't count toward the $5,000 a year family and friends can put in. Which of these three would your kids be in line for?"
rep=["No, not under what's been announced. That gift is for children born from 2022 through 2026. A 10-year-old with a claimed account would be in line for SpaceX shares only.",
"No. The program says you can't apply for a stock gift or request one. Claim the account, and a gift your child qualifies for goes in on its own. The Anthropic co-founder hasn't explained exactly how his will work yet."]
repq=["Does my 10-year-old get the Anthropic share?","Do I have to sign up for each gift?"]
ig="""🎁 Your child may have more stock on the way in a Trump Account, even if the two SpaceX shares already showed up. Three gifts have been promised so far, and none of them has a date.

1. Two SpaceX shares for each child who missed the December 21 transfer, once a parent or guardian has claimed the account.

2. One more SpaceX share a year. The CEO wrote that he'll donate it from his own shares "to all kids in America every year." He hasn't said when that starts.

3. One Anthropic share for each child born from 2022 through 2026, from a co-founder and his wife.

After that, it's only talk. The investor who pushed for these accounts says he expects gifts from Amazon, Google, and OpenAI, and he believes Nvidia's CEO will give at some point. He didn't share any amounts, and it could be cash.

"Every month" is easy to misread, too. Monthly SpaceX transfers are for accounts claimed since the last one. It isn't two new shares a month for the same child.

If you haven't claimed your child's account, do that first. Then leave the promised shares out of your plans until they show up under Stock gifts.

#thewaystowealthkids

R.J. Weiss, CFP®

"""+DS
alt="3 more stock gifts promised for kids, and who could be next, for Trump Accounts. None has a date. Promised: SpaceX next round, 2 shares, for kids who missed the December 21 transfer once the account is claimed. SpaceX every year, 1 share a year from the CEO's own shares, for all kids in America, no start date. Anthropic, 1 share from a co-founder, for kids born 2022 through 2026. Only talked about: Nvidia's CEO, Amazon, Google, and OpenAI. Monthly transfers are for newly claimed accounts, not 2 shares a month per child."
json.dump(dict(cap=cap,fc=fc,rep=rep,repq=repq,ig=ig,alt=alt),open('caps.json','w'),ensure_ascii=False,indent=1)
open('t/fb.txt','w').write(cap);open('t/ig.txt','w').write(ig)
al=cap+fc+' '.join(rep)+ig+alt
print(len(cap),len(ig),'dash',re.findall('[\u2013\u2014]',al),'banned',re.findall(r'(?i)quietly|crucial|dive|unlock|navigate|free|claim your|here\'s the thing|nobody tells|everyone|that is where|giveaway|prize|\bbonus|worth noting',al))
print('fb sha',hashlib.sha256(cap.encode()).hexdigest())
