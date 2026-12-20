from wrap import card
css='''
.pt{background:#fff;border:1px solid var(--hairline);border-radius:16px;box-shadow:var(--shadow-card);overflow:hidden;margin-bottom:14px;}
.pr2{display:grid;grid-template-columns:1fr 1.4fr 1.1fr;align-items:stretch;}
.pr2>div{display:flex;align-items:center;}
.pr2>div{padding:17px 16px;font-size:23px;line-height:1.22;color:var(--ink-soft);}
.pr2+.pr2{border-top:1px solid var(--hairline);}
.ph>div{background:var(--wash);font-size:16px;font-weight:700;letter-spacing:1.3px;text-transform:uppercase;color:var(--navy);padding:10px 14px;}
.pn{font-weight:700;color:var(--navy)!important;}
.on{background:#e3ecf5;color:#1f3f6b!important;font-weight:600;}
.off{color:var(--ink-soft);}
.off b{color:var(--red);}
.med{background:var(--warm);border-left:5px solid var(--red);border-radius:12px;padding:12px 20px;margin-bottom:10px;}
.med .l{font-size:15px;font-weight:700;letter-spacing:1.6px;color:var(--red);}
.med .x{font-size:22px;color:var(--navy);line-height:1.3;}
.headline{font-size:66px;}
.med .x{font-size:23px;}
'''
body='''<span class="pill">Travel &middot; As of December 2026</span>
<h1 class="headline"><span class="hl">7 Disney World Perks,</span><span class="hl">Staying On Property vs. Off</span></h1>
<p class="framing">What a <b>Disney Resort hotel</b> room gets you that a room down the road doesn't.</p>
<div class="pt">
<div class="pr2 ph"><div>Perk</div><div>On property</div><div>Off property</div></div>
<div class="pr2"><div class="pn">Park opening</div><div class="on">30 minutes early, all 4 parks, every day</div><div class="off">Regular opening time</div></div>
<div class="pr2"><div class="pn">Evening hours</div><div class="on">Extra hours on select nights (Deluxe and Deluxe Villa)</div><div class="off">Not offered</div></div>
<div class="pr2"><div class="pn">Lightning Lane</div><div class="on">Buy 7 days before your stay, for the whole stay</div><div class="off">Buy 3 days before each park day</div></div>
<div class="pr2"><div class="pn">Dining</div><div class="on">Book every night of the stay (up to 10) at the 60-day mark</div><div class="off">Book 60 days before each date</div></div>
<div class="pr2"><div class="pn">Park parking</div><div class="on">Standard parking included</div><div class="off"><span><b>$35 a day</b> standard parking</span></div></div>
<div class="pr2"><div class="pn">Hotel parking</div><div class="on">Overnight self-parking included</div><div class="off">Whatever your hotel charges</div></div>
<div class="pr2"><div class="pn">Getting around</div><div class="on">Buses, boats, monorail, Skyliner at select resorts</div><div class="off">Drive and park, or a hotel shuttle</div></div>
</div>
<div class="med"><div class="l">THE CATCH</div><div class="x">The Swan, Dolphin, and Swan Reserve sit on Disney property and get early entry and evening hours, but guests there pay <b>$40 a day</b> to self-park at the hotel.</div></div>
<p class="src">Source: Walt Disney World, Resort Hotel Benefits, Early Theme Park Entry, Extended Evening Theme Park Hours, Lightning Lane, and Parking pages. Standard parking is the seasonal rate. Checked Dec. 20, 2026.</p>
'''
open('rj-rer-disney-on-vs-off-property-2026-12-20.html','w').write(card('7 Disney World Perks, On Property vs. Off',css,body))
