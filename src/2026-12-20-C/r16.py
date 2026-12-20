from wrap import card
d=[("1","Austin, TX",85.3,74.0),("2","Raleigh, NC",77.8,78.1),("3","Seattle, WA",45.2,63.1),("4","Charlotte, NC",62.7,73.0),("5","Tampa, FL",51.9,77.1),("6","Phoenix, AZ",47.7,74.6),("7","Jacksonville, FL",67.2,66.3),("8","Orlando, FL",76.0,59.7),("9","Houston, TX",63.1,60.6),("9","Nashville, TN",62.5,61.5)]
css='''
.headline{font-size:60px;}
.lg{display:flex;justify-content:center;gap:28px;font-size:19px;font-weight:600;color:var(--navy);margin-bottom:8px;}
.sw{display:inline-block;width:18px;height:18px;border-radius:4px;vertical-align:-3px;margin-right:8px;}
.bt{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:var(--shadow-card);padding:6px 18px;margin-bottom:12px;}
.br{display:grid;grid-template-columns:250px 1fr 150px;align-items:center;gap:12px;padding:7px 0;}
.br+.br{border-top:1px solid var(--hairline);}
.mn{font-size:22px;font-weight:700;color:var(--navy);white-space:nowrap;}
.mn i{font-style:normal;color:var(--slate);font-weight:600;display:inline-block;width:34px;}
.bars{display:flex;flex-direction:column;gap:4px;}
.bar{height:25px;border-radius:5px;display:flex;align-items:center;justify-content:flex-end;padding-right:8px;font-size:17px;font-weight:700;color:#fff;}
.ph{background:#8996A0;}
.we{background:#4E84C4;}
.tag{font-size:19px;font-weight:700;text-align:center;border-radius:99px;padding:4px 8px;}
.tj{background:#e3ecf5;color:#2f5f99;}
.tn{background:#eceef0;color:#4a5560;}
.tb{background:var(--warm);color:var(--navy);}
.med{background:var(--warm);border-left:5px solid var(--navy);border-radius:12px;padding:12px 20px;margin-bottom:10px;}
.med .x{font-size:22px;color:var(--navy);line-height:1.3;}
'''
rows=''
for rk,m,p,w in d:
    diff=w-p
    tag=('<span class="tag tj">Jobs and pay</span>' if diff>=5 else '<span class="tag tn">Newcomers</span>' if diff<=-5 else '<span class="tag tb">Both</span>')
    rows+=f'<div class="br"><div class="mn"><i>{rk}</i>{m}</div><div class="bars"><div class="bar ph" style="width:{p}%">{p:.1f}</div><div class="bar we" style="width:{w}%">{w:.1f}</div></div>{tag}</div>'
body=f'''<span class="pill">Everyday money &middot; Moving</span>
<h1 class="headline"><span class="hl">10 Boomtowns, and Whether</span><span class="hl">Jobs or Newcomers Drove It</span></h1>
<p class="framing">LendingTree's top 10 metros for growth, 2023 to 2024, split by <b>what grew most</b>.</p>
<div class="lg"><span><span class="sw ph"></span>People and housing score</span><span><span class="sw we"></span>Work and earnings score</span></div>
<div class="bt">{rows}</div>
<div class="med"><div class="x"><b>Newcomers</b> means population, people moving in, and new homes. <b>Jobs and pay</b> means workforce, unemployment, and median earnings. Neither score measures what a home costs there.</div></div>
<p class="src">Source: LendingTree, 2026 boomtowns study of the 50 largest metros (updated Aug. 24, 2026; scores out of 100). Tags are our grouping: a score 5 or more points higher. Seattle also ranked first on business and economy. Checked Dec. 20, 2026.</p>
'''
open('rj-rer-boomtowns-jobs-vs-newcomers-2026-12-20.html','w').write(card('10 Boomtowns, Jobs or Newcomers',css,body))
