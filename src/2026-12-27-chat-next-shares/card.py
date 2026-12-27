exec(open('head.py').read())
sec=lambda x,c:f'<div style="background:{c};color:#FAF9F7;font-size:18px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:9px 22px;flex:0 0 auto">{x}</div>'
r=lambda k,a,b,c='':f'<div class="rw {k}" style="grid-template-columns:262px 1fr"><div class="k {c}">{a}</div><div>{b}</div></div>'
def T3(h,rs,vc):
    g='grid-template-columns:'+('290px 130px 1fr' if 'big' in vc else '290px 214px 1fr')
    return '<div class="cd'+(' fx' if 'big' not in vc else ' fx')+'" style="margin-top:'+('0' if 'big' in vc else '9')+'px"><div class="hd" style="'+g+'">'+''.join(f'<span>{x}</span>' for x in h)+'</div>'+''.join(f'<div class="rw {k}" style="{g}"><div class="k {c}">{a}</div><div class="{vc} {c}">{b}</div><div>{d}</div></div>' for k,a,b,d,c in rs)+'</div>'
F='twtw-cht-next-spacex-shares-who-gets-'+D
tw('TW-20261227-CHT-NEXT2',F,'Who Gets the Next SpaceX Shares (and What to Do If Your Kid Missed the First)','TRUMP ACCOUNTS',
'<div class="brk"><span class="b">BREAKING NEWS</span><span class="d">December 27, 2026</span></div>'+H(64,'Who Gets the Next SpaceX','Shares (and What to Do If','Your Kid Missed the First)')+
fr('Announced Saturday night: <b>2 shares for each child</b> whose Trump Account was claimed after the first transfer. <b>No date has been set.</b>')+
T3(['Account was claimed','New shares','Where that leaves you'],[
('','By December 17','0','Already got 2 shares on December 21.',''),
('b','December 18 or later','2','Next in line. Nothing else to sign up for.','bl'),
('','Not claimed yet','0','Not in line until a parent or guardian claims the account.','')],'v big')+
T3(['Your child was born in','Deadline','What has to happen by then'],[
('r','2009','Dec. 31, 2026','Shares have to be in the account. No date is set, so don\'t count on it.','rd'),
('','2010','Dec. 31, 2027','Shares have to be in the account.',''),
('','2011','Dec. 31, 2028','Shares have to be in the account.',''),
('','2012 to 2026','December 2028','The account has to be claimed.','')],'v')+
'<div class="cd fx" style="margin-top:9px">'+''.join(f'<div class="rw" style="grid-template-columns:40px 1fr"><div class="n">{i}</div><div>{x}</div></div>' for i,x in enumerate(['<b>Make sure the claim is finished.</b> Opened isn\'t the same as claimed.','<b>Watch for an email and an app message.</b> Then look under Stock gifts.'],1))+'</div>'+
pn('Nobody can speed this up','<b>You can\'t request these shares.</b> Skip any text that says you can.')+
fn('Deadlines are for children born by December 31, 2026, who don\'t have the shares yet. Shares must be deposited before the year a child turns 18. Two shares were worth about $310 at the December 24 close. Sources: U.S. Treasury; SpaceX release, Dec. 21, and CEO post on X, Dec. 26; Trump Accounts help center. Checked Dec. 27, 2026.'),
'.rw{padding:5px 22px}.n{width:34px;height:34px;font-size:19px}.rw .k{font-size:26px}.rw .v{font-size:27px;white-space:nowrap}.rw .big{font-size:46px;line-height:1.16}.rw .big.bl{font-size:60px}.content{padding-top:0!important}.brk{flex:0 0 auto;background:#A51C30;color:#FAF9F7;margin:0 -48px 12px;padding:12px 52px 13px;display:flex;align-items:center;justify-content:space-between}.brk .b{font-weight:700;font-size:50px;line-height:1.05;letter-spacing:2px}.brk .d{font-weight:700;font-size:31px;line-height:1.05}.hd{font-size:16px;letter-spacing:1px;padding:9px 22px}.pn{padding:12px 26px 14px;margin-top:9px}.fr{margin-bottom:12px}')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
