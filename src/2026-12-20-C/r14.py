from wrap import card
css='''
.headline{font-size:66px;}
.lad{display:flex;flex-direction:column;gap:14px;margin-bottom:16px;}
.rung{display:grid;grid-template-columns:150px 1fr;background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:var(--shadow-card);overflow:hidden;}
.age{background:var(--navy);color:var(--cream);display:flex;flex-direction:column;align-items:center;justify-content:center;}
.age .n{font-family:var(--font-display);font-size:64px;font-weight:700;line-height:1;}
.age .p{font-size:16px;font-weight:700;letter-spacing:2px;color:#c9cfdc;}
.cc{padding:22px 24px;display:flex;flex-direction:column;justify-content:center;}
.cc .row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:9px 0;}
.cc .row+.row{border-top:1px solid var(--hairline);}
.cc .nm{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--navy);white-space:nowrap;}
.cc .tm{font-size:22px;font-family:var(--font-body);color:var(--ink-soft);text-align:right;line-height:1.25;}
.cc .tm b{color:var(--navy);}
.aarp{background:var(--warm);border-left:5px solid var(--navy);border-radius:12px;padding:16px 22px;margin-bottom:14px;}
.aarp .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--navy);}
.aarp .x{font-size:22px;color:var(--navy);line-height:1.3;}
.bl{background:var(--navy);border-radius:14px;padding:16px 24px;margin-bottom:10px;}
.bl .x{font-size:23px;color:var(--cream);line-height:1.3;font-weight:500;}
'''
body='''<span class="pill">Travel &middot; Senior rates</span>
<h1 class="headline"><span class="hl">The Age Your Senior Hotel</span><span class="hl">Rate Starts at 6 Chains</span></h1>
<p class="framing">Turning 55 doesn't open the same door everywhere. Find your age, then <b>compare before you book.</b></p>
<div class="lad">
<div class="rung"><div class="age"><span class="n">55</span><span class="p">AND UP</span></div><div class="cc">
<div class="row"><span class="nm">Best Western</span><span class="tm">Discounted rate, <b>proof of age</b> at check-in</span></div></div></div>
<div class="rung"><div class="age"><span class="n">60</span><span class="p">AND UP</span></div><div class="cc">
<div class="row"><span class="nm">Choice Hotels</span><span class="tm"><b>Up to 10% off</b> with advance reservations</span></div>
<div class="row"><span class="nm">Wyndham</span><span class="tm">Savings off the Standard Rate, <b>valid ID</b>, blackout dates</span></div></div></div>
<div class="rung"><div class="age"><span class="n">62</span><span class="p">AND UP</span></div><div class="cc">
<div class="row"><span class="nm">IHG</span><span class="tm">Senior rate at participating hotels, <b>proof of age</b> if asked</span></div>
<div class="row"><span class="nm">Hyatt Inclusive</span><span class="tm"><b>Up to 7% off</b> at all-inclusive resorts, code SENIOR</span></div></div></div>
<div class="rung"><div class="age"><span class="n">65</span><span class="p">AND UP</span></div><div class="cc">
<div class="row"><span class="nm">Hilton</span><span class="tm"><b>Up to 6% off</b> its Best Available Rate, up to 2 rooms</span></div></div></div>
</div>
<div class="aarp"><div class="l">NOT THERE YET? AARP IS A MEMBERSHIP, NOT AN AGE</div><div class="x">Anyone 18 or older can join. AARP lists 10% at Choice, Wyndham, Red Roof, and Motel 6, and 5% or more at Best Western.</div></div>
<div class="bl"><div class="x">A senior rate is a discount off one rate, not a promise of the lowest price. Check the member and advance-purchase rates too.</div></div>
<p class="src">Sources: each chain's own senior-rate page; AARP hotel discounts and membership pages. Participating hotels only. Marriott is not listed because its current terms could not be read on its site. Checked Dec. 20, 2026.</p>
'''
open('rj-rer-hotel-senior-rate-by-age-2026-12-20.html','w').write(card('The Age Your Senior Hotel Rate Starts',css,body))
