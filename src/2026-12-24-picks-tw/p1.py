exec(open('head.py').read())
D='2026-12-24'
PX=154.91
two=round(PX*2); three=round(PX*3)
print(PX*2,PX*3,1000+PX*2,250+PX*2)
g=lambda x:f'<div class="bd">{x}</div>'
def rows(q,s,c=''): return ''.join(f'<div class="rw {c}" style="grid-template-columns:{s}">'+''.join(f'<div>{x}</div>' for x in r)+'</div>' for r in q)
S1='172px 1fr 84px 140px'; S2='262px 1fr 92px'
V=lambda a,c='':f'<span class="v {c}">{a}</span>'
A='<div class="cd fx"><div class="hd" style="grid-template-columns:'+S1+'"><span>Born</span><span>What should be in there</span><span class="r">Any ZIP</span><span class="r">Qualifying ZIP</span></div>'+rows([
 (V('2025 or 2026'),'<b>$1,000 from the Treasury</b> if you requested it, plus 2 donated SpaceX shares',V('$1,310'),V('$1,310')),
 (V('2016 to 2024'),'2 donated SpaceX shares. Add <b>$250</b> if your ZIP\'s median income* is $117,300 or less',V('$310'),V('$560','bl')),
 (V('2009 to 2015'),'2 donated SpaceX shares. Add <b>1 more</b> if your ZIP\'s median income* is $57,000 or less',V('$310'),V('$465','bl')),
],S1)+'</div>'
P='<div class="cd" style="margin-top:12px"><div class="hd" style="grid-template-columns:1fr">Extra by state or city, on top of the amounts above</div>'+g('In accounts now')+rows([
 ('<b>Montana</b>','Born 2023 or 2024','<b>$1,000</b>'),
 ('<b>Indiana</b>','Born 2023 or 2024, in most ZIP codes**','<b>$250</b>'),
 ('<b>Brooklyn,</b> ZIP 11234','Ages 2 to 8','<b>$250</b>'),
 ('<b>Brooklyn,</b> ZIP 11213','Born 2019 to 2026','<b>$185</b>'),
 ('<b>San Francisco</b>','Born 2016 to 2024','<b>$100</b>')],S2,'b2')+g('Announced, no deposit confirmed yet')+rows([
 ('<b>Connecticut</b>','Under 10, ZIP median income below $150,000','<b>$250</b>'),
 ('<b>Oklahoma</b>','Up to 50,000 active accounts, from early 2027','<b>$250</b>'),
 ('<b>Hawaii</b>','Foster youth ages 11 to 17','<b>$250</b>'),
 ('<b>Micron\'s areas</b>','Certain counties in CA, CO, ID, MN, NY, TX, and VA','<b>$250</b>')],S2,'g2')+'</div>'
tw('P1','twtw-cht-trump-account-by-age-and-place-'+D,"What Should Be in Your Kid's Trump Account, by Age and Where You Live",'FAMILY',
H(57,"What Should Be in Your Kid's Trump","Account, by Age and Where You Live")+A+P+
pn('No shares yet?','The 2 SpaceX shares only go to <b>claimed</b> accounts. Kids born 2012 to 2026 have until December 2028. <b>Born 2009 to 2011?</b> Shares must land before the year your child turns 18. For 2009, it starts January 1.')+
fn('Shares valued at the Dec. 23, 2026 close of $154.91 each, rounded. The price changes daily. Cash is shown as deposited, before market gains or losses. Some third shares may still be arriving, due by the end of 2026. The $1,000 is for U.S. citizens born 2025 to 2028. One Anthropic share for each child born 2022 to 2026 is pledged and not counted. *Median family income. Kids living on military bases also got the $250. **ZIP median family income of $150,000 or less. Sources: Treasury; SpaceX; Invest America; IRS; state and donor announcements. Checked Dec. 24, 2026.'),
'.content{padding:18px 44px 0}.rw{padding:4px 18px;font-size:22px;line-height:1.2;column-gap:12px}.rw .v{font-size:27px;white-space:nowrap}.hd{padding:8px 18px;font-size:16px;letter-spacing:.8px;column-gap:12px;align-items:end;line-height:1.2}.r,.rw .v{}.cd .rw>div:last-child,.hd .r{text-align:right}.cd.fx .rw>div:nth-child(3){text-align:right}.cd.fx .rw{padding:7px 18px}.bd{background:#e9ecf3;color:#293352;font-size:17px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:4px 18px;border-top:1px solid #e5e2dc}.rw b{font-weight:600}.rw>div:last-child b{font-family:Lora,serif;font-weight:700;font-size:25px}.pn{margin-top:12px;padding:10px 22px 12px}.pn .x{font-size:26px;line-height:1.22}.pn .l{margin-bottom:2px}.fn{margin:7px 4px 2px;font-size:14.5px;line-height:1.28}')
