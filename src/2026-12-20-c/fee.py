from twpage import page
extra='''
.headline{font-size:72px;margin-bottom:14px}
.rows{display:flex;flex-direction:column;gap:15px;margin:6px 0 18px}
.row{display:flex;gap:16px;align-items:flex-start}
.row .n{flex-shrink:0;margin-top:3px}
.rt{font-family:var(--font-display);font-size:31px;font-weight:700;color:var(--navy);line-height:1.15}
.rt .use{font-family:var(--font-body);font-size:16px;font-weight:600;color:var(--slate);letter-spacing:.6px;text-transform:uppercase;margin-left:10px}
.rd{font-size:23px;color:var(--ink-soft);line-height:1.32}
.rd b{color:var(--navy)}
.strip{display:flex;gap:10px;margin-bottom:6px}
.cell{flex:1;background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;padding:8px 10px 9px;text-align:center}
.cell .v{font-family:var(--font-display);font-size:42px;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums;line-height:1.1}
.cell .c{font-size:17px;color:var(--slate);font-weight:500}
.lbl{font-size:16px;font-weight:700;color:var(--slate);letter-spacing:1.4px;text-transform:uppercase;margin:2px 0 7px}
.payoff{background:var(--navy);border-radius:14px;padding:15px 22px;margin:14px 0 14px}
.payoff .k{font-size:16px;font-weight:700;color:#f0a9b3;letter-spacing:1.4px;text-transform:uppercase;margin-bottom:3px}
.payoff .t{font-size:24px;color:var(--cream);line-height:1.3;font-weight:500}
.quote{background:var(--soft-fill);border-left:5px solid var(--navy);border-radius:12px;padding:10px 20px}
.quote .q{font-family:var(--font-display);font-style:italic;font-size:21px;color:var(--navy);line-height:1.32}
.quote .who{font-size:15px;color:var(--slate);margin-top:3px;font-weight:600}
.src{font-size:14px;color:var(--slate);line-height:1.3;margin:7px 2px 4px}
'''
body='''
<h1 class="headline"><span class="hl">4 Ways Financial Advisors</span><span class="hl">Charge, and What Each</span><span class="hl">One Costs You</span></h1>
<div class="framing">A percent of your assets is the main fee for <b>86% of advisory teams</b>. It is not the only way to pay for advice.</div>
<div class="rows">
<div class="row"><div class="n">1</div><div><div class="rt">Percent of Assets<span class="use">Main fee at 86%</span></div><div class="rd"><b>1% to 1.2% a year</b> under $1 million, 0.8% to 1% past $2 million. The fee grows as your balance grows.</div></div></div>
<div class="row"><div class="n">2</div><div><div class="rt">Flat Fee or Subscription<span class="use">Used by 36%</span></div><div class="rd"><b>$4,500 a year</b> is the median. Same price whatever you have invested.</div></div></div>
<div class="row"><div class="n">3</div><div><div class="rt">Hourly or Project<span class="use">Used by 39%</span></div><div class="rd"><b>$300 an hour</b> is the median. Fits a one-time plan or a second opinion.</div></div></div>
<div class="row"><div class="n">4</div><div><div class="rt">Commission<span class="use">Used by 34%</span></div><div class="rd">No bill from the advisor. The cost is <b>built into the product</b> you buy.</div></div></div>
</div>
<div class="lbl">A 1% fee, in dollars a year</div>
<div class="strip">
<div class="cell"><div class="v">$5,000</div><div class="c">on $500,000</div></div>
<div class="cell"><div class="v">$10,000</div><div class="c">on $1 million</div></div>
<div class="cell"><div class="v">$20,000</div><div class="c">on $2 million</div></div>
</div>
<div class="payoff"><div class="k">The two words that sound alike</div><div class="t">Fee-only: paid only by you. Fee-based: your fee plus possible commissions on what you buy.</div></div>
<div class="quote"><div class="q">"My preference is for flat-fee or retainer models, or hourly if you just have a few specific questions. There are good advisors in every fee model."</div><div class="who">R.J. Weiss, CFP&reg;</div></div>
<div class="src">Shares and medians: The Kitces Report, How Financial Planners Actually Do Financial Planning, 2024 (survey of advisory teams; shares overlap because most use more than one method). AUM ranges: Kitces, 25th to 75th percentile. Dollar strip is 1% times the balance.</div>
'''
open('twtw-rer-advisor-fees-4-ways-2026-12-20.html','w').write(page('4 Ways Financial Advisors Charge, and What Each One Costs You','Retirement',body,extra))
