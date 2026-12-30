import re
TWBASE=open('../2026-12-30-b/twtw-rer-beneficiary-does-doesnt-2026-12-30.html').read()
tw_css=TWBASE.split('<style>')[1].split('.headline{')[0]
RJBASE=open('../2026-12-30-b/rj-rer-airfare-24-hour-rule-2026-12-30.html').read()
rj_css=RJBASE.split('<style>')[1].split('.card{')[0]
TWFOOT='<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt=""><span class="footer-text">thewaystowealth.com</span><span class="footer-div">|</span><span class="footer-text">R.J. Weiss, CFP<sup>&reg;</sup></span></div><div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer></div></body></html>'
RJFOOT='<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt=""><span class="footer-text">thewaystowealth.com</span></div><div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer></div></body></html>'
COMMON='''
.headline{font-family:var(--font-display);font-weight:700;color:var(--navy);line-height:1.03;letter-spacing:-1.6px}
.headline .hl{display:block;white-space:nowrap}
.framing{font-size:23px;color:var(--ink-soft);line-height:1.3}
.card{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 10px 26px rgba(41,51,82,0.07)}
.src{font-size:14px;color:var(--slate);line-height:1.3;margin-top:8px}
.panel{background:linear-gradient(180deg,#2f3a5c,#293352);border-radius:14px;padding:16px 26px;color:#fff}
.panel .l{font-size:15px;font-weight:700;letter-spacing:1.8px;color:#f0c9ce}
.panel .x{font-size:24px;line-height:1.28}
.warm{background:#efece7;border-left:5px solid #293352;border-radius:12px;padding:14px 22px;font-size:22px;color:var(--ink-soft);line-height:1.3}
.warm b{color:#293352}
.content{justify-content:space-between;padding-bottom:16px}
'''
def tw(title,mark,body,extra=''):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{tw_css}{COMMON}{extra}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div><main class="content">{body}</main>{TWFOOT}'
def rj(title,slogan,body,extra=''):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{rj_css}{COMMON}{extra}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">{slogan}</span></div><main class="content">{body}</main>{RJFOOT}'

# ---------- TW RER-07 Roth five-year rules
x='''
.headline{font-size:66px;margin:4px 0 10px -2px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:14px}
.clk{padding:16px 22px 14px}
.clk h3{font-family:var(--font-display);font-size:31px;color:var(--navy);line-height:1.1}
.clk .sub{font-size:14px;font-weight:700;letter-spacing:1.5px;color:var(--slate);margin:4px 0 8px;padding-bottom:8px;border-bottom:3px solid var(--navy)}
.clk.r .sub{border-bottom-color:var(--red)}
.rw{padding:8px 0;border-top:1px solid #efece7}.rw:first-of-type{border-top:0}
.rw .k{font-size:14px;font-weight:700;letter-spacing:1.4px;color:var(--slate)}
.rw .v{font-size:22px;color:var(--ink-soft);line-height:1.25}
.chip{display:inline-block;margin-top:8px;font-size:15px;font-weight:700;letter-spacing:1.4px;border-radius:8px;padding:6px 12px;background:#e9ecf3;color:var(--slate)}
.chip.red{background:var(--red);color:#fff}
.exs{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}
.ex2{padding:12px 20px}
.ex2 .k{font-size:14px;font-weight:700;letter-spacing:1.4px;color:var(--slate)}
.ex2 .big{font-family:var(--font-display);font-size:34px;font-weight:700;color:var(--navy);line-height:1.1;margin:2px 0}
.ex2 .s{font-size:20px;color:var(--ink-soft);line-height:1.25}
'''
b='''<h1 class="headline"><span class="hl">The 2 Roth Five-Year Rules,</span><span class="hl">and the One That Still</span><span class="hl">Matters After 59&frac12;</span></h1>
<div class="framing">Each clock starts on January 1 of the year you contribute or convert, not the day the money goes in.</div>
<div class="two"><div class="card clk"><h3>The Conversion Clock</h3><div class="sub">10% PENALTY &middot; ONE PER CONVERSION</div>
<div class="rw"><div class="k">WHAT IT DOES</div><div class="v">A 10% additional tax on converted dollars taken out within 5 years</div></div>
<div class="rw"><div class="k">WHO IT AFFECTS</div><div class="v">Only people under 59&frac12;. Each conversion gets its own clock</div></div>
<div class="rw"><div class="k">PAST 59&frac12;</div><div class="v">The penalty it guards against no longer applies</div></div>
<span class="chip">MOOT AFTER 59&frac12;</span></div>
<div class="card clk r"><h3>The Earnings Clock</h3><div class="sub">TAX-FREE GROWTH &middot; ONE CLOCK</div>
<div class="rw"><div class="k">WHAT IT DOES</div><div class="v">Decides whether your Roth earnings come out tax-free</div></div>
<div class="rw"><div class="k">WHEN IT BITES</div><div class="v">Only if your first Roth IRA contribution was under 5 tax years ago</div></div>
<div class="rw"><div class="k">PAST 59&frac12;</div><div class="v">Earnings are taxed if it isn't met, but never penalized</div></div>
<span class="chip red">STILL YOURS AFTER 59&frac12;</span></div></div>
<div class="exs"><div class="card ex2"><div class="k">FIRST ROTH IRA CONTRIBUTION IN 2023</div><div class="big">Jan. 1, 2028</div><div class="s">Earnings tax-free from this date, if you're also 59&frac12;</div></div>
<div class="card ex2"><div class="k">CONVERTED IN MARCH 2025, AGE 52</div><div class="big">Jan. 1, 2030</div><div class="s">Penalty-free for those dollars, or at 59&frac12; if that comes first</div></div></div>
<div class="warm"><b>Rolling a Roth 401(k) into a Roth IRA?</b> The IRA's clock applies. Years in the 401(k) don't carry over, so an IRA opened years ago helps.</div>
<div class="src">Sources: IRS Publication 590-B (qualified distributions, conversions within the 5-year period, ordering rules); 26 CFR 1.408A-10, Q&amp;A-4.</div>'''
open('twtw-rer-roth-2-five-year-rules-2026-12-30.html','w').write(tw('The 2 Roth Five-Year Rules, and the One That Still Matters After 59½','ROTH IRA',b,x))

