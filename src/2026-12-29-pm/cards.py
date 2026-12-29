F='<img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt="">'
DIS='<div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer></div></body></html>'
V=":root{--navy:#293352;--red:#A51C30;--cream:#FAF9F7;--slate:#5b6478;--ink-soft:#3f4a64;--hairline:#e5e2dc;--wash:#e9ecf3;--warm:#efece7;--bluet:#e3ecf5;--blue:#3e74b4;--bluefill:#4E84C4;--red-tint:#fcf2f3;--font-display:'Lora',Georgia,serif;--font-body:'Poppins',system-ui,sans-serif}*{margin:0;padding:0;box-sizing:border-box}\nbody{width:1080px;height:1350px;background:var(--cream);font-family:var(--font-body);-webkit-font-smoothing:antialiased}\n.rj-face{width:58px;height:58px;border-radius:50%;object-fit:cover;flex-shrink:0;box-shadow:0 0 0 2px var(--cream),0 0 0 3px var(--hairline)}\n.footer::before{content:'';width:72px;height:1px;background:var(--hairline);margin-bottom:6px}\n"
TWB=V+""".container{height:100%;display:flex;flex-direction:column;overflow:hidden;border:8px solid var(--navy);background:radial-gradient(circle at 90% 2%,rgba(41,51,82,0.09),transparent 380px),radial-gradient(circle at 2% 100%,rgba(41,51,82,0.07),transparent 400px),linear-gradient(180deg,#fbfaf8 0%,var(--cream) 100%)}
.top-bar,.footer{flex-shrink:0}
.content{flex:1;min-height:0;padding:24px 48px 0 48px;display:flex;flex-direction:column}
.top-bar{background:linear-gradient(180deg,#2d3859 0%,var(--navy) 100%);padding:19px 52px;display:flex;justify-content:space-between;align-items:center}
.top-bar-brand{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--cream)}
.top-bar-hashtag{font-size:18px;font-weight:700;color:#9aa2b5;text-transform:uppercase;letter-spacing:3.5px}
.footer{margin-top:auto;padding:6px 52px 14px 52px;display:flex;flex-direction:column;align-items:center;gap:4px}
.footer-main{display:flex;align-items:center;gap:20px}
.footer-text{font-size:24px;font-weight:600;color:var(--navy)}
.footer-div{color:var(--slate);font-size:22px}
.footer-text sup{font-size:55%}
.footer-disclaimer{font-size:13px;color:#8a8f9c;text-align:center}
.headline{font-family:var(--font-display);font-size:70px;font-weight:700;color:var(--navy);line-height:1.02;letter-spacing:-1.8px;margin:0 0 8px -2px}
.headline .hl{display:block;white-space:nowrap}
.framing{font-size:24px;color:var(--ink-soft);line-height:1.3;margin-bottom:14px}.framing b{color:var(--navy)}
"""
BB=""".card{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 22px rgba(41,51,82,0.06)}
.lbl{font-size:15px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:16px;padding:13px 22px;color:var(--cream)}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:6px 2px 6px}
"""
RJB=V+""".container{height:100%;display:flex;flex-direction:column;overflow:hidden;border:8px solid var(--red);background:radial-gradient(circle at 88% 4%,rgba(41,51,82,0.06),transparent 320px),radial-gradient(circle at 4% 98%,rgba(165,28,48,0.035),transparent 340px),linear-gradient(180deg,#fbfaf8 0%,var(--cream) 100%)}
.masthead{flex-shrink:0;background:linear-gradient(180deg,#af2236 0%,var(--red) 100%);padding:15px 52px;display:flex;justify-content:space-between;align-items:center}
.masthead-name{font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--cream)}.masthead-name sup{font-size:55%}
.masthead-slogan{font-size:17px;font-weight:700;color:#f0c9ce;text-transform:uppercase;letter-spacing:3.5px}
.content{flex:1;min-height:0;display:flex;flex-direction:column}
.pill{align-self:center;font-size:15px;font-weight:700;letter-spacing:2px;color:var(--navy);background:var(--wash);border-radius:99px;padding:4px 16px;margin:2px 0 4px;text-transform:uppercase}
.headline{font-family:var(--font-display);font-weight:700;color:var(--navy);line-height:1.04;text-align:center}.headline .hl{display:block;white-space:nowrap}
.framing{font-size:22px;font-weight:500;color:var(--ink-soft);text-align:center;letter-spacing:-0.2px}
.src{font-size:14px;color:var(--slate);line-height:1.35;text-align:center;margin-bottom:4px}
.footer{flex-shrink:0;margin-top:auto;padding:6px 52px 13px 52px;display:flex;flex-direction:column;align-items:center;gap:4px}
.footer-main{display:flex;align-items:center;gap:18px}.footer-text{font-size:23px;font-weight:600;color:var(--navy)}.footer-disclaimer{font-size:13px;color:#8a8f9c;line-height:1.25;text-align:center}
"""
hl=lambda *a:'<h1 class="headline">'+''.join(f'<span class="hl">{x}</span>' for x in a)+'</h1>'
def tw(title,mark,css,body): return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TWB}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n<footer class="footer"><div class="footer-main">{F}<span class="footer-text">thewaystowealth.com</span><span class="footer-div">|</span><span class="footer-text">R.J. Weiss, CFP<sup>&reg;</sup></span></div>\n{DIS}'
def rj(title,pill,css,body): return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RJB}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div><main class="content"><span class="pill">{pill}</span>{body}</main><footer class="footer"><div class="footer-main">{F}<span class="footer-text">thewaystowealth.com</span></div>{DIS}'
H={}
row=lambda a,b,c='':f'<div class="row"><span>{a}</span><b{c}>{b}</b></div>'
H['TW-20261228-RER-03']=tw('Which Spouse Should Delay Social Security to 70, and Which Can Claim Early','SOCIAL SECURITY',BB+""".scn{display:flex;justify-content:space-between;align-items:center;padding:12px 22px}
.scn .n{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy)}
.scn .v{font-size:21px;color:var(--ink-soft)}.scn .v b{color:var(--navy)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.col{padding:12px 20px}
.col h3{font-family:var(--font-display);font-size:27px;color:var(--navy);line-height:1.1}
.col .sub{font-size:18px;color:var(--slate);margin:2px 0 6px}
.col.win{border:2px solid var(--bluefill)}
.row{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--hairline);padding:4px 0;font-size:22px;color:var(--ink-soft);line-height:1.2}
.row b{font-family:var(--font-display);font-size:24px;color:var(--navy)}
.row b.r{color:var(--red)}.row b.bl{color:var(--blue)}
.odds{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.od{padding:8px 18px;display:flex;gap:12px;align-items:center}
.od .big{font-family:var(--font-display);font-size:44px;font-weight:700;line-height:1;white-space:nowrap}
.od .t{font-size:22px;color:var(--ink-soft);line-height:1.2}
.od.b .big{color:var(--blue)}.od.r .big{color:var(--red)}
.why{padding:8px 20px}
.why p{font-size:22px;color:var(--ink-soft);line-height:1.22;padding:3px 0;border-top:1px solid var(--hairline)}.why p:first-of-type{border-top:0}
.why p b{color:var(--navy)}
.pan .x{font-family:var(--font-display);font-size:26px;line-height:1.25}
.pan .who{font-size:15px;color:#c9cfdd;margin-top:4px}
.framing,.scn,.two,.odds,.why{margin-bottom:10px}.pan{padding:10px 22px}.headline{font-size:60px}
""",hl('Which Spouse Should Delay','Social Security to 70, and','Which Can Claim Early')+'<p class="framing">When one spouse dies, the survivor keeps <b>the larger of the two checks</b>. The smaller one stops.</p><div class="card scn"><span class="n">Linda and Mark, both 62</span><span class="v">At 67: Linda <b>$2,600</b> a month, Mark <b>$1,800</b></span></div><div class="two"><div class="card col"><h3>Both delay to 70</h3><div class="sub">Mark\'s wait helps only while both are alive</div>'+row('Linda at 70','$3,224')+row('Mark at 70','$2,232')+row('If Mark dies first','$3,224')+row('If Linda dies first','$3,224')+row("Mark's 8 years of waiting",'Overwritten',' class="r"')+'</div><div class="card col win"><h3>Linda delays, Mark claims at 62</h3><div class="sub">Linda\'s wait pays for whoever lives longer</div>'+row('Linda at 70','$3,224')+row('Mark at 62','$1,260')+row('If Mark dies first','$3,224')+row('If Linda dies first','$3,224')+row('Mark collects early for','8 extra years',' class="bl"')+'</div></div><div class="odds"><div class="card od b"><div class="big">3 in 4</div><div class="t">62-year-old couples where <b>at least one</b> reaches 85. The higher check is paid that long.</div></div><div class="card od r"><div class="big">1 in 4</div><div class="t">Couples where <b>both</b> reach 85. Only then does the lower earner\'s delay keep paying off.</div></div></div><div class="card why"><p><b>Each year past 67 adds 8%</b> to a check, up to 70. The survivor gets the delayed amount too.</p><p><b>Mark\'s own break-even is about 80</b>, and his larger check only counts while Linda is alive.</p><p><b>Close benefits?</b> Then health, cash needs, and taxes decide more than this rule.</p></div><div class="pan"><div class="x">Delay the check that will be paid for two lifetimes. Claim early the one paid for one.</div><div class="who">R.J. Weiss, CFP&reg;</div></div><p class="fn">Illustrative, full retirement age 67. Mark gets the full $3,224 as a widower if he switches at his own survivor full retirement age. Break-even ignores raises and interest. Odds: SSA 2023 period life table, assumes independent lifespans. Sources: SSA delayed retirement credits; 20 CFR 404.313.</p>')
st=lambda c,p,r,o:f'<div class="st {c}"><span class="p">{p}</span><span class="r">{r}<span class="o">2026: {o}</span></span></div>'
ln=lambda a,b:f'<div class="ln"><span>{a}</span><b>{b}</b></div>'
H['TW-20261228-RER-04']=tw('How Marginal Tax Rates Actually Work in 2027','TAXES',BB+""".headline{font-size:72px}
.wrap{display:grid;grid-template-columns:430px 1fr;gap:18px;margin-bottom:16px}
.stairs{display:flex;flex-direction:column;gap:5px}
.st{display:flex;align-items:center;border-radius:10px;padding:7px 14px;background:#fff;border:1px solid var(--hairline);box-shadow:0 1px 2px rgba(41,51,82,0.05)}
.st .p{font-family:var(--font-display);font-weight:700;font-size:32px;color:var(--navy);width:92px}
.st .r{font-size:22px;color:var(--ink-soft);line-height:1.15}.st .o{display:block;font-size:22px;color:var(--slate);letter-spacing:-0.3px}
.st.hit{background:#e3ecf5;border-color:#b9cde6}
.st.top{border-left:5px solid var(--red)}
.slbl{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--slate);margin-bottom:6px}
.ex{padding:16px 20px;display:flex;flex-direction:column}
.ex h3{font-family:var(--font-display);font-size:26px;color:var(--navy);line-height:1.15;margin-bottom:6px}
.ln{display:flex;justify-content:space-between;font-size:22px;color:var(--ink-soft);padding:8px 0;border-top:1px solid var(--hairline)}
.ln b{font-family:var(--font-display);font-size:22px;color:var(--navy)}
.tot{display:flex;justify-content:space-between;align-items:baseline;padding-top:8px;border-top:2px solid var(--navy);margin-top:2px}
.tot span{font-size:22px;font-weight:600;color:var(--navy)}.tot b{font-family:var(--font-display);font-size:30px;color:var(--navy)}
.rates{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:auto}
.rt{border-radius:12px;padding:14px 12px;text-align:center}
.rt .big{font-family:var(--font-display);font-weight:700;font-size:52px;line-height:1}
.rt .t{font-size:22px;color:var(--ink-soft);line-height:1.2;margin-top:3px}
.rt.a{background:#efece7}.rt.a .big{color:var(--navy)}
.rt.b{background:#fcf2f3}.rt.b .big{color:var(--red)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:16px}
.pr{padding:12px 20px}
.pr .lbl{color:var(--navy);margin-bottom:4px}.pr.m .lbl{color:var(--red)}
.pr .x{font-size:22px;color:var(--ink-soft);line-height:1.3}.pr .x b{color:var(--navy)}
""",hl('How Marginal Tax Rates','Actually Work in 2027')+'<p class="framing">Income is taxed in layers. A higher bracket taxes <b>only the dollars above its line</b>, never the dollars below it.</p><div class="wrap"><div><div class="slbl">2027 BRACKETS, SINGLE, 2026 BELOW EACH</div><div class="stairs">'+st('','37%','Over $661,375','over $640,600')+st('','35%','$264,551 to $661,375','$256,226 to $640,600')+st('','32%','$208,326 to $264,550','$201,776 to $256,225')+st('hit top','24%','$109,126 to $208,325','$105,701 to $201,775')+st('hit','22%','$52,026 to $109,125','$50,401 to $105,700')+st('hit','12%','$12,801 to $52,025','$12,401 to $50,400')+st('hit','10%','Up to $12,800','up to $12,400')+'</div></div><div class="card ex"><h3>$120,000 of taxable income, single</h3>'+ln('First $12,800 at 10%','$1,280')+ln('Next $39,225 at 12%','$4,707')+ln('Next $57,100 at 22%','$12,562')+ln('Last $10,875 at 24%','$2,610')+'<div class="tot"><span>Federal income tax</span><b>$21,159</b></div><div class="rates"><div class="rt b"><div class="big">24%</div><div class="t">rate on the next dollar</div></div><div class="rt a"><div class="big">17.6%</div><div class="t">rate on all $120,000</div></div></div></div></div><div class="pair"><div class="card pr m"><div class="lbl">The myth</div><div class="x">"A raise into the next bracket means I take home less." It can\'t: <b>a $1,000 raise at 24% keeps $760.</b></div></div><div class="card pr"><div class="lbl">Why savers care</div><div class="x">A pre-tax 401(k) dollar comes off the <b>top layer</b>. At this income, $1,000 in saves <b>$240</b> of tax now.</div></div></div><div class="pan" style="font-size:22px;line-height:1.3"><b>The step that matters:</b> judge a raise, a Roth conversion, or a pre-tax deposit by your <b>top rate</b>, and your total bill by your <b>average rate</b>.</div><p class="fn">Federal income tax only, 2027 and 2026 brackets for single filers. Taxable income is after deductions. State tax, payroll tax, and benefit phase-outs not included. Sources: IRS Rev. Proc. 2026-35 and 2025-32, Table 3.</p>')
def tr(n,chip,cl,d,amt,sm,ph): return f'<tr><td><div class="n">{n} <span class="chip {cl}">{chip}</span></div><div class="d">{d}</div></td><td class="amt r">{amt}<small>{sm}</small></td><td class="ph">{ph}</td></tr>'
NI='NO ITEMIZING'
H['TW-20261228-RER-05']=tw('7 Tax Deductions That Changed for Your 2026 Return','TAXES',BB+""".framing{margin-bottom:8px}
table{width:100%;border-collapse:separate;border-spacing:0 5px;margin-bottom:6px}
th{font-size:15px;font-weight:700;letter-spacing:1.4px;color:var(--slate);text-align:left;padding:0 14px}
th.r,td.r{text-align:right}
td{background:#fff;border-top:1px solid var(--hairline);border-bottom:1px solid var(--hairline);padding:7px 14px;vertical-align:middle}
td:first-child{border-left:1px solid var(--hairline);border-radius:12px 0 0 12px}
td:last-child{border-right:1px solid var(--hairline);border-radius:0 12px 12px 0}
td .n{font-family:var(--font-display);font-size:25px;font-weight:700;color:var(--navy);line-height:1.1}
td .d{font-size:22px;color:var(--ink-soft);line-height:1.2;margin-top:2px}
td.amt{font-family:var(--font-display);font-size:30px;font-weight:700;color:var(--navy);white-space:nowrap}
td.amt small{display:block;font-family:var(--font-body);font-size:22px;font-weight:500;color:var(--slate)}
td.ph{font-size:22px;color:var(--ink-soft);white-space:nowrap}
.chip{display:inline-block;font-family:var(--font-body);font-size:16px;font-weight:700;letter-spacing:1.2px;border-radius:99px;padding:2px 10px;white-space:nowrap;vertical-align:4px;margin-left:6px}
.chip.cy{background:#e3ecf5;color:#2f5f99}.chip.cn{background:#fcf2f3;color:var(--red)}.chip.cb{background:#efece7;color:var(--navy)}
.two{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;margin-top:6px}
.pan .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#f0b9c1}.pan .x{font-size:22px;line-height:1.25}
.side{background:#efece7;border-left:4px solid var(--navy);border-radius:12px;padding:12px 18px}
.side .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--navy)}.side .x{font-size:22px;color:var(--ink-soft);line-height:1.25}
""",hl('7 Tax Deductions That','Changed for Your 2026 Return')+'<p class="framing">Five of the seven can be taken <b>without itemizing</b>, and four of those shrink as income rises.</p><table><tr><th>DEDUCTION</th><th class="r">UP TO</th><th>SHRINKS ABOVE*</th></tr>'+tr('Senior deduction, 65+',NI,'cy','Per person, on top of the extra standard deduction for 65+','$6,000','$12,000 couple','$75,000 / $150,000')+tr('Qualified tips',NI,'cy','Occupations on the IRS tipped list','$25,000','','$150,000 / $300,000')+tr('Qualified overtime',NI,'cy','Only the extra "half" of time-and-a-half','$12,500','$25,000 joint','$150,000 / $300,000')+tr('Car loan interest',NI,'cy','New car, final assembly in the U.S., loan after 2024','$10,000','','$100,000 / $200,000')+tr('Cash gifts to charity',NI,'cy',"New for 2026. Donor-advised funds don't count",'$1,000','$2,000 joint','None')+tr('State and local taxes','ITEMIZERS ONLY','cn','Cap up from $10,000 before 2025','$40,400','','Above $505,000')+tr('Standard deduction',"IF YOU DON'T ITEMIZE",'cb','$16,100 single, $24,150 head of household','$32,200','joint','None')+'</table><div class="two"><div class="pan"><div class="l">THE STEP THAT MATTERS</div><div class="x">A Social Security number and, if married, a joint return are required for the senior, tips, and overtime deductions.</div></div><div class="side"><div class="l">TEMPORARY</div><div class="x">Senior, tips, overtime, and car loan interest run for 2025 through 2028 only.</div></div></div><p class="fn">*Modified AGI, single / joint. The SALT cap can\'t fall below $10,000; married filing separately is half. Figures are tax year 2026, filed in 2027. Sources: IRS fact sheet FS-2025-03; Rev. Proc. 2025-32; IRS Pub. 505 (2026); IRS Pub. 6196.</p>')
cr=lambda b,l,e:f'<div class="row"><div><b>{b}</b><span class="ln">{l}</span></div><div class="ef">{e}</div></div>'
H['TW-20261228-RER-08']=tw('7 Tax Cliffs and Slopes in 2027','TAXES',""".content{padding-top:22px}.headline{font-size:64px;line-height:1.03;letter-spacing:-1.6px}
.framing{font-size:23px;margin-bottom:12px}
.strip{display:flex;justify-content:space-between;align-items:baseline;padding:7px 16px;border-radius:10px 10px 0 0;font-size:17px;font-weight:700;letter-spacing:1.6px;color:#fff}
.strip.r{background:var(--red)}.strip.n{background:var(--navy)}
.tbl{background:#fff;border:1px solid var(--hairline);border-top:none;border-radius:0 0 12px 12px;margin-bottom:10px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 22px rgba(41,51,82,0.06)}
.row{display:grid;grid-template-columns:43% 57%;border-top:1px solid var(--hairline);padding:9px 16px 10px}
.row:first-child{border-top:none}
.row b{display:block;font-family:var(--font-display);font-size:25px;color:var(--navy);line-height:1.15}
.row .ln{display:block;font-size:22px;font-weight:600;color:var(--navy);line-height:1.22;padding-right:14px}
.row .ef{font-size:22px;line-height:1.24;color:var(--ink-soft)}
.row .ef strong{color:var(--red)}
.tbl.s .row .ef strong{color:var(--navy)}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:14px;padding:11px 20px;margin-bottom:6px}
.pan .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#f0b9c1}.pan .x{font-size:23px;color:var(--cream);line-height:1.3}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:0 2px 6px}
""",hl('7 Tax Cliffs and Slopes','in 2027, and What $1 Over','Each One Costs You')+'<p class="framing">A bracket taxes only the dollars above its line. <b>A cliff takes a whole benefit at $1 over.</b> A slope raises what each next dollar costs. <b>Lines: single / joint.</b></p><div class="strip r"><span>3 CLIFFS: $1 OVER LOSES ALL OF IT</span><span>WHAT $1 OVER COSTS</span></div><div class="tbl">'+cr('ACA premium tax credit','Over $63,840 / $86,560','<strong>The whole credit</strong> for 2027 coverage. Advance credit is repaid at tax time.')+cr('Medicare IRMAA','Over $112,000 / $224,000','<strong>Part B: $209.40 to $293.10 a month</strong>, $1,004 a year each, plus Part D. Set by 2025 MAGI.')+cr('Earned income credit','Over $12,600','Of 2027 investment income. <strong>The whole credit</strong>, however small your earnings.')+'</div><div class="strip n"><span>4 SLOPES: EACH DOLLAR COSTS EXTRA</span><span>WHAT EACH DOLLAR OVER COSTS</span></div><div class="tbl s">'+cr('Social Security tax','Over $25,000 / $32,000','<strong>Up to 50 cents of benefits taxed per $1</strong>; 85 cents over $34,000 / $44,000.')+cr('Senior deduction','Over $75,000 / $150,000','<strong>$6,000 per person 65+ loses $6 per $100</strong>; gone at $175,000 / $250,000.')+cr('0% capital gains','Over $51,050 / $102,100','<strong>Gains above it are taxed 15%.</strong> Near it, $1 of income pushes $1 of gains over.')+cr('Net investment income tax','Over $200,000 / $250,000','<strong>3.8% more</strong> on investment income above the line.')+'</div><div class="pan"><div class="l">THEY STACK</div><div class="x">An IRA withdrawal or Roth conversion raises the income 6 of these 7 lines read. And 2027 income sets your 2029 Medicare premium.</div></div><p class="fn">ACA line: 400% of the 2026 poverty guideline for one person / two (48 states and D.C.; higher in AK and HI). Each IRMAA tier above the first is a cliff too. SS line is provisional income; senior and NIIT lines MAGI; gains line taxable income. None of the SS or NIIT lines is indexed. Senior deduction runs through 2028. Sources: IRS Rev. Proc. 2026-35 and 2026-26; HHS 2026 poverty guidelines; CMS 2027 Part B notice; 26 U.S.C. 86, 151(d)(5), 1411. Checked Dec. 28, 2026.</p>')
it=lambda n,v,c,b,s,r='':f'<div class="it"><div class="n">{n}</div><div class="v"><div class="big {r}">{v}</div><div class="cap">{c}</div></div><div class="t"><b>{b}</b><span>{s}</span></div></div>'
H['TW-20261228-RER-09']=tw('8 Things to Know Before Applying for Social Security in 2027','SOCIAL SECURITY',""".content{padding-top:22px}.headline{letter-spacing:-1.7px;margin-bottom:12px}
.it{display:grid;grid-template-columns:52px 210px 1fr;align-items:stretch;background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 22px rgba(41,51,82,0.06);margin-bottom:6px;overflow:hidden}
.n{background:var(--navy);color:var(--cream);font-family:var(--font-display);font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center}
.v{background:#e9ecf3;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4px 8px}
.v .big{font-family:var(--font-display);font-weight:700;font-size:32px;color:var(--navy);line-height:1.05;white-space:nowrap}
.v .big.r{color:var(--red)}
.v .cap{font-size:14px;font-weight:700;letter-spacing:1.2px;color:var(--slate);margin-top:3px;line-height:1.2}
.t{padding:7px 18px 8px}
.t b{display:block;font-family:var(--font-display);font-size:25px;color:var(--navy);line-height:1.15}
.t span{display:block;font-size:22px;color:var(--ink-soft);line-height:1.22;letter-spacing:-0.2px}
.t span strong{color:var(--navy)}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:4px 2px 6px}
""",hl('8 Things to Know Before','Applying for Social Security','in 2027')+it(1,'62 / 67 / 70','CLAIMING AGES','Your claiming age sets your check for life','With a full retirement age of 67: <strong>70% at 62, 100% at 67, 124% at 70.</strong> Each year past 67 adds 8%, until 70.')+it(2,'$25,560','2027 EARNINGS LIMIT','Working before 67 can hold back checks','<strong>$1 held back per $2 over.</strong> The year you turn 67: $67,920, $1 per $3. Held-back months are added back later.')+it(3,'50%','MAX SPOUSAL','Check spouse, ex-spouse, and survivor benefits','A spouse can get up to <strong>50%</strong> of your full benefit. An ex-spouse qualifies after a <strong>10-year</strong> marriage. Survivors follow other rules.')+it(4,'65','MEDICARE AGE','Medicare runs on its own clock','Waiting on Social Security does not wait on Medicare. If you are not yet collecting, <strong>sign up about 3 months before 65.</strong>')+it(5,'35 years','OF EARNINGS','Check your earnings record first','Your check uses your <strong>highest 35 years of earnings.</strong> Fix a missing year in my Social Security first.')+it(6,'4 months','EARLIEST TO APPLY','Apply up to 4 months ahead','You can file up to <strong>4 months before</strong> the month you want checks to start.')+it(7,'12 months','ONE DO-OVER','You get one do-over, with a price','Withdraw within <strong>12 months</strong> of approval, once, by repaying every dollar, including Medicare premiums and tax withheld.','r')+it(8,'7 to 22%','W-4V CHOICES','No tax is withheld unless you ask','Up to 85% of benefits can be taxable. <strong>Form W-4V</strong> withholds 7%, 10%, 12%, or 22% of each check.')+'<p class="fn">2027 figures. Percentages at 62 and 70 apply to anyone born in 1960 or later (full retirement age 67). Sources: SSA Retirement Benefits (Pub. 05-10035, Jan. 2026); SSA 2027 COLA fact sheet; SSA, Cancel your benefits application (Form SSA-521); IRS Form W-4V. Checked Dec. 28, 2026.</p>')
li=lambda *a:''.join(f'<li{" class=nw" if "<em>" in x else ""}>{x}</li>' for x in a)
pp=lambda *a:''.join(f'<p>{x}</p>' for x in a)
H['TW-20261229-RER-01']=tw('POD vs. TOD, and Which Accounts Each One Covers','ESTATE',""".content{padding-top:34px}.headline{font-size:76px;margin-bottom:12px}.framing{font-size:25px;margin-bottom:20px}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:10px 2px 6px}
.cols,.pair{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:28px}
.col{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 10px 26px rgba(41,51,82,0.06);overflow:hidden}
.ch{background:#e9ecf3;padding:13px 22px 11px;border-bottom:3px solid var(--navy)}
.ch b{display:block;font-family:var(--font-display);font-size:36px;color:var(--navy);line-height:1.05}
.ch span{font-size:18px;font-weight:700;color:var(--slate)}
.col ul{list-style:none;padding:2px 20px 6px}
.col li{font-size:23px;color:var(--ink-soft);line-height:1.22;padding:11px 0 11px 22px;border-bottom:1px solid #eeebe6;position:relative}
.col li:last-child{border-bottom:0}
.col li::before{content:'';position:absolute;left:2px;top:22px;width:8px;height:8px;border-radius:50%;background:var(--navy)}
.col li.nw::before{background:var(--blue)}
.col li em{font-style:normal;font-weight:700;color:var(--blue);font-size:13px;letter-spacing:1.3px;border:1.5px solid var(--blue);border-radius:99px;padding:0 7px;margin-left:6px;vertical-align:2px}
.box{background:#fff;border:1px solid var(--hairline);border-radius:16px;padding:14px 22px}
.box.no{background:#fcf2f3;border-color:#efd9dc}
.box h3{font-family:var(--font-display);font-size:29px;color:var(--navy);margin-bottom:6px}
.box.no h3{color:var(--red)}
.box p{font-size:23px;color:var(--ink-soft);line-height:1.22;padding:6px 0 6px 28px;position:relative}
.box p::before{content:'\\2713';position:absolute;left:0;top:3px;color:var(--navy);font-weight:700}
.box.no p::before{content:'\\2715';color:var(--red)}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:16px;padding:20px 26px;margin-top:4px}
.pan .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#f0b9c1}.pan .x{font-size:27px;color:var(--cream);line-height:1.28}
""",hl('POD vs. TOD, and Which','Accounts Each One Covers')+'<p class="framing">Both skip probate. <b>The difference is which assets each one covers.</b></p><div class="cols"><div class="col"><div class="ch"><b>POD</b><span>Payable on death</span></div><ul>'+li('Checking and savings accounts','Certificates of deposit (CDs)','Money market accounts','U.S. savings bonds<em>NEW</em>','The beneficiary collects the cash with a death certificate')+'</ul></div><div class="col"><div class="ch"><b>TOD</b><span>Transfer on death</span></div><ul>'+li('Brokerage accounts','Individual stocks and bonds','Real estate, in states that allow a TOD deed','The beneficiary takes ownership of the asset itself')+'</ul></div></div><div class="pair"><div class="box"><h3>What both do</h3>'+pp('Pass straight to the named person','Skip probate for that account','Outrank your will','Stay yours to spend and change')+'</div><div class="box no"><h3>What neither does</h3>'+pp('Control how a young heir spends it',"Shield it from the estate's unpaid debts in many states",'Work if every beneficiary dies first')+'</div></div><div class="pan"><div class="l">THE EASIEST FIX</div><div class="x">Name a backup beneficiary on every account. Without one, the account can fall back into your estate.</div></div><p class="fn">General U.S. rules; state law controls. Sources: Uniform Probate Code Art. VI (6-102, 6-212) and Uniform TOD Security Registration Act; 31 CFR 363.20 (savings bond POD registration).</p>')
rn=lambda *a:''.join(f'<div class="row"><div class="n">{i}</div><div>{x}</div></div>' for i,x in enumerate(a,1))
H['TW-20261229-RER-02']=tw('5 Things Your Executor Actually Needs, and 4 They Don&#39;t','ESTATE',""".headline{font-size:64px;letter-spacing:-1.6px}.framing{margin-bottom:18px}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:4px 2px 6px}
.rq{background:#fff;border:1px solid var(--hairline);border-radius:14px;padding:9px 24px 10px;margin-bottom:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 20px rgba(41,51,82,0.05)}
.rq .l{font-size:15px;font-weight:700;letter-spacing:1.8px;color:var(--slate)}.rq .q{font-family:var(--font-display);font-style:italic;font-weight:700;font-size:30px;color:var(--navy)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:18px}
.col{background:#fff;border:1px solid var(--hairline);border-radius:16px;overflow:hidden;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 10px 26px rgba(41,51,82,0.06)}
.ch{padding:9px 20px 8px;background:#e3ecf5}.col.no .ch{background:#fcf2f3}
.ch .l{font-size:14px;font-weight:700;letter-spacing:1.6px;color:var(--slate)}
.ch b{display:block;font-family:var(--font-display);font-size:29px;color:var(--blue)}.col.no .ch b{color:var(--red)}
.row{display:flex;gap:12px;align-items:flex-start;padding:10px 18px;border-top:1px solid #eeebe6;font-size:22px;color:var(--ink-soft);line-height:1.2}
.n{flex-shrink:0;width:30px;height:30px;border-radius:50%;background:var(--blue);color:#fff;font-family:var(--font-display);font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center;margin-top:1px}
.col.no .n{background:var(--red)}
.row em{font-style:normal;font-weight:700;color:var(--blue);font-size:12px;letter-spacing:1.3px;border:1.5px solid var(--blue);border-radius:99px;padding:0 7px;margin-left:6px;vertical-align:2px}
.ol{font-size:16px;font-weight:700;letter-spacing:2px;color:var(--navy);margin:2px 0 7px}
.steps{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-bottom:18px}
.st{background:#e9ecf3;border-radius:14px;padding:11px 16px 13px}
.st .k{font-family:var(--font-display);font-size:30px;font-weight:700;color:var(--navy);line-height:1.1}
.st b{display:block;font-size:22px;color:var(--navy);line-height:1.2}.st span{display:block;font-size:22px;color:var(--slate);line-height:1.22;margin-top:3px}
.tk{background:#efece7;border-left:5px solid var(--navy);border-radius:12px;padding:11px 22px;font-size:25px;color:var(--navy);line-height:1.28}
""",'<div class="rq"><div class="l">READER QUESTION</div><div class="q">Does my executor need my passwords?</div></div>'+hl('5 Things Your Executor Actually',"Needs, and 4 They Don't")+'<p class="framing">Usually no passwords. <b>Legal authority, legacy access, and a map</b> of your accounts do the job.</p><div class="cols"><div class="col"><div class="ch"><div class="l">THE MAP</div><b>What they need</b></div>'+rn('A list of accounts and who holds each one','Where the will, trust, and beneficiary forms are kept','Court authority, such as letters testamentary','Certified death certificates<em>NEW</em>','Legacy contacts you set up with providers')+'</div><div class="col no"><div class="ch"><div class="l">NOT THE STICKY NOTE</div><b>What they should not need</b></div>'+rn('Every login written on paper','PINs and passwords sent by text or email','Access to your accounts while you are alive','Logging in as you after you die')+'</div></div><div class="ol">WHAT DECIDES ACCESS TO AN ONLINE ACCOUNT, IN ORDER</div><div class="steps"><div class="st"><div class="k">1</div><b>The provider\'s legacy tool</b><span>Beats your will when used</span></div><div class="st"><div class="k">2</div><b>Your will, trust, or power of attorney</b><span>Can allow or limit access</span></div><div class="st"><div class="k">3</div><b>The provider\'s terms of service</b><span>The default if you said nothing</span></div></div><div class="tk">Set up legacy contacts, and leave a map, not a password list.</div><p class="fn">Source: Uniform Law Commission, Revised Uniform Fiduciary Access to Digital Assets Act, Sections 4, 7, 8 (e.g., Iowa Code 638.4, 638.7, 638.8). Rules vary by state.</p>')
PK=[('Kobuk Valley','AK','No roads. Air taxi from Kotzebue or Bettles',7786,0),('Gates of the Arctic','AK','No roads or trails. Fly in, or hike from the Dalton Hwy',14923,0),('Lake Clark','AK','Off the road system. Small plane',19778,0),('Isle Royale','MI','Ferry or seaplane across Lake Superior',29091,0),('Katmai','AK','Fly to King Salmon, then small plane or boat',34479,0),('American Samoa','AS','Fly to Pago Pago, 2,600 miles past Hawaii',43258,0),('North Cascades','WA','Drive in on State Route 20',46925,1),('Dry Tortugas','FL','Boat or seaplane, 70 miles west of Key West',89355,0),('Wrangell-St. Elias','AK','Drive in on one of two dirt roads',108840,1),('Great Basin','NV','Drive in, 5 miles west of Baker, Nevada',161210,1)]
assert sum(p[3] for p in PK)==555645
H['RJ-20261228-RER-02']=rj('The 10 Least-Visited U.S. National Parks in 2025','Travel',""".content{padding:8px 46px 0}.pill{margin:4px 0 4px}.headline{font-size:62px;letter-spacing:-1.3px;margin-bottom:6px}.framing{line-height:1.25;margin-bottom:8px}.framing b{color:var(--navy)}
.list{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 12px 32px rgba(41,51,82,0.07);padding:4px 22px 6px;margin-bottom:10px}
.r{display:grid;grid-template-columns:40px 1fr 128px;gap:12px;align-items:center;padding:3px 0 4px;border-top:1px solid var(--hairline)}.r:first-child{border-top:none}
.k{width:34px;height:34px;border-radius:50%;background:var(--navy);color:var(--cream);font-weight:700;font-size:17px;display:flex;align-items:center;justify-content:center}
.t{font-size:24px;color:var(--navy);line-height:1.1}.t b{font-weight:700}.t i{font-style:normal;font-weight:600;color:var(--slate);font-size:19px;letter-spacing:1px}
.how{font-size:22px;color:var(--ink-soft);line-height:1.15;letter-spacing:-0.3px;margin:1px 0 4px}.how.dr{color:var(--blue);font-weight:600}
.bar{height:8px;background:var(--wash);border-radius:5px;overflow:hidden}.bar span{display:block;height:100%;background:var(--red);border-radius:5px}.bar span.bd{background:#4E84C4}
.v{font-family:var(--font-display);font-weight:700;font-size:31px;color:var(--navy);text-align:right;font-variant-numeric:tabular-nums}
.pay{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:12px;padding:10px 24px;margin-bottom:6px;display:flex;align-items:center;gap:20px}
.pay .n{font-family:var(--font-display);font-weight:700;font-size:46px;color:var(--cream);white-space:nowrap}.pay .x{font-size:22px;color:var(--cream);line-height:1.25}.pay .x b{color:#f0c9ce}
""",hl('The 10 Least-Visited','U.S. National Parks in 2025')+'<p class="framing">Recreation visits in 2025, fewest first. Red: fly or boat in. <b style="color:var(--blue)">Blue: you can drive.</b></p><div class="list">'+''.join(f'<div class="r"><span class="k">{i}</span><div class="m"><div class="t"><b>{n}</b> <i>{s}</i></div><div class="how{" dr" if d else ""}">{h}</div><div class="bar"><span style="width:{v/1612.10:.1f}%" class="{"bd" if d else ""}"></span></div></div><div class="v">{v:,}</div></div>' for i,(n,s,h,v,d) in enumerate(PK,1))+'</div><div class="pay"><div class="n">11.5 million</div><div class="x">visits to Great Smoky Mountains, the busiest national park. That is <b>about 21 times</b> all 10 of these parks combined (555,645).</div></div><p class="framing" style="margin:2px 0 4px">Not counted here: <b>Chiricahua, AZ</b>, the 64th national park since October 2026.</p><p class="src">Source: National Park Service, Statistical Abstract 2025 (recreation visits, the 63 national parks in 2025); travel notes from each park&rsquo;s own NPS directions page. Read Dec. 28, 2026.</p>')
sc=lambda n,a,b:f'<div class="st"><span class="k">{n}</span><div><div class="tt">{a}</div><div class="td">{b}</div></div></div>'
DC=[('Call before 8 a.m. or after 9 p.m.','Your local time, unless you agree to other hours.'),('Call more than 7 times in 7 days','About one debt. More is <b>presumed harassment</b>.'),('Call you at work','Once they know your employer <b>doesn&rsquo;t allow it</b>.'),('Tell others you owe money','They may ask others <b>only to find where you live or work</b>.'),('Keep collecting after a dispute','Dispute in writing within 30 days of their notice and they <b>must stop until they mail proof</b>.'),('Keep contacting you after a stop letter','Ask in writing. They can only <b>confirm, or name a next step</b> like a lawsuit.'),('Threaten arrest or jail','Or any seizure or step they <b>can&rsquo;t legally take or don&rsquo;t intend to</b>.'),('Pose as a lawyer or the government','No fake attorney, badge, court paper, or agency letter.'),('Lie about what you owe','No false amount, and <b>no fee</b> your contract or the law doesn&rsquo;t allow.'),('Curse at you or threaten violence','Obscene, profane, or abusive language is banned.'),('Post where others can see it','No social media message your <b>public or friends</b> can view.'),('Sue on a debt that&rsquo;s too old','Past your state&rsquo;s time limit, they <b>can&rsquo;t sue or threaten to</b>.')]
H['RJ-20261228-RER-03']=rj('Debt Collectors Cannot Do These 12 Things','Your money rights',""".content{padding:8px 44px 0}.pill{margin:6px 0 6px}.headline{font-size:66px;letter-spacing:-1.3px;margin-bottom:6px}.framing{line-height:1.25;margin-bottom:10px}.framing b{color:var(--navy)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:10px}
.col{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 12px 32px rgba(41,51,82,0.07);padding:0 16px 2px}
.st{display:grid;grid-template-columns:36px 1fr;gap:10px;align-items:start;padding:14px 0;border-top:1px solid var(--hairline)}.st:first-child{border-top:none}
.st .k{width:32px;height:32px;border-radius:50%;background:var(--red);font-weight:700;font-size:16px;color:#fff;display:flex;align-items:center;justify-content:center;margin-top:2px}
.tt{font-size:23px;font-weight:700;color:var(--navy);line-height:1.15;letter-spacing:-0.3px}
.td{font-size:22px;font-weight:500;color:var(--ink-soft);line-height:1.2;letter-spacing:-0.3px;margin-top:1px}.td b{color:var(--navy);font-weight:700}
.why{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:12px;padding:12px 24px 13px;margin-bottom:8px}
.wl{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#c9cfdd;margin-bottom:2px}.wt{font-size:23px;color:var(--cream);line-height:1.28;font-weight:500}.wt b{font-weight:700;color:#fff}
""",hl('Debt Collectors Cannot','Do These 12 Things')+'<p class="framing">Federal law covers <b>collection agencies</b> and anyone collecting a debt owed to someone else, not the original lender collecting in its own name.</p><div class="cols"><div class="col">'+''.join(sc(i+1,*DC[i]) for i in range(6))+'</div><div class="col">'+''.join(sc(i+1,*DC[i]) for i in range(6,12))+'</div></div><div class="why"><div class="wl">IF THEY BREAK ONE</div><div class="wt">You can sue within <b>1 year</b> for your actual losses, <b>up to $1,000 more per lawsuit</b>, and your attorney&rsquo;s fees.</div></div><p class="src">Sources: Fair Debt Collection Practices Act, 15 U.S.C. 1692 to 1692p; CFPB Regulation F, 12 CFR 1006.14, 1006.22, 1006.26. Read Dec. 28, 2026.</p>')
def al(n,m,l1,v1,w1,v2,w2): return f'<div class="al"><div class="ah"><b>{n}</b><span>{m}<small>its operating income</small></span></div><div class="bl"><span>{l1}</span><b>{v1}</b></div><div class="bar"><span class="bc" style="width:{w1}%"></span></div><div class="bl"><span>Operating income, the whole airline</span><b>{v2}</b></div><div class="bar"><span class="bo" style="width:{w2}%"></span></div></div>'
H['RJ-20261228-RER-04']=rj('Why Airlines Push Credit Cards So Hard on Every Flight','Travel',""".content{padding:8px 46px 0}.pill{margin:6px 0 6px}.headline{font-size:62px;letter-spacing:-1.3px;margin-bottom:6px}.framing{line-height:1.25;margin-bottom:12px}.framing b{color:var(--navy)}
.al{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 12px 32px rgba(41,51,82,0.07);padding:16px 24px 20px;margin-bottom:16px}
.ah{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid var(--navy);padding-bottom:4px;margin-bottom:8px}.ah b{font-family:var(--font-display);font-size:34px;color:var(--navy)}.ah span{font-family:var(--font-display);font-weight:700;font-size:44px;color:var(--red)}.ah span small{font-size:22px;font-family:var(--font-body);font-weight:600;color:var(--slate);margin-left:6px}
.bl{font-size:22px;color:var(--ink-soft);display:flex;justify-content:space-between;margin-top:4px;letter-spacing:-0.2px}.bl b{font-family:var(--font-display);font-size:27px;color:var(--navy)}
.bar{height:28px;background:var(--wash);border-radius:6px;overflow:hidden;margin:3px 0 4px}.bar span{display:block;height:100%;border-radius:6px}.bc{background:var(--red)}.bo{background:#3b4666}
.flow{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-bottom:16px}
.f{background:var(--warm);border-radius:12px;padding:10px 14px 14px;border-top:4px solid var(--navy)}.f .n{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--red)}.f .x{font-size:22px;color:var(--ink-soft);line-height:1.2;letter-spacing:-0.3px}.f .x b{color:var(--navy)}
.lab{font-size:16px;font-weight:700;letter-spacing:1.8px;color:var(--navy);margin:0 0 6px 2px}
.why{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:12px;padding:11px 24px 12px;margin-bottom:6px}.wl{font-size:15px;font-weight:700;letter-spacing:1.6px;color:#c9cfdd;margin-bottom:2px}.wt{font-size:23px;color:var(--cream);line-height:1.28;font-weight:500}.wt b{font-weight:700;color:#fff}
""",hl('Why Airlines Push Credit','Cards So Hard on Every Flight')+'<p class="framing">In 2025 the money from card partners at Delta and American was <b>bigger than each airline&rsquo;s entire operating income</b>.</p>'+al('Delta','1.4x','Paid by American Express in 2025','$8.2B','100.0','$5.8B','70.7')+al('American','4.2x','Cash from its card and other partners','$6.2B','75.6','$1.5B','18.3')+'<div class="lab">HOW THE MONEY MOVES</div><div class="flow"><div class="f"><div class="n">1. YOU SPEND</div><div class="x">You put <b>everyday purchases</b> on the airline&rsquo;s card.</div></div><div class="f"><div class="n">2. THE BANK BUYS</div><div class="x">The card&rsquo;s bank <b>buys miles</b> from the airline to give you, and pays the airline cash for them.</div></div><div class="f"><div class="n">3. THE AIRLINE SETS</div><div class="x">The airline <b>sets and can change</b> what an award costs in miles.</div></div></div><div class="why"><div class="wl">THE CATCH FOR YOU</div><div class="wt">Miles are not a savings account. American&rsquo;s own filing says it can change program rules and award mileage levels <b>at any time and without notice.</b></div></div><p class="src">Sources: Delta Air Lines, full year 2025 results (Jan. 2026, SEC Form 8-K); American Airlines Group, 2025 Form 10-K. GAAP operating income. Read Dec. 28, 2026.</p>')
if __name__=='__main__':
    for k,v in H.items(): open(f'h/{k}.html','w').write(v)
