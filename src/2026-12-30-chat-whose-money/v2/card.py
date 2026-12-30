exec(open('head.py').read())
F='twtw-cht-whose-money-trump-account-after-tax-'+D
G='grid-template-columns:minmax(0,1fr) 232px 208px;column-gap:14px'
def row(k,name,note,a,b,ca,cb): return f'<div class="rw {k}" style="{G}"><div><div class="nm">{name}</div><div class="nt">{note}</div></div><div class="v {ca}">{a}</div><div class="v {cb}">{b}</div></div>'
def step(t,x,c=''): return f'<div class="st {c}"><div class="s1">{t}</div><div class="s2">{x}</div></div>'
tw('TW-20261230-CHT-WHOSE',F,'Which Money in Your Kid\'s Trump Account Gets Taxed, and When','TRUMP ACCOUNTS',
H(76,'Which Money in Your Kid\'s','Trump Account Gets','Taxed, and When')+
'<div class="lab">Which money</div>'+
f'<div class="cd fx"><div class="hd" style="{G}"><span>Who put it in</span><span>What they put in</span><span>What it earned</span></div>'+
row('b','You, family, or friends','Already taxed before it went in','Not taxed','Taxed','bl','rd')+
row('','The Treasury','The $1,000 for kids born 2025 to 2028','Taxed','Taxed','rd','rd')+
row('','An employer','Through a workplace program','Taxed','Taxed','rd','rd')+
row('','A donor or a state','Like the donated SpaceX shares','Taxed','Taxed','rd','rd')+'</div>'+
'<div class="lab">When</div>'+
'<div class="steps">'+step('Goes in','No tax for your kid')+step('Stays in','No tax each year')+step('Comes out','Taxed as income','out')+'</div>'+
'<p class="ex">Money generally can\'t come out until the year they turn 18, and each withdrawal is a mix of taxed and untaxed money. <b>Before 59½, the taxed part can also owe a 10% penalty,</b> with exceptions like college.</p>'+
pn('Is their money still worth taking?','<b>Yes. More of it gets taxed, but it cost you nothing.</b> For my own money, I\'d look at a 529 or a Roth IRA first.')+
fn('Federal income tax. The $1,000 is for U.S. citizens and has to be requested. Donor and state money means gifts sent through the Treasury. Sources: IRS Notice 2025-68, Treasury Decision 10056, IRS Topic 557. Checked December 30, 2026.'),
'''.content{padding-top:22px!important}
.lab{flex:0 0 auto;font-size:19px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#5b6478;margin:10px 2px 7px}
.hd{padding:10px 24px;font-size:19px;letter-spacing:.2px;text-transform:none;align-items:center}
.rw{padding:9px 24px 11px}.nm{font-family:Lora,serif;font-weight:700;font-size:31px;line-height:1.12;color:#293352}.nt{font-size:22px;line-height:1.2;color:#5b6478;margin-top:2px;white-space:nowrap}
.rw .v{font-size:38px;letter-spacing:-.4px;white-space:nowrap}
.steps{flex:0 0 auto;display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}
.st{background:#fff;border:1px solid #e5e2dc;border-top:4px solid #3e74b4;border-radius:12px;padding:9px 20px 12px}.st.out{border-top-color:#A51C30;background:#fcf2f3}
.s1{font-family:Lora,serif;font-weight:700;font-size:30px;color:#293352;line-height:1.15}.s2{font-size:23px;font-weight:500;color:#3e74b4;line-height:1.25}.st.out .s2{color:#A51C30;font-weight:700}
.ex{flex:0 0 auto;font-size:24px;line-height:1.3;color:#3f4a64;font-weight:500;margin:11px 4px 0}.ex b{color:#293352}
.pn{padding:13px 26px 15px;margin-top:13px}
.fn{font-size:15px;line-height:1.32;margin:9px 4px 6px}''')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
