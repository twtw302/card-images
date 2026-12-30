exec(open('head.py').read())
F='twtw-cht-whose-money-trump-account-after-tax-'+D
G='grid-template-columns:minmax(0,1fr) 206px 142px 142px;column-gap:12px'
def row(k,name,note,tax,a,b,ca='',cb=''):
    return f'<div class="rw {k}" style="{G}"><div><div class="nm">{name}</div><div class="nt">{note}</div></div><div class="tx">{tax}</div><div class="v {ca}">{a}</div><div class="v {cb}">{b}</div></div>'
def block(c,l,h2,rows): return f'<div class="cd fx {c}"><div class="hd" style="{G}"><span class="big">{l}</span><span>{h2}</span><span>Kid keeps,<br>12% bracket</span><span>Kid keeps,<br>22% bracket</span></div>{rows}</div>'
tw('TW-20261230-CHT-WHOSE',F,'Whose Money Belongs in a Trump Account, and What Your Kid Keeps After Tax','TRUMP ACCOUNTS',
H(74,'Whose Money Belongs in a','Trump Account, and What','Your Kid Keeps After Tax')+
fr('Say $1,000 doubles to $2,000, and your kid takes it all out. Here\'s what\'s left after federal tax. <b>It\'s an example, not a forecast.</b>')+
block('own','If it\'s your $1,000','What gets taxed',
 row('','Roth IRA','If your kid has a paycheck','Nothing','$2,000','$2,000')+
 row('','529 plan','If it pays for school','Nothing','$2,000','$2,000')+
 row('','Custodial account','UTMA or UGMA, in stock funds','Growth, at the 0% or 15% rate','$2,000','$1,850')+
 row('r','Trump Account','Your own or a grandparent\'s money','Growth, as regular income','$1,880','$1,780','rd','rd'))+
block('oth','If it\'s someone else\'s $1,000','What gets taxed',
 row('b','Trump Account','The Treasury, an employer, or a donor','All of it, as regular income','$1,760','$1,560','bl','bl')+
 '<div class="cost"><span class="z">$0</span><span>is your cost. The tax is higher, but your kid is still ahead.</span></div>')+
pn('How I\'d use it','<b>Say yes to other people\'s money.</b> For yours, try the others first.')+
'<p class="ex"><b>Before 59½,</b> the taxed part of a Trump Account can owe 10% more, with exceptions like college. <b>Starting the year they turn 18,</b> your kid can convert it to a Roth IRA and pay the tax in a low-income year.</p>'+
fn('Single filer, 2027 rates, no state or yearly dividend tax. The 0% gains rate ends at $51,050 of taxable income. Roth IRA and Trump Account money is taken after 59½. Sources: IRS Notice 2025-68, Rev. Proc. 2026-35, Topics 313, 451, and 557. Checked Dec. 30, 2026.'),
'''.content{padding-top:20px!important}.fr{font-size:25px;margin-bottom:12px}
.hd{padding:7px 22px 8px;line-height:1.15;align-items:center;font-size:16px;letter-spacing:.6px;text-transform:none}.hd .big{font-family:Lora,serif;font-size:27px;letter-spacing:0}
.hd span:nth-child(n+3){text-align:right}
.rw{padding:6px 22px 7px}.nm{font-family:Lora,serif;font-weight:700;font-size:28px;line-height:1.1;color:#293352}.nt{font-size:20px;line-height:1.2;color:#5b6478;margin-top:2px;white-space:nowrap}
.tx{font-size:21px;line-height:1.2}.rw .v{font-size:39px;letter-spacing:-.5px;text-align:right}
.oth{margin-top:12px}.oth .hd{background:#3e74b4;color:#fff}
.cost{display:flex;align-items:center;gap:18px;padding:3px 22px 10px;background:#e3ecf5;font-size:24px;font-weight:500;line-height:1.22;color:#293352}
.cost .z{font-family:Lora,serif;font-weight:700;font-size:54px;line-height:1;color:#3e74b4}
.pn{padding:12px 26px 14px;margin-top:12px}.pn .x{font-size:26px}
.ex{flex:0 0 auto;font-size:23px;line-height:1.28;color:#3f4a64;font-weight:500;margin:11px 4px 0}.ex b{color:#293352}
.fn{font-size:14.5px;line-height:1.3;margin:8px 4px 6px}''')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