# ---------- TW RER-08 HSA at 65
x='''
.headline{font-size:68px;margin:4px 0 10px -2px}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:14px}
.cc{overflow:hidden}
.cc .h{display:flex;justify-content:space-between;padding:12px 20px;background:#e9ecf3;font-size:16px;font-weight:700;letter-spacing:1.6px;color:var(--navy)}
.cc.r .h{background:#fcf2f3;color:var(--red)}
.cc .hero{padding:12px 20px 10px;border-bottom:1px solid #efece7}
.cc .hero b{font-family:var(--font-display);font-size:46px;color:var(--blue);line-height:1.05}
.cc.r .hero b{color:var(--red)}
.cc .hero span{display:block;font-size:20px;color:var(--ink-soft);line-height:1.25}
.ln{display:grid;grid-template-columns:28px 1fr auto;gap:10px;padding:10px 20px;border-top:1px solid #efece7;align-items:start}
.ln:first-of-type{border-top:0}
.ln .n{width:26px;height:26px;border-radius:50%;background:var(--navy);color:#fff;font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:3px}
.ln .k{font-size:14px;font-weight:700;letter-spacing:1.3px;color:var(--navy)}
.cc.r .ln .k{color:var(--red)}
.ln .t{font-size:20px;color:var(--ink-soft);line-height:1.22}
.ln .v{font-family:var(--font-display);font-size:25px;font-weight:700;color:var(--blue);text-align:right}
.cc.r .ln .v{color:var(--red)}
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:14px 0 12px}
.nm{background:#fff;border:1px solid var(--hairline);border-top:3px solid var(--navy);border-radius:12px;padding:10px 16px}
.nm b{display:block;font-family:var(--font-display);font-size:32px;color:var(--navy)}
.nm span{font-size:18px;color:var(--ink-soft);line-height:1.2}
'''
b='''<h1 class="headline"><span class="hl">6 HSA Rules at 65, and</span><span class="hl">the One Penalty That Ends</span></h1>
<div class="framing">Before 65, non-medical withdrawals pay income tax plus 20%. At 65 the 20% goes away, and medical spending stays tax-free.</div>
<div class="cols2"><div class="card cc"><div class="h"><span>MEDICAL</span><span>ANY AGE</span></div><div class="hero"><b>$0 tax</b><span>Qualified medical costs, before 65 and after</span></div>
<div class="ln"><span class="n">1</span><div><div class="k">DOCTOR, DENTAL, VISION</div><div class="t">Deductibles, copays, prescriptions, glasses</div></div><span class="v">$0</span></div>
<div class="ln"><span class="n">2</span><div><div class="k">MEDICARE PREMIUMS</div><div class="t">Part B, Part D, Advantage at 65+. Not Medigap</div></div><span class="v">$0</span></div>
<div class="ln"><span class="n">3</span><div><div class="k">OLD RECEIPTS</div><div class="t">Costs since the HSA opened that you never reimbursed</div></div><span class="v">$0</span></div></div>
<div class="card cc r"><div class="h"><span>EVERYTHING ELSE</span><span>IRA-STYLE</span></div><div class="hero"><b>Tax only</b><span>At 65, ordinary income tax and nothing more</span></div>
<div class="ln"><span class="n">4</span><div><div class="k">BEFORE 65</div><div class="t">Income tax plus a 20% additional tax</div></div><span class="v">Tax+20%</span></div>
<div class="ln"><span class="n">5</span><div><div class="k">AT 65 AND AFTER</div><div class="t">The 20% is gone. Taxed like a traditional IRA</div></div><span class="v">Tax</span></div>
<div class="ln"><span class="n">6</span><div><div class="k">REQUIRED WITHDRAWALS</div><div class="t">None, unlike a traditional IRA</div></div><span class="v">None</span></div></div></div>
<div class="nums"><div class="nm"><b>$4,500</b><span>2027 limit, self-only coverage</span></div><div class="nm"><b>$9,000</b><span>2027 limit, family coverage</span></div><div class="nm"><b>+$1,000</b><span>Extra at 55 and older, until Medicare starts</span></div></div>
<div class="warm"><b>The Medicare trap:</b> your limit drops to $0 the month Medicare starts, and Part A can be backdated up to 6 months when you sign up after 65. A non-spouse heir owes income tax on the full balance.</div>
<div class="src">Sources: 26 U.S.C. 223(b)(3), (b)(7), (d)(2)(C), (f)(4), (f)(8); IRS Rev. Proc. 2026-24 (2027 limits); IRS Publication 969; Medicare.gov.</div>'''
open('twtw-rer-hsa-6-rules-at-65-2026-12-30.html','w').write(tw('6 HSA Rules at 65, and the One Penalty That Ends','HSA',b,x))

