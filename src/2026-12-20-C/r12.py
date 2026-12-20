from wrap import card
css='''
.headline{font-size:60px;}
.pl{display:flex;flex-direction:column;gap:10px;margin-bottom:12px;}
.pb{display:grid;grid-template-columns:1fr 1.15fr;background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:var(--shadow-card);overflow:hidden;}
.pq{background:var(--wash);padding:13px 18px;font-size:23px;font-weight:600;color:var(--navy);line-height:1.22;display:flex;align-items:center;gap:12px;}
.pq .n{font-family:var(--font-display);font-size:34px;font-weight:700;color:var(--red);min-width:26px;}
.pa{padding:11px 18px;display:flex;flex-direction:column;justify-content:center;}
.pa .s{font-family:var(--font-display);font-size:25px;font-weight:700;color:var(--navy);line-height:1.15;}
.pa .w{font-size:20px;color:var(--ink-soft);line-height:1.25;margin-top:2px;}
.bl{background:var(--navy);border-radius:14px;padding:13px 22px;margin-bottom:8px;}
.bl .x{font-size:22px;color:var(--cream);line-height:1.3;font-weight:500;}
'''
rows=[("Someone opened an account in my name","The FTC's identity theft site","Report it and get step-by-step recovery advice"),
("I want to see what's on my credit report","Annual Credit Report","Free weekly reports from Equifax, Experian, and TransUnion. Reports, not scores"),
("A state may be holding money in my name","MissingMoney","A search of participating states, run by the state treasurers' group"),
("I lost money to a scam, or saw one","The FTC's ReportFraud site","Report scams, fraud, and bad business practices"),
("Telemarketers keep calling","National Do Not Call Registry","Register your number and report unwanted sales calls"),
("My bank or card company won't fix it","The CFPB complaint form","Sent to the company, which generally responds in 15 days"),
("I may qualify for a benefit I don't know about","The federal Benefit Finder","Where the old federal benefits site now sends you")]
r=''.join(f'<div class="pb"><div class="pq"><span class="n">{i+1}</span><span>{q}</span></div><div class="pa"><span class="s">{s}</span><span class="w">{w}</span></div></div>' for i,(q,s,w) in enumerate(rows))
body=f'''<span class="pill">Everyday money &middot; Official help</span>
<h1 class="headline"><span class="hl">7 Official Websites to Save,</span><span class="hl">Sorted by the Problem You Have</span></h1>
<p class="framing">Find the problem on the left. The official site that handles it is on the right.</p>
<div class="pl">{r}</div>
<div class="bl"><div class="x">Get to each one through the agency's own home page. Lookalike sites buy search ads on exactly these names.</div></div>
<p class="src">Sources: FTC, the three credit bureaus' joint site, NAUPA, CFPB, and the federal benefits portal. Checked Dec. 20, 2026.</p>
'''
open('rj-rer-official-sites-by-problem-2026-12-20.html','w').write(card('7 Official Websites to Save',css,body))
