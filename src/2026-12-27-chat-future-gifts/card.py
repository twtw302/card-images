exec(open('head.py').read())
def T3(sec,h,g,rs,vc='v big'):
    s='grid-template-columns:'+g
    return f'<div class="cd fx"><div class="hd" style="{s}">'+''.join(f'<span>{x}</span>' for x in h)+'</div>'+''.join(f'<div class="rw {k}" style="{s}">'+''.join(f'<div class="{c}">{x}</div>' for c,x in q)+'</div>' for k,q in rs)+'</div>'
F='twtw-cht-future-stock-gifts-trump-accounts-'+D
TT='3 More Stock Gifts Promised for Kids, and Who Could Be Next'
g1='292px 148px 1fr'; g2='292px 1fr'
sm=lambda a,b:f'{a}<span class="sb">{b}</span>'
tw('TW-20261227-CHT-NEXTGIFTS',F,TT,'TRUMP ACCOUNTS',
H(80,'3 More Stock Gifts','Promised for Kids,','and Who Could Be Next')+
fr('These go into Trump Accounts. <b>None of the three has a date yet.</b>')+
T3(0,['Promised','Shares','Who gets it'],g1,[
('b',[('k',sm('SpaceX, next round','From the company and its CEO')),('v big bl','2'),('','Kids who <b>missed the December 21 transfer,</b> once the account is claimed.')]),
('b',[('k',sm('SpaceX, every year','From the CEO\'s own shares')),('v big bl','1 <small>a year</small>'),('','<b>"All kids in America,"</b> the CEO wrote. He hasn\'t said when it starts.')]),
('b',[('k',sm('Anthropic','From a co-founder\'s own shares')),('v big bl','1'),('','Kids <b>born from 2022 through 2026.</b> No arrival date given.')])])+
'<div style="height:12px;flex:0 0 auto"></div>'+
T3(0,['Only talked about','What\'s been said'],g2,[
('',[('k','Nvidia\'s CEO'),('','An investor who pushed for the accounts believes he\'ll give <b>"in the fullness of time."</b>')]),
('',[('k','Amazon, Google, and OpenAI'),('','The same investor <b>expects</b> them to give. No amounts, and it could be cash.')])])+
pn('"Every month" isn\'t 2 shares a month','SpaceX\'s CEO says shares will go out monthly to <b>newly claimed accounts.</b> A child gets those 2 shares once.')+
'<div class="tk"><b>Do this now:</b> finish claiming the account. Don\'t count a promised share as savings until it shows up under Stock gifts.</div>'+
fn('Sources: SpaceX releases, Nov. 25 and Dec. 21; SpaceX CEO posts on X, Nov. 26 and Dec. 17, 21, and 26; Anthropic co-founder post on X, Dec. 11; The New York Times, December 2026; Trump Accounts help center. Checked Dec. 27, 2026.'),
'.rw{padding:10px 22px;font-size:22px}.rw .k{font-size:27px}.sb{display:block;font-family:Poppins,sans-serif;font-weight:500;font-size:17px;line-height:1.25;color:#5b6478;margin-top:4px}.rw .big{font-size:58px;line-height:1.05;white-space:nowrap}.rw .big small{font-size:25px}.hd{font-size:16px;letter-spacing:1px;padding:9px 22px}.pn{padding:13px 26px 15px;margin-top:12px}.pn .x{font-size:25px}.fr{margin-bottom:13px}.tk{flex:0 0 auto;background:#efece7;border-left:5px solid #293352;border-radius:12px;padding:12px 22px;margin-top:12px;font-size:23px;line-height:1.28;color:#3f4a64}.tk b{color:#293352}')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
