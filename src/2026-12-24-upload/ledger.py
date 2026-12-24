import csv,json
P=json.load(open('plan.json'))
R=[('TW-20261223-RER-09','6aa2adc5ff0a8f4d68fcae5b','medicare-savings-programs-pay-part-b','TW','Your State May Pay Your $209.40 Part B Premium in 2027, Through 3 Programs','6b2d74547d6a8c0c228d40ea','','2027-01-03 05:00','REFRESH FULL; RETITLE'),
('TW-20261222-CHT-CY01','','protect-brokerage-transfer-lock-by-firm','TW','Can You Lock Your IRA Against Thieves?','6b2d7455bc1a406ff0bc20c8','','2027-01-03 05:53',0),
('RJ-20261222-CHT-CY03','','protect-security-questions-random-answers','RJ','7 Security Questions to Stop Answering Honestly','6b2d7455780f48bf2a7cf34a','6b2d7455bc1a406ff0bc20c9','2027-01-03 21:20',0),
('RJ-20261222-CHT-CY06','','protect-scam-excuses-click-what-to-do','RJ','6 Excuses Scammers Use to Get You to Click, and What to Do Instead','6b2d7456799bc4be8f3538f7','6b2d7456799bc4be8f3538f8','2027-01-04 18:41',0),
('RJ-20261222-CHT-CY07','','protect-face-id-what-the-bank-receives','RJ','Does Face ID Send Your Photo to Your Bank?','6b2d745617c09749fe178178','6b2d7457799bc4be8f353907','2027-01-07 17:48',0),
('RJ-20261222-CHT-CY08','','consumer-unsubscribe-or-block-email','RJ','When to Skip the "Unsubscribe" Link','6b2d745761e424a9f8b3c182','6b2d745717c09749fe1782b7','2027-01-09 12:30',0),
('RJ-20261222-CHT-CY05','','protect-brokerage-guarantee-exclusions-behavior','RJ','5 Reasons Your Brokerage Might Refuse to Reimburse You After Fraud','6b2d7458bc1a406ff0bc2274','','2027-01-10 12:30',0),
('RJ-20261222-CHT-CY09','','protect-ai-assistant-email-access-limits','RJ','If You Ask AI to Read One Email, What Else Can It See?','6b2d7458bc1a406ff0bc2275','6b2d7458a2e993389502a2ee','2027-01-11 12:30',0),
('RJ-20261222-CHT-CY10','','protect-guest-wifi-device-sort','RJ','Which Devices Belong on Guest Wi-Fi?','6b2d745961e424a9f8b3c1e7','6b2d7459780f48bf2a7cf4da','2027-01-12 12:30',0),
('RJ-20261222-CHT-CY04','','protect-password-manager-safe','RJ','If Someone Hacks Your Password Manager, Can They Read Your Passwords?','6b2d7459780f48bf2a7cf4db','6b2d745a780f48bf2a7cf4dc','2027-01-14 12:30',0),
('RJ-20261223-CHT-WEDDECIDE13','','family-wedding-decisions-before-booking','RJ','13 Money Decisions to Make Before You Book a Wedding','6b2d745a9b795f9a8dbe6e6f','','2027-01-14 17:48','CHAT')]
w=csv.writer(open('2026-12-24-upload-1330.csv','w'));w.writerow('card_id,lineage_id,promise_key,page,task,filename,headline,buffer_post_id,status,status_date,note'.split(','))
B={'TW':[], 'RJ':[]}
for c,l,k,p,h,f,g,t,n in R:
    w.writerow([c,l or c,k,p,'upload-1330',P[c]['file']+'.html',h,f,'SCHEDULED','2026-12-24',f"{n or 'CHAT; RESTRICTED CATEGORY'}; {t} CT; image {P[c]['hex']}"+(f'; IG {g} 30 min later' if g else '')]);B[p].append(f'- {t[5:10]} {h}')
open('../../grok/brief.md','a').write('\n### Added December 24, 1:30 PM run, The Ways To Wealth\n'+'\n'.join(B['TW'])+'\n\n### Added December 24, 1:30 PM run, R.J. Weiss page\n'+'\n'.join(B['RJ'])+'\n')
