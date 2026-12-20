from wrap import card
css='''
.headline{font-size:52px;margin-bottom:10px;}
.sec{font-size:17px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:var(--slate);margin:4px 0 8px 4px;}
.sg{display:flex;flex-direction:column;gap:8px;margin-bottom:14px;}
.s{display:grid;grid-template-columns:52px 1fr;align-items:center;background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:var(--shadow-card);padding:11px 18px;}
.s .n{font-family:var(--font-display);font-size:36px;font-weight:700;color:var(--navy);}
.s .t{font-size:24px;font-weight:600;color:var(--navy);line-height:1.2;}
.s .w{display:block;font-size:19px;font-weight:400;color:var(--ink-soft);margin-top:2px;line-height:1.25;}
.eg{display:grid;grid-template-columns:1fr 1fr;gap:8px 10px;margin-bottom:12px;}
.e{display:flex;justify-content:space-between;align-items:center;background:#fff;border:1px solid var(--hairline);border-radius:12px;padding:9px 16px;}
.e .nm{font-size:22px;font-weight:600;color:var(--navy);}
.e .r{font-family:var(--font-display);font-size:24px;font-weight:700;color:#3e74b4;background:#e3ecf5;border-radius:99px;padding:1px 14px;}
.bl{background:var(--navy);border-radius:14px;padding:13px 22px;margin-bottom:8px;display:flex;align-items:center;gap:20px;}
.bl .big{font-family:var(--font-display);font-size:44px;font-weight:700;color:var(--cream);white-space:nowrap;}
.bl .x{font-size:21px;color:var(--cream);line-height:1.3;font-weight:500;}
'''
signs=[("You never pay to get the job","No fee for training, equipment, or a starter kit"),
("No check to deposit and send money back","A real employer never asks you to forward part of a payment"),
("No crypto to unlock tasks or earnings","Paying in to get paid is the mark of a task scam"),
("They interview you before asking for ID or bank details","Tax forms and direct deposit come after a real hire"),
("Contact comes from a company email","Not a surprise text, WhatsApp, or Telegram message")]
emp=[("Amazon","A+"),("BELAY","A+"),("CVS Pharmacy","A+"),("Liveops","A+"),("Sutherland","A+"),("Concentrix","A-"),("Teleperformance","A-"),("TELUS International","A-"),("TTEC","A-"),("Working Solutions","A-")]
s=''.join(f'<div class="s"><span class="n">{i+1}</span><span class="t">{a}<span class="w">{b}</span></span></div>' for i,(a,b) in enumerate(signs))
e=''.join(f'<div class="e"><span class="nm">{a}</span><span class="r">{b}</span></div>' for a,b in emp)
body=f'''<span class="pill">Don't get taken &middot; Remote work</span>
<h1 class="headline"><span class="hl">5 Signs a Work-From-Home Job Is Real,</span><span class="hl">and 10 Employers Rated A- or Better</span></h1>
<div class="sec">The 5 signs, from the FTC's job scam warnings</div>
<div class="sg">{s}</div>
<div class="sec">10 companies that hire remote workers, with their BBB rating</div>
<div class="eg">{e}</div>
<div class="bl"><span class="big">$501M</span><span class="x">reported lost to job scams and fake employment agencies in 2024, up from $90M in 2020 (FTC)</span></div>
<p class="src">Sources: FTC consumer alerts, 2025 and 2026; FTC fraud data, March 2025. BBB ratings as listed Dec. 2026; ratings change, so check before you apply. Apply only through the company's own careers page.</p>
'''
open('rj-rer-wfh-signs-real-employers-2026-12-20.html','w').write(card('5 Signs a Work-From-Home Job Is Real',css,body))