# ---------- RJ RER-04 card fraud settings
x='''
.headline{font-size:58px;margin:12px 0 8px}
.framing{text-align:center;margin-bottom:10px}
.lst .it{display:grid;grid-template-columns:40px 1fr 112px;gap:14px;align-items:start;padding:16px 22px;border-top:1px solid #efece7}
.lst .it:first-child{border-top:0}
.it .n{width:34px;height:34px;border-radius:50%;background:var(--navy);color:#fff;font-family:var(--font-display);font-size:18px;font-weight:700;display:flex;align-items:center;justify-content:center}
.it .t{font-size:23px;color:var(--ink-soft);line-height:1.25}
.it .t b{color:var(--navy)}
.it .w{font-size:13px;font-weight:700;letter-spacing:1.2px;text-align:center;border-radius:99px;padding:5px 6px;margin-top:3px}
.w.bank{background:#e9ecf3;color:var(--navy)}.w.phone{background:#e3ecf5;color:#2f5d93}.w.bur{background:#fcf2f3;color:var(--red)}.w.web{background:#efece7;color:#5b6478}
.legend{display:flex;justify-content:center;gap:18px;font-size:15px;font-weight:700;letter-spacing:1px;color:var(--slate);margin:10px 0 2px}
'''
items=[('bank','IN YOUR BANK APP','<b>Turn on online purchase alerts.</b> A push alert for any charge made online or by phone.'),
('bank','IN YOUR BANK APP','<b>Use virtual card numbers</b> where your issuer offers them. One number per site, so a hacked store never gets your real one.'),
('web','AT CHECKOUT','<b>Check out as a guest on small sites.</b> A card you never saved can\'t leak in that store\'s breach.'),
('phone','EMAIL AND BANK','<b>Turn on two-factor login</b> for your email and bank. An authenticator app beats text codes.'),
('phone','ON YOUR PHONE','<b>Set up passkeys</b> where offered. A fake login page can\'t steal a passkey.'),
('web','IN YOUR BROWSER','<b>Turn off saved-card autofill</b> on any shared or public computer.'),
('bank','IN YOUR CARD APP','<b>Set a $1 transaction alert.</b> Thieves often test a stolen card with a tiny charge first.'),
('bur','AT 3 BUREAUS','<b>Freeze your credit.</b> Free at Equifax, Experian, and TransUnion, and it lasts until you lift it.')]
lab={'bank':'BANK','phone':'LOGIN','web':'BROWSER','bur':'BUREAUS'}
rows=''.join(f'<div class="it"><span class="n">{i+1}</span><div class="t">{t}</div><span class="w {c}">{lab[c]}</span></div>' for i,(c,_,t) in enumerate(items))
b=f'''<div class="pill">DON'T GET TAKEN</div><h1 class="headline"><span class="hl">8 Must-Know Settings in Your Bank</span><span class="hl">and Phone That Block Card Fraud</span></h1>
<div class="framing">All eight live in apps you already use. Each tag shows where the setting lives.</div>
<div class="card lst">{rows}</div>
<div class="src">Sources: FTC, Credit Freezes and Fraud Alerts; FTC, How to Protect Your Phone and Data; card issuer and FIDO Alliance passkey pages. Virtual numbers vary by issuer.</div>'''
open('rj-rer-8-settings-block-card-fraud-2026-12-30.html','w').write(rj('8 Must-Know Settings in Your Bank and Phone That Block Card Fraud','1% SMARTER EVERY DAY',b,x))

