from lib import *
def step(i,a,b,w=300,f=26): return row(f'52px {w}px 1fr',[f'<div class="lo" style="font-size:38px;color:#A51C30">{i}</div>',f'<div class="lo" style="font-size:{f}px;line-height:1.14">{a}</div>',b],None)
# 17 burnout
B=[('K-12 teachers','57%','feel burned out, RAND, 2026'),('Correctional officers','57%','had symptoms, study of 103 officers, 2022'),('Nurses','53%','in the past two years, Nurse.com, 2026'),('Paramedics','52%','work-related burnout, national EMS study, 2025'),('Therapists','52%','in the past year, SimplePractice, 2023'),('Emergency doctors','49.8%','at least one symptom, AMA, 2025'),('Urologists','49.5%','at least one symptom, AMA, 2025'),('Cancer doctors','49.3%','at least one symptom, AMA, 2025'),('EMTs','46%','work-related burnout, national EMS study, 2025'),('Family doctors','45%','at least one symptom, AMA, 2025'),('Lawyers','42%','of the time, on average, Bloomberg Law, 2024'),('College workers','35%','always or very often, Gallup, 2022')]
rj('12-jobs-burnout-runs-high','12 Jobs Where Burnout Runs High, and What Workers Reported','.gr{font-size:21.5px;height:56px}.p{font-family:var(--font-display);font-weight:700;font-size:33px;color:#A51C30;text-align:right}',
pill('Work & pay')+H('12 Jobs Where Burnout Runs High,','and What Workers Reported',s=57)+fr('For comparison, <b class="b">29%</b> of all full-time U.S. workers say they feel it very often or always.')
+gt(*[row('300px 118px 1fr',[f'<div class="nm" style="font-size:24px">{a}</div>',f'<div class="p">{b}</div>',c],51.5) for a,b,c in B])
+pay('What these jobs share','People who need you right now, too few coworkers, and little say over the day.')
+tk('What burnout is','Exhaustion, distance from the job, and feeling less effective, from long-term stress at work. The WHO does not class it as a medical condition.')
+sr('Not a ranking. Each survey asked a different question. Years are when results came out. The officer survey was taken in 2020 and included supervisors, the EMS survey in 2022. All workers: Gallup, third quarter 2026.'))
# 18 store brands
S=[('Bread','Great Value (Walmart)','Flowers Foods','Dave\'s Killer Bread'),('Bread','L\'Oven Fresh (ALDI)','Flowers Foods','Dave\'s Killer Bread'),
('Berry cereal','Great Value (Walmart)','Post','Malt-O-Meal'),('Berry cereal','Millville (ALDI)','Post','Malt-O-Meal'),('Berry cereal','Amazon Grocery','Post','Malt-O-Meal'),
('Chicken fried rice','Trader Joe\'s','Ajinomoto','Ling Ling, Tai Pei'),('Canned tuna','Trader Joe\'s','Tri-Union Seafoods','Chicken of the Sea'),
('Salad kits','Marketside (Walmart)','Dole Fresh Vegetables','Dole'),('Bagged salads','Little Salad Bar (ALDI)','Dole Fresh Vegetables','Dole'),
('Snack mix','Good & Gather (Target)','John B. Sanfilippo','Fisher nuts'),('Shredded cheese','Good & Gather (Target)','Great Lakes Cheese','packs Borden'),('Shredded cheese','Happy Farms (ALDI)','Great Lakes Cheese','packs Borden'),
('Cottage cheese','Great Value (Walmart)','Saputo','Frigo, Stella'),('Croutons','Kroger','Sugar Foods','Fresh Gourmet'),('Frozen shrimp','Kroger','AquaStar','AquaStar'),('Frozen shrimp','Great Value (Walmart)','Beaver Street (BSF)','Sea Best')]
assert len(S)==16
C='1fr 1.25fr 2.1fr'
rj('16-store-brands-name-brand-makers','16 Store-Brand Foods, and the Name-Brand Company Behind Each','.gr{font-size:21px;line-height:1.16}.gr small{display:block;font-size:17px;color:#5b6478;font-weight:500}',
pill('Everyday money')+H('16 Store-Brand Foods, and the','Name-Brand Company Behind Each',s=54)+fr('Recall notices name the company responsible. That is how we know.')
+gt(row(C,['Food','Store brand','Made, packed, or imported by'],32,'hd'),*[row(C,[nm(a.replace('&','&amp;')),b.replace('&','&amp;'),f'<div><b class="b">{c}</b>, {d}</div>'],40) for a,b,c,d in S])
+pay('Same company does not mean same recipe','Compare the <b>ingredient list</b> and the <b>unit price</b>. Those are the two things you can check in the aisle.')
+tk('Try this once','Swap one item a trip. If nobody at home notices, keep the cheaper one.')
+sr('FDA and USDA recall notices, 2021 to December 2026. Each covers certain products and dates, and stores change suppliers. A recall here is a source, not a warning. Most are over. Bread and cereal recalls are from December 2026.'))
# 19 costco
def tg(a,t,b): return row('190px 1fr',[f'<div class="lo" style="font-size:{44 if len(a)<9 else 34}px;line-height:1.05;color:#A51C30">{a}</div>',f'<div><div class="lo" style="font-size:28px">{t}</div>{b}</div>'])
rj('costco-price-tags-codes','Costco Price Tags, and What Every Code Means','.gr{font-size:23.5px;line-height:1.3;padding-top:15px!important;padding-bottom:15px!important}',
pill('Everyday money')+H('Costco Price Tags,','and What Every Code Means',s=66)+fr('No clearance signs. Longtime members read the last two digits instead.')
+gt(tg('.99','Regular price','Not on sale. It will likely be there next trip.'),tg('.49 .79 .89','Often a limited-time deal','Look for an end date on the sign. Not every one is a sale.'),tg('.97','Marked down','Usually the store\'s own clearance. It can still drop if it sits.'),tg('.88 .00','Manager\'s special','Often a return, a floor model, or the last few. Look it over first.'),tg('<span style="font-size:80px;line-height:.6;display:inline-block;transform:translateY(16px)">*</span>','Not coming back','A star in the top corner usually means it will not be restocked, at least for now.'))
+pay('A tag worth stopping for','<b>.97 with a star.</b> Marked down and not being reordered. If you already use it, this is the time to buy.')
+tk('Paid full price last week?','Costco may refund the difference if its own price drops within 30 days. Ask at the membership counter, or online for a Costco.com order.')
+sr('These codes come from members and employees. Costco does not publish them, and they can vary by warehouse. Price adjustment policy checked Dec. 2026. Exclusions apply.'))
# 20 rights
R=[('Talk about your pay','With coworkers, at most private employers. A rule against it is usually illegal.'),('Overtime on a salary','A salary alone does not end it. Under $684 a week, most salaried workers still get it.'),('Pay for work off the clock','If you can earn overtime, early setup, after-hours email, and working through lunch usually count.'),('Changes for a disability','At 15 or more employees, unless it is an undue hardship. Mental health counts.'),('Job-protected leave','Up to 12 unpaid weeks, at 50 or more employees, after a year and 1,250 hours.'),('Keep your health plan','COBRA, usually 18 months, at 20 or more employees. You pay the full cost.'),('Pregnancy and pumping','Adjustments at 15 or more employees, and a private space that is not a bathroom.'),('Report a safety hazard','OSHA keeps your name from your employer if you ask.'),('Notice before a mass layoff','60 days, at 100 or more employees, when enough jobs are cut.'),('No payback for asking','Punishing you for using most of these rights is its own violation.')]
rj('10-employee-rights','10 Employee Rights Most Workers Don\'t Know They Have','.gr{font-size:21.3px;line-height:1.2;padding-top:5.5px!important;padding-bottom:5.5px!important}.gt{margin-bottom:9px}.pay{padding:11px 22px;font-size:24px}.tk{font-size:22.5px}',
pill('Work & pay')+H('10 Employee Rights Most Workers','Don\'t Know They Have',s=56)+fr('All ten are federal. Your state may give you more.')
+gt(*[step(i+1,a,b,290,25) for i,(a,b) in enumerate(R)])
+pay('Before you raise it','Write down <b>dates, hours, and names</b>. Keep a copy somewhere other than your work laptop.')
+tk('Who to contact, at no cost','Wages and leave: Labor Department. Disability and pregnancy: EEOC. Safety: OSHA. Pay talk: NLRB. Some deadlines are as short as <b>30 days</b>.')
+sr('U.S. Department of Labor, EEOC, NLRB, and OSHA. Checked Dec. 22, 2026. Each law has exceptions, including for supervisors and government workers.'))
# 21 password
import math
pw=[('Password123!','The classic',4,'4 seconds','#A51C30'),('YankeesFan','A favorite team',31,'31 seconds','#A51C30'),('Y@nk33sFan','Swap in symbols',120,'2 minutes','#A51C30'),('YankeesFan1986','Add a year',14400,'4 hours','#8a94ad'),('Y@nk33sFan1986!','All of the above',120*86400,'4 months','#8a94ad'),('Four random words','Picked by a generator, not by you',3.15e10,'Centuries','#3e74b4')]
b=lambda x: f'<div class="pw"><div><div class="mo">{x[0]}</div><div class="s">{x[1]}</div></div><div class="tr"><i style="width:{max(6,math.log10(x[2])/10.5*100):.0f}%;background:{x[4]}"></i></div><div class="lo" style="font-size:30px;text-align:right;color:{x[4] if x[4]!="#8a94ad" else "#293352"}">{x[3]}</div></div>'
rj('how-long-your-password-lasts','How Long Your Password Would Last, and What to Use Instead','.pw{display:grid;grid-template-columns:320px 1fr 170px;gap:16px;align-items:center;height:78px;padding:0 20px;border-top:1px solid #ebe8e2}.pw:first-child{border:none}.mo{font-size:26px;font-weight:700;color:#293352}.s{font-size:18.5px;color:#5b6478}.tr{height:30px;background:#f3f5f9;border-radius:5px}.tr i{display:block;height:100%;border-radius:5px}.gr{font-size:22.5px;line-height:1.26}',
pill('Security')+H('How Long Your Password Would','Last, and What to Use Instead',s=59)+fr('Against software making 10,000 guesses a second on a stolen file.')
+gt(*[b(x) for x in pw])
+'<p style="font-size:23px;line-height:1.3;margin:0 0 10px;text-align:center;color:#293352">Swapping an <b>a</b> for an <b>@</b> bought about a minute and a half. <b>Length bought the rest.</b></p>'
+gt(step(1,'Turn on a passkey','You sign in with your face, fingerprint, or PIN. There is no password to steal.'),step(2,'Use a password manager','It makes a long, different password for every account and remembers them for you.'),step(3,'Add an app code','An authenticator app is stronger than a text, and a text is better than nothing.'))
+pay('Start with one account','Your <b>email</b>. Anyone who gets in can reset almost everything else.')
+sr('Estimates from zxcvbn, an open-source password tester. Faster attacks shrink every time shown. Bars use a log scale. These examples are public now, so do not use them.'))
# 22 upkeep
U='''Tesla 1080 4575;Buick 1265 4450;Lincoln 1160 4800;Chevrolet 1230 4950;Toyota 1475 4750;Nissan 1500 5000;Ford 1275 5300;Hyundai 1345 5435;Mazda 1750 5240;Honda 1800 5200;Kia 1850 5200;Lexus 1850 5300;Jeep 1250 6150;Dodge 1260 6250;Chrysler 2050 5500;Cadillac 1205 6700;Acura 1850 6100;Genesis 1545 6450;Volkswagen 1300 6700;Infiniti 1470 6650;GMC 1870 6300;Subaru 2000 6490;Ram 1900 7160;Mini 1820 8500;Volvo 2140 9035;BMW 1895 9570;Audi 2400 9350;Mercedes-Benz 3565 10200;Porsche 5400 13100'''
U=[(x.rsplit(' ',2)[0],int(x.split()[-2]),int(x.split()[-1])) for x in U.split(';')]; assert len(U)==29 and [a+b for _,a,b in U]==sorted(a+b for _,a,b in U)
C='44px 180px 1fr 120px'
def ur(i,x):
    t=x[1]+x[2]
    return row(C,[f'<div class="lo" style="font-size:19px">{i}</div>',nm(x[0]),f'<div style="display:flex;height:17px"><i style="width:{x[1]/185:.1f}%;background:#293352"></i><i style="width:{x[2]/185:.1f}%;background:#8fb0dc"></i></div>',n(f'${t:,}','blu' if i<=5 else 'red' if i>=26 else '')],26.4)
rj('29-car-brands-upkeep-cost','29 Car Brands Ranked by Their 10-Year Upkeep Cost','.gr{font-size:21.5px}.num{font-size:22.5px}.gt{margin-bottom:9px}.kk{display:flex;justify-content:center;gap:28px;font-size:18.5px;font-weight:600;color:#3f4a64;margin:0 0 9px}.kk i{display:inline-block;width:24px;height:14px;border-radius:3px;margin-right:8px}',
pill('Cars')+H('29 Car Brands Ranked by','Their 10-Year Upkeep Cost',s=56)
+'<div class="kk"><span><i style="background:#293352"></i>Years 1 to 5</span><span><i style="background:#8fb0dc"></i>Years 6 to 10</span><span>Cheapest first</span></div>'
+gt(*[ur(i+1,x) for i,x in enumerate(U)])
+pay('Before you buy one that is 5 years old','Most of the bill is still ahead. A BMW averages <b>$1,895</b> in years 1 to 5, then <b>$9,570</b> in years 6 to 10.')
+sr('Consumer Reports 2026 Auto Surveys, updated Dec. 3, 2026. What members paid for maintenance, tires, and repairs. Crash repairs not counted.'))
exec(open('b2.py').read())
