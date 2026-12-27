exec(open('head.py').read())
def T3(h,g,rs):
    s='grid-template-columns:'+g
    return '<div class="cd fx">'+(f'<div class="hd" style="{s}">'+''.join(f'<span>{x}</span>' for x in h)+'</div>' if h else '')+''.join(f'<div class="rw {k}" style="{s}">'+''.join(f'<div class="{c}">{x}</div>' for c,x in q)+'</div>' for k,q in rs)+'</div>'
F='twtw-cht-future-stock-gifts-trump-accounts-'+D
TT="If Your Kids Got the SpaceX Shares, Here's What Could Come Next"
g1='236px 142px 178px 1fr'; g2='394px 1fr'
sm=lambda a,b:f'{a}<span class="sb">{b}</span>'
gap='<div style="height:10px;flex:0 0 auto"></div>'
yr='1 <small>a year</small>'
tw('TW-20261227-CHT-NEXTGIFTS',F,TT,'TRUMP ACCOUNTS',
H(80,'If Your Kids Got the','SpaceX Shares, Here\'s','What Could Come Next')+
fr('Promised nationwide: one Anthropic share from a co-founder, and one SpaceX share a year from its CEO. <b>Neither has a date yet.</b>')+
T3(['Born','Anthropic','SpaceX','What to know'],g1,[
('b',[('k','2022 to 2026'),('v big bl','1'),('v big bl',yr),('','These are the only birth years in the <b>Anthropic</b> gift.')]),
('b',[('k','2010 to 2021'),('v big','0'),('v big bl',yr),('','A share has to arrive <b>before the year they turn 18.</b>')]),
('r',[('k','2009'),('v big','0'),('v big rd','0'),('','Their cutoff is <b>December 31,</b> and nothing is scheduled.')])])+gap+
T3(None,g1.replace('236px 142px','394px'),[
('',[('k',sm('Missed the first shares?','Claimed after December 17, born 2010 to 2026')),('v big bl','2'),('','SpaceX shares are promised in <b>a later round.</b> No date yet.')]),
('',[('k',sm('Some ages 11 to 17','A second gift from SpaceX\'s president')),('w2','Overseas military families, foster care, and parts of Texas. <b>No delivery confirmed.</b>')])])+gap+
T3(['Only talked about','What\'s been said'],g2,[
('',[('k','Amazon, Google, OpenAI, and Nvidia\'s CEO'),('','An investor who pushed for the accounts <b>expects gifts.</b> It could be cash, not stock.')])])+
pn('"Every month" isn\'t 2 more shares a month','SpaceX\'s CEO says shares will go out monthly to <b>newly claimed accounts.</b> Kids who got the first 2 aren\'t in those rounds.')+
'<div class="tk"><b>For now:</b> don\'t count on a share until it\'s listed under Stock gifts.</div>'+
fn('Sources: SpaceX releases, Nov. 25 and Dec. 21; posts on X by SpaceX\'s CEO (Nov. 26; Dec. 17, 21, 26), SpaceX\'s president (Oct. 30), and an Anthropic co-founder (Dec. 11); The New York Times; Trump Accounts help center. Checked Dec. 27, 2026.'),
'.w2{grid-column:span 2}.rw{padding:7px 22px;font-size:22px}.rw .k{font-size:28px}.sb{display:block;font-family:Poppins,sans-serif;font-weight:500;font-size:17px;line-height:1.25;color:#5b6478;margin-top:4px}.rw .big{font-size:56px;line-height:1.05;white-space:nowrap}.rw .big small{font-size:25px}.hd{font-size:16px;letter-spacing:1px;padding:9px 22px}.pn{padding:10px 26px 12px;margin-top:10px}.pn .x{font-size:25px}.fr{margin-bottom:11px}.fn{margin:8px 4px 0}.tk{flex:0 0 auto;background:#efece7;border-left:5px solid #293352;border-radius:12px;padding:9px 22px;margin-top:10px;font-size:23px;line-height:1.28;color:#3f4a64}.tk b{color:#293352}')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
