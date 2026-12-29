exec(open('base.py').read())
XB='''Alabama|None|16|Under 16|All ages
Alaska|14*|14*|None|None
Arizona|None|None|None|None
Arkansas|None|16|None|Under 21
California|None|16|Under 18|All ages
Colorado|None|16|None|Under 18
Connecticut|None|16|All ages|All ages
Delaware|None|16|Under 18|All ages
Florida|None|None|Under 16|Under 16
Georgia|None|15|Under 16|All ages
Hawaii|None*|16*|Under 18|Under 18
Idaho|None|None|None|None
Illinois|15|16|None|None
Indiana|None|15|None|Under 18
Iowa|None|16|None|None
Kansas|None|16|None|None
Kentucky|None|None|None|None
Louisiana|None|12|Under 12|All ages
Maine|None*|16|Under 16|Under 16
Maryland|None|16|Under 16|Under 16
Massachusetts|None|16|Under 17|All ages
Michigan|None|14|None|Under 18
Minnesota|15|15|None|None
Mississippi|None|16|None|None
Missouri|None|16|None|None
Montana|None|None|None|None
Nebraska|None|None|None|None
Nevada|None|None|None|None
New Hampshire|None|16|Under 16|Under 18
New Jersey|15*|15*|All ages|All ages
New Mexico|None|16|Under 18|Under 18
New York|16|16*|Under 14|All ages
North Carolina|None|None|Under 16|Under 18
North Dakota|None|None|None|Under 18
Ohio|None|16|None|All ages
Oklahoma|None|16|None|None
Oregon|14*|16|Under 16|Under 16
Pennsylvania|16|16*|Under 12|Under 12
Rhode Island|16|16|Under 21|Under 21
South Carolina|None|None|None|None
South Dakota|None|16|None|Under 18
Tennessee|None|16|Under 16|All ages
Texas|None|15|None|None
Utah|8*|16|Under 21|Under 21
Vermont|None|16|None|None
Virginia|None|14*|None|All ages
Washington|None|16|None|None
West Virginia|None|None|Under 15|Under 15
Wisconsin|None|16|None|None
Wyoming|None|None|None|None'''
XB=[l.split('|') for l in XB.split('\n')];assert len(XB)==50
print('16 fast',sum(x[2].startswith('16') for x in XB),'plain no slow',sum(x[1]=='None' for x in XB));print('no slow age',sum(x[1].startswith('None') for x in XB))
NOTE="*Alaska has no e-bike law, so a permit or license can apply, from 14. Hawaii and Maine: 16 with a throttle; Hawaii lets younger kids ride with an adult. New Jersey: you also need a license and registration. New York: fast ones are legal only in New York City. Oregon: 14 is for pedal-only help, 16 with a throttle. Pennsylvania's top speed is 20. Utah: under 14 needs a parent; from May 5, 2027, ages 8 to 15 need an adult or a safety certificate. Virginia: younger with an adult. Helmet 18 means under 18. Cities can add rules. Sources: state laws in effect January 1, 2027; CPSC, April 2026. Checked Dec. 28, 2026."
gs='172px 1fr 1fr 1fr 1fr'
def c_(t):
    t=t.replace('Under ','').replace('All ages','All').replace('None','No').replace('Adult*','15*')
    n=t.startswith('No'); return f'<span style="text-align:center;color:{RD if n else NV};font-weight:{500 if n else 700}">{t}</span>'
def col(q): return '<div class="cd" style="flex:1 1 0">'+f'<div style="display:grid;grid-template-columns:{gs};background:{NV};color:#FAF9F7;font-size:17px;font-weight:700;line-height:1.2;padding:7px 12px 1px"><span></span><span style="grid-column:span 2;text-align:center">Youngest age</span><span style="grid-column:span 2;text-align:center">Helmet under</span></div><div style="display:grid;grid-template-columns:{gs};background:{NV};color:#c9cfdf;font-size:16px;font-weight:600;padding:0 12px 6px"><span>State</span><span style="text-align:center">Slow</span><span style="text-align:center">Fast</span><span style="text-align:center">Slow</span><span style="text-align:center">Fast</span></div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:{gs};align-items:center;padding:0 12px;border-top:1px solid #eeece7;font-size:21px;line-height:1.05;white-space:nowrap"><b style="color:{NV};font-size:21px;letter-spacing:-0.3px">{x[0]}</b>'+''.join(c_(t) for t in x[1:])+'</div>' for x in q)+'</div>'
tw('TW-20261228-CHT-EBIKE','twtw-cht-e-bike-laws-every-state-2027-'+D,'E-Bike Laws in Every State for 2027, and How Old Your Kid Has to Be','FAMILY',
H(56,'E-Bike Laws in Every State for 2027,','and How Old Your Kid Has to Be')+fr('<b>Slow</b> bikes stop helping at 20 mph. <b>Fast</b> ones go to 28. <b style="color:%s">No</b> means no state rule.'%RD)+
'<div style="flex:1;display:flex;gap:14px;min-height:0">'+col(XB[:25])+col(XB[25:])+'</div>'+
pn('My take','<b>An e-bike costs far less than a car. It can also put a 12-year-old in traffic at 20 mph.</b> ER visits from e-bikes hit 59,200 in 2024, up from 26,800 in 2022.')+
fn(NOTE),'.pn{padding:9px 24px 11px;margin-top:10px}.pn .x{font-size:22.5px}.fr{font-size:22px;margin-bottom:9px}.fn{font-size:13.5px;line-height:1.28;margin:7px 4px 4px}.hl{letter-spacing:-1.4px}')
json.dump(OUT,open('out_tw3.json','w'),indent=1)
