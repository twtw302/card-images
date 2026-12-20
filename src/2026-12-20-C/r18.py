from wrap import card
css='''
.headline{font-size:68px;margin-bottom:18px;}
.ol{display:flex;flex-direction:column;gap:11px;margin-bottom:14px;}
.o{display:grid;grid-template-columns:60px 1fr;align-items:center;background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:var(--shadow-card);padding:14px 24px;}
.o .n{font-family:var(--font-display);font-size:44px;font-weight:700;color:var(--red);}
.o .t{font-size:29px;font-weight:500;color:var(--navy);line-height:1.28;}
.tk{background:var(--blush,#f5eeec);border-left:5px solid var(--navy);border-radius:12px;padding:14px 24px;margin-bottom:8px;}
.tk .l{font-size:17px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:var(--slate);}
.tk .x{font-family:var(--font-display);font-size:31px;font-weight:700;color:var(--navy);line-height:1.2;margin-top:4px;}
'''
ops=["A paid-off car is one of the most underrated status symbols in America.",
"A six-month emergency fund is a status symbol nobody can see.",
"One of the best things money can buy is the ability to say, &ldquo;I don't need this job.&rdquo;",
"A boring investment portfolio is one of the most underrated signs of financial maturity.",
"One of the best financial status symbols is a calendar you control.",
"Having enough cash that a broken furnace is annoying instead of financially devastating is a form of wealth.",
"A house you can comfortably afford is a bigger flex than the biggest house the bank will approve."]
o=''.join(f'<div class="o"><span class="n">{i+1}</span><span class="t">{t}</span></div>' for i,t in enumerate(ops))
body=f'''<span class="pill">Everyday money &middot; My view</span>
<h1 class="headline"><span class="hl">7 Bold Money Opinions</span><span class="hl">I'd Defend Most</span></h1>
<div class="ol">{o}</div>
<div class="tk"><div class="l">The theme under all 7</div><div class="x">Financial freedom is often hardest to see from the outside.</div></div>
'''
open('rj-rer-bold-money-opinions-7-2026-12-20.html','w').write(card('7 Bold Money Opinions',css,body))