# ---------- RJ RER-05 STOP spam texts
x='''
.headline{font-size:56px;margin:12px 0 8px}
.framing{text-align:center;margin-bottom:12px}
.big7{display:grid;grid-template-columns:240px 1fr;align-items:center;gap:20px;margin-bottom:14px}
.big7 .num{font-family:var(--font-display);font-size:92px;font-weight:700;line-height:1;text-align:center}
.big7 .num small{display:block;font-family:var(--font-body);font-size:15px;letter-spacing:2px;color:#f0c9ce;margin-top:6px}
.dd{display:grid;grid-template-columns:1.15fr 1fr;gap:16px}
.dd .card{overflow:hidden}
.dd .h{padding:10px 20px;font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy);background:#e9ecf3;border-bottom:3px solid var(--navy)}
.dd .no .h{background:#fcf2f3;border-bottom-color:var(--red);color:var(--red)}
.dd .r{display:flex;gap:10px;padding:10px 20px;border-top:1px solid #efece7;font-size:20px;color:var(--ink-soft);line-height:1.25}
.dd .r:first-of-type{border-top:0}
.dd .r i{flex-shrink:0;width:26px;height:26px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:1px}
.dd .no .r i{background:var(--red)}
.dd .r b{color:var(--navy)}
.warm{margin-top:14px}
'''
b='''<div class="pill">DON'T GET TAKEN</div><h1 class="headline"><span class="hl">Why Replying "STOP" to Spam Texts</span><span class="hl">Backfires, and 4 Things to Do Instead</span></h1>
<div class="framing">From a number you don't know, any reply tells the sender a real person is reading.</div>
<div class="panel big7"><div class="num">7726<small>SPELLS SPAM</small></div><div class="x">Copy the text and forward it to 7726. Your carrier uses those reports to spot and block similar messages.</div></div>
<div class="dd"><div class="card"><div class="h">Do these 4 instead</div>
<div class="r"><i>1</i><span><b>Forward to 7726,</b> then report it as junk in your messages app</span></div>
<div class="r"><i>2</i><span><b>iPhone, iOS 26:</b> Settings, Apps, Messages, turn on Screen Unknown Senders</span></div>
<div class="r"><i>3</i><span><b>Google Messages:</b> profile picture, Messages settings, Protection &amp; Safety, Spam and scam protection</span></div>
<div class="r"><i>4</i><span><b>Your carrier:</b> check its app or site for a tool that blocks spam texts</span></div></div>
<div class="card no"><div class="h">Never do these</div>
<div class="r"><i>&#10005;</i><span><b>Reply</b> to a stranger, even with STOP</span></div>
<div class="r"><i>&#10005;</i><span><b>Tap a link</b> in a text you didn't expect</span></div>
<div class="r"><i>&#10005;</i><span><b>Call the number</b> in the text. Look it up yourself</span></div>
<div class="r"><i>&#10005;</i><span><b>Answer a "wrong number"</b> text; it can start a long scam</span></div></div></div>
<div class="warm"><b>The exception:</b> STOP is the right reply to a company you gave your number to, like your pharmacy or airline. That's the standard way to opt out.</div>
<div class="src">Sources: FTC, How to Recognize and Report Spam Text Messages (May 2026); Apple Support, View conversations from unknown senders (iOS 26); Google Messages Help.</div>'''
open('rj-rer-stop-spam-texts-4-instead-2026-12-30.html','w').write(rj('Why Replying STOP to Spam Texts Backfires, and 4 Things to Do Instead','1% SMARTER EVERY DAY',b,x))

