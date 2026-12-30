from chrome import *
H={}
sg=lambda n,h,t:f'<div class="sg"><i>{n}</i><div><b>{h}</b><span>{t}</span></div></div>'
do=lambda n,h,t:f'<div class="do"><i>{n}</i><p><b>{h}</b> {t}</p></div>'
H['RJ-20261230-CHT-KIDSSN']=rj("5 Signs Someone Is Using Your Child's Social Security Number, and What to Do","Don't get taken",""".content{padding:8px 44px 0}.pill{margin:4px 0 6px}
.headline{font-size:58px;letter-spacing:-1.4px;margin-bottom:12px}
.lb{font-size:17px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;margin:0 0 6px 4px}.lb.r{color:var(--red)}.lb.b{color:var(--blue)}
.card{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 8px 22px rgba(41,51,82,.06)}
.sgs{padding:4px 20px;border-left:7px solid var(--red);margin-bottom:14px}
.sg{display:flex;align-items:center;gap:18px;padding:7px 0;border-top:1px solid var(--hairline)}.sg:first-child{border-top:0}
.sg i{font-family:var(--font-display);font-style:normal;font-weight:700;font-size:50px;line-height:1;color:var(--red);width:40px;text-align:center;flex-shrink:0}
.sg b{display:block;font-family:var(--font-display);font-size:29px;line-height:1.12;color:var(--navy)}
.sg span{display:block;font-size:22px;line-height:1.22;color:var(--ink-soft)}
.dos{padding:4px 20px;border-left:7px solid var(--bluefill);margin-bottom:14px}
.do{display:flex;gap:16px;align-items:center;padding:7px 0;border-top:1px solid var(--hairline)}.do:first-child{border-top:0}
.do i{font-style:normal;font-weight:700;font-size:23px;color:#fff;background:var(--blue);width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.do p{font-size:22px;line-height:1.24;color:var(--ink-soft)}.do p b{color:var(--navy);font-size:26px;letter-spacing:-.3px}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:14px;padding:12px 22px;color:var(--cream);margin-bottom:8px}
.pan .h{font-family:var(--font-display);font-size:27px;font-weight:700;margin-bottom:4px}
.pan .g{display:grid;grid-template-columns:1fr 1.25fr;gap:2px 20px;font-size:22px;line-height:1.3}
""",'<h1 class="headline"><span class="hl">5 Signs Someone Is Using</span><span class="hl">Your Child&rsquo;s Social Security</span><span class="hl">Number, and What to Do</span></h1>'
'<div class="lb r">The signs</div><div class="card sgs">'
+sg(1,'A bill collector contacts you','About an account in your child&rsquo;s name that you never opened')
+sg(2,'A benefit gets turned down','The number is already in use for health coverage or food help')
+sg(3,'The IRS writes to your child','About unpaid tax, maybe from a job someone else worked')
+sg(4,'Your e-filed tax return is rejected','Child already claimed. Rule out a typo, an ex, or your teen&rsquo;s own return')
+sg(5,'Your child is denied a student loan','Bad credit, from bills your child never ran up')
+'</div><div class="lb b">What to do, in order</div><div class="card dos">'
+do(1,'Look for a credit file.','Ask Equifax, Experian, and TransUnion for a manual search. Kids under 18 usually have none.')
+do(2,'Close the fake accounts.','Get it in writing that your child isn&rsquo;t responsible, then have the bureaus remove them.')
+do(3,'Freeze your child&rsquo;s credit at all three.','No charge. You make the request for a child under 16. At 16 or 17, they can.')
+do(4,'Report it to the FTC.','Use its identity theft site and give every detail you have.')
+'</div><div class="pan"><div class="h">Before you give a school the number, ask</div><div class="g"><span>Why do you need it?</span><span>Can you use a different ID instead?</span><span>How will you protect it?</span><span>Would the last four digits work?</span></div></div>'
'<p class="src">Sources: FTC, How To Protect Your Child From Identity Theft; IRS, identity theft guidance (sign 4).</p>')
if __name__=='__main__':
    for k,v in H.items(): open(f'h/{k}.html','w').write(v)
