exec(open('head.py').read())
F='twtw-cht-whose-money-trump-account-after-tax-'+D
G='grid-template-columns:minmax(0,1fr) 224px 180px;column-gap:12px'
def row(k,name,note,b,cb): return f'<div class="rw {k}" style="{G}"><div><div class="nm">{name}</div><div class="nt">{note}</div></div><div class="v bl">No tax</div><div class="v {cb}">{b}</div></div>'
tw('TW-20261230-CHT-WHOSE',F,"Is Your Kid's Trump Account Money Taxed, and When?",'TRUMP ACCOUNTS',
H(70,"Is Your Kid's Trump Account",'Money Taxed, and When?')+
fr('<b>Not when it goes in.</b> Your kid pays income tax when it comes out, on everything except what your family added.')+
f'<div class="cd fx"><div class="hd" style="{G}"><span>The money</span><span>Goes in and grows</span><span>Comes out</span></div>'+
row('','The $1,000 from the Treasury','If requested, for kids born 2025 to 2028','Taxed','rd')+
row('','The donated SpaceX shares','Plus other gifts sent through the Treasury','Taxed','rd')+
row('','Money from an employer','Pre-tax, through a workplace program','Taxed','rd')+
row('','Everything the account earns','No matter who put the money in','Taxed','rd')+
row('b','What your family added','Only the dollars put in, not the growth','No tax','bl')+'</div>'+
pn('Say $1,000 goes in and grows to $2,000','<b>If the Treasury or a donor put it in,</b> your kid is taxed on all $2,000 when it comes out. <b>If you did,</b> only on the $1,000 of growth.')+
'<p class="ex">Money generally can\'t come out until the year your kid turns 18. If family added some, each withdrawal is part taxed, part not. <b>Before 59½, the taxed part can also owe a 10% penalty,</b> with exceptions like college.</p>'+
fn('Federal income tax only. Employer money still counts for Social Security and Medicare tax, and some states differ. Family money includes gifts from friends. The $1,000 is for U.S. citizens. Sources: IRS Notice 2025-68, Treasury Decisions 10056 and 10062, IRS Topic 557. Checked December 30, 2026.'),
'''.content{padding-top:24px!important}
.fr{font-size:28px;line-height:1.3;margin:2px 0 16px}
.hd{padding:11px 24px;font-size:22px;letter-spacing:.1px;text-transform:none;align-items:center}
.rw{padding:13px 24px 15px}.nm{font-family:Lora,serif;font-weight:700;font-size:32px;line-height:1.12;color:#293352;white-space:nowrap}.nt{font-size:22px;line-height:1.22;color:#5b6478;margin-top:3px;white-space:nowrap}
.rw .v{font-size:40px;letter-spacing:-.4px;white-space:nowrap}
.ex{flex:0 0 auto;font-size:24px;line-height:1.32;color:#3f4a64;font-weight:500;margin:15px 4px 0}.ex b{color:#293352}
.pn{padding:16px 26px 18px;margin-top:16px}.pn .l{font-size:18px}.pn .x{font-size:28px;line-height:1.28}
.fn{font-size:15px;line-height:1.32;margin:12px 4px 0}''')
json=__import__('json');json.dump(OUT,open('out.json','w'),indent=1)