# ---------- RJ RER-06 flight delay
x='''
.headline{font-size:60px;margin:12px 0 8px}
.framing{text-align:center;margin-bottom:12px}
.one{display:grid;grid-template-columns:120px 1fr;align-items:center;gap:16px;margin-bottom:12px}
.one .n{font-family:var(--font-display);font-size:84px;font-weight:700;text-align:center;line-height:1}
.lab{font-size:16px;font-weight:700;letter-spacing:1.8px;color:var(--navy);margin:4px 0 8px}
.tl .r{display:grid;grid-template-columns:50px 1fr;gap:12px;padding:12px 22px;border-top:1px solid #efece7}
.tl .r:first-child{border-top:0;background:#f3f5f9}
.tl .n{font-family:var(--font-display);font-size:34px;font-weight:700;color:var(--navy);line-height:1}
.tl b{font-family:var(--font-display);font-size:26px;color:var(--navy)}
.tl .o{font-size:13px;font-weight:700;letter-spacing:1.5px;color:var(--slate);margin-left:10px}
.tl .t{font-size:21px;color:var(--ink-soft);line-height:1.25}
.rf{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px}
.rf .c{background:#fcf2f3;border-radius:12px;padding:12px 18px;border-top:3px solid var(--red)}
.rf .c b{display:block;font-family:var(--font-display);font-size:40px;color:var(--red);line-height:1.05}
.rf .c span{font-size:19px;color:var(--ink-soft);line-height:1.22}
.rft{font-size:20px;color:var(--ink-soft);line-height:1.28;margin-top:8px}
.rft b{color:var(--navy)}
'''
b='''<h1 class="headline"><span class="hl">How to Know Your Flight</span><span class="hl">Is Delayed Before the Airline Does</span></h1>
<div class="framing">These tools read live plane data and the FAA's status board, <b>often before the departure screen changes.</b></div>
<div class="panel one"><div class="n">1</div><div><div class="l">THE MOVE THAT MATTERS MOST</div><div class="x">Find the plane that becomes your flight. If it's two hours late in another city, your flight likely is too.</div></div></div>
<div class="lab">THEN CHECK THESE 4, ALL FREE TO START</div>
<div class="card tl"><div class="r"><span class="n">2</span><div><b>FAA airport status</b><span class="o">OFFICIAL</span><div class="t">Ground stops, ground delay programs, and closures, airport by airport</div></div></div>
<div class="r"><span class="n">3</span><div><b>Flightradar24</b><div class="t">Your plane's live position and its earlier flights</div></div></div>
<div class="r"><span class="n">4</span><div><b>Flighty</b><div class="t">Free tracking; the paid Pro plan adds early delay alerts</div></div></div>
<div class="r"><span class="n">5</span><div><b>FlightAware MiseryMap</b><div class="t">A live map of U.S. delays and cancellations, best during storms</div></div></div></div>
<div class="lab" style="margin-top:4px">REFUND LINES IF YOU CHOOSE NOT TO FLY</div><div class="rf" style="margin-top:0"><div class="c"><b>3+ hours</b><span>Earlier or later on a domestic flight</span></div><div class="c"><b>6+ hours</b><span>Earlier or later on an international flight</span></div></div>
<div class="rft"><b>Before you rebook:</b> if the airline cancels, or changes your flight by that much and you choose not to fly, DOT rules entitle you to a refund to your original payment, not a voucher.</div>
<div class="src">Sources: FAA National Airspace System Status; U.S. DOT, Refunds (14 CFR 260); Flightradar24, Flighty, and FlightAware pages.</div>'''
open('rj-rer-flight-delayed-before-airline-2026-12-30.html','w').write(rj('How to Know Your Flight Is Delayed Before the Airline Does','1% SMARTER EVERY DAY',b,x))
print('ok')
