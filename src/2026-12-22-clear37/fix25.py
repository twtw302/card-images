import json,glob,re
log=[]
def H(slug,pairs):
    f=glob.glob(f'h/*{slug}*.html')[0]; s=open(f).read()
    for a,b in pairs:
        assert a in s,(slug,a); s=s.replace(a,b)
        for src in('b1.py','b2.py','b3.py'):
            t=open(src).read()
            if a in t: open(src,'w').write(t.replace(a,b))
    open(f,'w').write(s)
H('stores-senior-discount',[('sale items included','with free Rewards')])
H('restaurants-publish',[('Show your card','Link AARP to rewards account'),('Discount in Writing for 2026','Discount in Writing'),("Papa John's",'Papa Johns')])
H('11-airports',[('so your trip will differ.','so your trip will differ. Gaps use unrounded fares.')])
H('inheritance-1-5',[('Some families face every cost below.','Each cost below is one some families face.')])
H('20-percent-down',[("at today's 7.15% average 30-year rate","at a 7.15% 30-year rate")])
H('why-rich',[("at today's 7.15%","at a 7.15% rate")])
C=json.load(open('caps.json'))
def K(k,fld,a,b):
    v=C[k]; assert a in v[fld],(k,a); v[fld]=v[fld].replace(a,b)
    if fld=='body':
        for x in('text','igtext'):
            if v.get(x): v[x]=v[x].replace(a,b)
s='rj-rer-stores-senior-discount-2026'
K(s,'r1','Walgreens is the exception on this list, since the discount runs through a myWalgreens account.','Walgreens and Michaels are the exceptions to plan for. Both discounts run through a no-cost rewards account.')
K(s,'body','with 10% off every day at 55, sale items included.','with 10% off every day at 55, once you have its no-cost Rewards account.')
r='rj-rer-restaurants-publish-senior-discount'
K(r,'body','We kept only the 12 chains where the chain or AARP has it in writing.','These 12 chains have it in writing, from the chain or from AARP.')
for x in('body','fc','r1','r2','alt'): C[r][x]=C[r][x].replace("Papa John's",'Papa Johns')
for x in('text','igtext'):
    if C[r].get(x): C[r][x]=C[r][x].replace("Papa John's",'Papa Johns')
K('twtw-rer-state-fortunes-by-industry','body','That second group is the part of the Forbes list that surprised me most.','That second group is the surprising part of the Forbes list.')
K('twtw-rer-20-percent-down-or-invest','body',"At today's 7.15% mortgage rate, that bar","At a 7.15% mortgage rate, the average on December 17, that bar")
K('twtw-rer-why-rich-borrow-buy-homes','body','The average 30-year rate is 7.15%.','The average 30-year rate was 7.15% on December 17.')
K('rj-rer-12-phone-numbers','body',"own site this week","own site in late December")
json.dump(C,open('caps.json','w'),ensure_ascii=False,indent=1)
