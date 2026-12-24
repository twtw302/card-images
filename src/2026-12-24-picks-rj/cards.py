exec(open('../2026-12-24-chat14/head.py').read())
import json
D='2026-12-24';R='RJ-20261224-CHT-'
K=lambda a,b='':f'<span class="k">{a}</span>'+(f'<br>{b}' if b else '')
V=lambda a,b='',c='':f'<span class="v {c}">{a}</span>'+(f'<span class="u">{b}</span>' if b else '')
n=lambda i:f'<div class="n">{i}</div>'
rj(R+'P9','rj-cht-7-account-settings-tax-season-'+D,'7 Account Settings to Check Before Tax Season','TAX SEASON',
H(60,'7 Account Settings to Check','Before Tax Season')+
T('42px 1fr 430px',['','What to check','Where to tap'],[(c,(n(i+1),K(a,b),w)) for i,(c,a,b,w) in enumerate([
('','Your IRS sign-in','Add a passkey, then turn on email alerts for new activity.','<b>IDMe:</b> Sign In &amp; Security, Passkey<br><b>IRS account:</b> Profile, email notifications'),
('','Your state tax account','Codes and alerts go to the phone or email on file.','Your state\'s tax site, profile or settings'),
('','Your tax software','Turn on two-step sign-in.','<b>TurboTax:</b> Intuit Account, Sign in &amp; security, 2-step verification<br><b>Others:</b> look under account or security'),
('do','Your email <i>Do this first</i>','Add a passkey and update your recovery phone.','<b>Gmail:</b> Google Account, Security &amp; sign-in, then Passkeys and Recovery phone'),
('','Your payroll site','Check your address and whether your W-2 comes online or by mail.','Look for Profile or Tax Documents'),
('rx','The bank account for your refund','It should be open and in your name.','The direct deposit line in your tax software, <b>before you file</b>'),
('','Your credit freezes','Make sure all three are still on.','Your Equifax, Experian, and TransUnion accounts, one at a time')])])
+pn('If you only do one today','Make it number 4. <b>Someone who gets into your email can reset the password on many of your other accounts.</b>')
+fn('Menu names can change. Some people sign in to the IRS with Login.gov instead of IDMe. After you file, the IRS can\'t change your refund\'s bank account by phone. Sources: IRS and Publication 5533; Taxpayer Advocate Service; IDMe, Intuit, and Google help pages; Paychex. Checked Dec. 24, 2026.'),'.rw{padding:6px 20px;line-height:1.2}.rw .k{font-size:26px}.rx{background:#fcf2f3}.do{background:#cfe0f2;border-left:8px solid #293352;padding-left:12px!important}.k i{font-family:Poppins,sans-serif;font-style:normal;font-size:17px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:#293352;margin-left:8px;vertical-align:2px}')
rows=[
('b','College merit aid','One school raised its offer after an appeal','$4,000','more','2025'),
('b','College housing','A parent asked for a dorm discount','$3,000','a year','2024'),
('','Satellite TV','Dish: $158.49 down to $108.49 for one year','$50','a month','2023'),
('','Rent','A tenant negotiated the monthly rent','$50','a month','2024'),
('','Cell phone','Verizon, 2 lines: $135 down to $90','$45','off the bill','2024'),
('','Home internet','Spectrum: $65 down to $55','$10','a month','2019'),
('','Late fee and interest','Citi credited back both charges','$101','one time','2025'),
('','Card interest rate','Discover: 20.99% down to 17.24%','3.75','points','2021'),
('','Hospital stay','Asked for a discount for paying cash','10%','off','2010'),
('','Propane','$4.55 a gallon down to $3.80 after a call','75&cent;','a gallon','2014')]
rj(R+'P10','rj-cht-10-bills-cut-by-asking-'+D,'10 Bills People Say They Cut by Asking, and What Each One Saved','USER-REPORTED',
H(54,'10 Bills People Say They Cut by','Asking, and What Each One Saved')+
T('1fr 250px 72px',['What they asked about','What they say it saved','Posted'],[(c,(K(a,b),V(v,u),f'<span class="y">{y}</span>')) for c,a,b,v,u,y in rows])
+pn('Before you call','Ask how long the lower price lasts. <b>The Dish price was good for one year,</b> and part of the Verizon discount ends after 12 months.')
+fn('User-reported: one person\'s report per row, from College Confidential, SatelliteGuys, Blind, Slickdeals, Early-Retirement.org, myFICO Forums, and Hearth.com. Not confirmed with the companies, and your result may be different. Read Dec. 24, 2026.'),
'.rw{padding:3px 22px;line-height:1.16;column-gap:14px}.rw .k{font-size:25px}.rw .v{font-size:35px;white-space:nowrap}.rw .u{font-size:22px;margin-left:8px;white-space:nowrap}.y{font-size:22px;color:#5b6478}.hd{column-gap:14px;padding:9px 22px;font-size:15px}.pn{margin-top:10px;padding:11px 24px 13px}.pn .x{font-size:26px}.fn{margin:8px 4px 4px}')
json.dump(OUT,open('out.json','w'),indent=1)
