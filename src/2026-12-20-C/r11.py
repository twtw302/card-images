from wrap import card
css='''
.headline{font-size:62px;}
.hero{display:flex;align-items:center;gap:22px;background:var(--navy);border-radius:16px;padding:14px 26px;margin-bottom:14px;}
.hero .v{font-family:var(--font-display);font-size:64px;font-weight:700;color:var(--cream);line-height:1;}
.hero .t{font-size:22px;color:#dfe3ec;line-height:1.3;}
.at{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:var(--shadow-card);overflow:hidden;margin-bottom:12px;}
.ar{display:grid;grid-template-columns:1.25fr 0.8fr 1.9fr;align-items:stretch;}
.ar+.ar{border-top:1px solid var(--hairline);}
.ar>div{padding:14px 14px;display:flex;flex-direction:column;justify-content:center;font-size:22px;line-height:1.2;color:var(--ink-soft);}
.ah>div{background:var(--wash);font-size:15px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:var(--navy);padding:9px 14px;}
.an{font-weight:700;color:var(--navy)!important;}
.an small{font-weight:500;font-size:17px;color:var(--slate);}
.ay{font-family:var(--font-display);font-weight:700;font-size:30px!important;color:var(--red)!important;text-align:right;align-items:flex-end;font-variant-numeric:tabular-nums;}
.af b{color:var(--navy);}
.af{background:#f3f6fa;}
'''
rows=[("Grammarly Pro","$30 a month","$360","Grammarly Free","Basic fixes and tone, 100 AI prompts"),
("Adobe Acrobat Standard","$24.99 a month","$300","Adobe Acrobat Reader","View, fill, sign, comment. No editing"),
("Zoom Pro","$16.99 a month","$204","Zoom Basic","Meetings end at 40 minutes"),
("LifeLock Select","$14.99 a month","$180","Weekly credit reports","Free from all 3 bureaus. You do the checking"),
("Spotify Premium","$12.99 a month","$156","Spotify Free","Ads, no downloads, less control of order"),
("Microsoft 365 Personal","$9.99 a month","$120","Microsoft 365 on the web","Web and mobile apps, 5 GB of storage"),
("Dropbox Plus","$9.99 a month","$120","Google Drive","15 GB, shared with Gmail and Photos"),
("1Password","$3.99 a month, yearly","$48","Bitwarden Free","Unlimited passwords on unlimited devices")]
r=''.join(f'<div class="ar"><div class="an">{a}<small>{b}</small></div><div class="ay">{c}</div><div class="af"><b>{d}</b>{e}</div></div>' for a,b,c,d,e in rows)
body=f'''<span class="pill">Everyday money &middot; Subscriptions</span>
<h1 class="headline"><span class="hl">8 Paid Apps With a Free Option,</span><span class="hl">Ranked by What You'd Save</span></h1>
<div class="hero"><span class="v">$1,487</span><span class="t">a year for all 8 at today's U.S. prices.<br>Each one has a free option. Here's what it gives up.</span></div>
<div class="at"><div class="ar ah"><div>Paid app</div><div style="text-align:right;align-items:flex-end">A year</div><div>The free option</div></div>{r}</div>
<p class="src">Prices: each company's own U.S. price page, monthly billing times 12 (1Password is sold yearly only), before tax and promotions; rows rounded to the dollar. Several cost less billed yearly or with ads. Checked Dec. 20, 2026; Spotify and Microsoft pages dated late October.</p>
'''
open('rj-rer-paid-apps-free-options-2026-12-20.html','w').write(card('8 Paid Apps With a Free Option',css,body))
