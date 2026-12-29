exec(open('head.py').read())
F='twtw-cht-spacex-shares-wednesday-or-2028-'+D
def tb(h,cols,rs):
    g='grid-template-columns:'+cols
    return '<div class="cd fx" style="margin-top:10px"><div class="hd" style="'+g+'">'+''.join(f'<span>{x}</span>' for x in h)+'</div>'+''.join(f'<div class="rw {k}" style="{g}">'+''.join(f'<div class="{c}">{x}</div>' for c,x in q)+'</div>' for k,q in rs)+'</div>'
tw('TW-20261229-CHT-WED',F,'What to Do by Wednesday If Your Kid Missed the First SpaceX Shares','TRUMP ACCOUNTS',
'<div class="brk"><span class="b">NEXT DEPOSIT</span><span class="d">Wednesday, December 30</span></div>'+
H(78,'What to Do by Wednesday','If Your Kid Missed','the First SpaceX Shares')+
fr('The Treasury secretary said Monday that accounts claimed since the first round will get <b>2&nbsp;shares each on Wednesday.</b>')+
tb(['Where the account stands today','What to do'],'404px 1fr',[
('b',[('q','Not claimed yet'),('','<b>Claim it today.</b> No cutoff was given. Round one closed 4 days before its deposit.')]),
('',[('q','Claimed Dec. 18 to 28'),('','Nothing. 2 shares expected Wednesday.')]),
('',[('q','Already has the 2 shares'),('','Nothing. This round doesn\'t add more.')])])+
tb(['Child was born in','Latest date','The account has to be'],'218px 276px 1fr',[
('r',[('k yr rd','2009'),('v wed rd','Wednesday'),('','<b>Claimed.</b> The shares have to be in by Dec. 31, and no other deposit is scheduled.')]),
('',[('k','2010'),('v','Dec. 31, 2027'),('','Claimed, with the shares in it.')]),
('',[('k','2011'),('v','December 2028'),('','Claimed, with the shares in it.')]),
('',[('k','2012 to 2026'),('v','December 2028'),('','Claimed. The shares can follow.')])])+
pn('How to claim it','<b>Use the official app or website.</b> A parent or guardian verifies who they are and accepts the terms.')+
fn('For children born by December 31, 2026, who don\'t have the shares yet. Opened automatically isn\'t the same as claimed. After Wednesday, no later deposit has a date. Shares must be deposited before the year a child turns 18. Sources: U.S. Treasury release, Dec. 21, and Treasury secretary, Dec. 28; SpaceX release, Dec. 21; IRS. Checked December 29, 2026.'),
'.rw{padding:8px 22px;column-gap:14px}.rw .k{font-size:27px}.rw .v{font-size:29px;white-space:nowrap}.rw .yr{font-size:50px}.rw .wed{font-size:50px;letter-spacing:-1px}.rw .q{font-weight:700;color:#293352;font-size:23px}.content{padding-top:0!important}.brk{flex:0 0 auto;background:#A51C30;color:#FAF9F7;margin:0 -48px 14px;padding:12px 52px 13px;display:flex;align-items:center;justify-content:space-between}.brk .b{font-weight:700;font-size:44px;line-height:1.05;letter-spacing:2px}.brk .d{font-weight:700;font-size:33px;line-height:1.05}.hd{font-size:16px;letter-spacing:1px;padding:9px 22px;column-gap:14px}.pn{padding:13px 26px 15px;margin-top:11px}.fr{margin-bottom:4px}.fn{margin:10px 4px 14px}')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
