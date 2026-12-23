import slots
from slots import N
K={'RER-20 mort15':'At this week\'s average rates','RER-01 roth':'For 2027, the most you can give','RER-08 carins':'Your liability limit is the most','RJ RER-02 dnc':'If sales calls keep coming','POINTS12':'','accident':'','amazon':'Amazon now ships you','sapphire':"Chase's own Sapphire",'CTC':'The Child Tax Credit on the return you file','bracket':'The 2027 limits are set','myss':'my Social Security','medicare':'Every amount on this card is now a 2027','spouse13':'When a spouse dies, the only money','spousal':'If you work before full retirement age in 2027','trust':'A revocable trust only skips','raise':'A $6,000 raise on a','richest':'25 Richest','trump7':'7 Times a Trump','traps':'Common Investment Traps','fund':'Best Single Fund','order':'Where to Put Your Money First','invop':'pinions','credits':'Starting in Tax Year 2026'}
for k,s in K.items():
    if not s: continue
    m=[(n['channelService'],n['status'],n['dueAt'][:16],n['text'][:50].replace('\n',' ')) for n in N.values() if s in n['text'] or s in str(n['assets'])]
    print(k,m)
for n in N.values():
    if n['status']=='draft': print('DRAFT',n['channelService'],n['dueAt'],n['text'][:90].replace('\n',' '))
for n in N.values():
    if 'travel' in n['text'][:300].lower() and '2027' in n['text'][:400]: print(n['dueAt'],n['text'][:100])
