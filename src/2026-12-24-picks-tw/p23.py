exec(open('head.py').read())
D='2026-12-24'
V=lambda a,s=30,c='':f'<span class="v {c}" style="font-size:{s}px">{a}</span>'
i6=10000*.0551/2; s4=10000*(1.04**.5-1); sn=10000*(1.0043**.5-1); print(i6,s4,sn)
tw('P2','twtw-cht-i-bond-by-december-31-vs-savings-'+D,'$10,000 in an I Bond by December 31 vs. a Savings Account','SAVINGS',
H(61,'$10,000 in an I Bond by','December 31 vs. a Savings Account')+
T('186px 1fr 1fr',['','I bond','Savings account'],[
('hi',('<b>First 6 months on $10,000</b>',V('$276',60,'bl')+'<br>at 5.51% a year, for bonds bought through April 30',V('$198',60)+'<br>if your bank pays 4.00%, or $21 at the 0.43% national average')),
('',('<b>After that</b>','Resets every 6 months. You get inflation <b>plus 1.40% for the life of the bond</b>','Your bank can change the rate any day')),
('r',('<b>Taking it out</b>','<b class="rd">Locked for 12 months</b>','Any time')),
('',('<b>Cost to leave early</b>','Before 5 years, you lose the last 3 months of interest','Usually none')),
('',('<b>State and local income tax</b>','None','Taxed in most states')),
('',('<b>Federal income tax</b>','Can wait until you cash it in','Due every year')),
('b',('<b>Fits</b>','Savings you won\'t touch for at least a year','Your emergency fund and bills coming in 2027'))])
+pn('Why December 31 matters','Each person can buy <b>$10,000 a year.</b> A December purchase uses your 2026 limit, and a new $10,000 opens January 1. Buying $10,000 or less in all? <b>There\'s no rush.</b> The same rate runs through April 30.')
+fn('The purchase counts when the bond posts to your account, so leave a few days. The 4.00% is an example. Interest is rounded, before tax. Sources: U.S. Treasury I bond rate chart, effective Nov. 1, 2026; FDIC national savings rate, Dec. 2026; 31 CFR Parts 359 and 363. Checked Dec. 24, 2026.'),
'.rw{padding:8px 22px;line-height:1.22}.rw.hi{align-items:start;padding-top:14px}.rw.hi>div:first-child{padding-top:18px}.rw .v{line-height:1.05}.hd{font-size:20px;letter-spacing:.6px;text-transform:none}')
W=[('Michigan',13.73,15.00),('Rhode Island',16,17),('Virginia',12.77,13.75),('Maine',15.10,15.70),('Washington',17.13,17.73),('New Jersey',15.92,16.48),('Colorado',15.16,15.71),('Connecticut',16.94,17.48),('Arizona',15.15,15.65),('California',16.90,17.40),('Vermont',14.42,14.91),('Minnesota',11.41,11.87),('South Dakota',11.85,12.30),('Ohio',11.00,11.40),('Montana',10.85,11.20),('Nebraska',15.00,15.26)]
W=[(a,b,c,round((c-b)*40,2)) for a,b,c in W]; assert W==sorted(W,key=lambda x:-x[3]); assert len(W)==16
for w in W: print(w, round(w[3]*52,2))
r=''.join(f'<div class="q {"t" if i<3 else ""}"><b>{a}</b><span>${b:.2f}</span><strong>${c:.2f}</strong><div class="ba"><i style="width:{w/50.8*262:.0f}px"></i><em>+${w:.2f}</em></div></div>' for i,(a,b,c,w) in enumerate(W))
tw('P3','twtw-cht-16-states-minimum-wage-january-2027-'+D,'16 States Raise Their Minimum Wage on January 1, 2027, State by State','PAY',
H(57,'16 States Raise Their Minimum Wage','on January 1, 2027, State by State')+
'<div class="cd"><div class="hd qh"><span>State</span><span>2026</span><span>2027</span><span>More in a 40-hour week</span></div>'+r+'</div>'+
pn('Full time, all year','Someone working full time at the minimum gets about <b>$2,640 more in Michigan</b> and $540 more in Nebraska, before tax.')+
fn('Weekly raise is the hourly raise times 40, before tax. New York has no general increase on January 1, and Alaska\'s next one is July&nbsp;1,&nbsp;2027. Some cities and counties are higher. Tipped, youth, and small-employer rates can differ. Sources: state labor departments; Economic Policy Institute. Checked Dec. 24, 2026.'),
'.q,.qh{display:grid;grid-template-columns:200px 116px 130px 1fr;column-gap:14px;align-items:center;padding:0 22px}.qh{padding:10px 22px}.q{flex:1;border-top:1px solid #e5e2dc;font-size:23px;color:#3f4a64;font-variant-numeric:tabular-nums}.q b{color:#293352;font-weight:600}.q strong{font-family:Lora,serif;font-size:29px;color:#293352}.ba{display:flex;align-items:center;gap:12px}.ba i{display:block;height:22px;background:#4E84C4;border-radius:0 5px 5px 0}.ba em{font-style:normal;font-family:Lora,serif;font-weight:700;font-size:26px;color:#293352}.q.t{background:#f3f5f9}.pn{margin-top:12px;padding:11px 24px 13px}')
