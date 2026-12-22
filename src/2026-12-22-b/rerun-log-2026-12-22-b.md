RERUN LOG, Dec 22, 2026, Refresh build B (8:22 AM). Gap read from claude/refresh-eligible.md less the 4:50 builds. READY rows near the top were re-screened against a fresh Buffer scan (both pages, Dec 8 to Jan 30, 709 posts); most are blocked by a card on the same question sent or scheduled inside its spacing. 3 workers, 3 cards built, 3 skipped.

# Refresh build B, worker w1, December 22, 2026

## TW-20261222-RER-17
Original image (Buffer 696fef68a2e57b86d701e4f1, sent Jan 23, 2026, 396,044 impressions, 870x1080 non-standard canvas, no masthead, no footer photo): headline "The expanded SALT deduction in 2026: who actually benefits"; sections "What changed under the new law" ($10,000 to $40,400; covers state income, property, or sales tax; only if you itemize; rises slightly through 2029), "The income speed limit" (phase-out at $505,000 MAGI, $0.30 per $1; green/yellow/red band: up to $505k full, $505k to $606k shrinking, above $606k back to $10k), "Why many retirees still won't itemize" (couple 65+: standard deduction $32,200 + senior bonus $12,000 = $44,200), "Who benefits most in 2026" (four bullets, $200k to $500k), "The quick decision rule" bar chart ($32,200 joint vs SALT + mortgage + charity; single $16,100), bottom line box.

Key check: the 2026 figures were right for 2026 ($40,400 cap, $505,000 threshold, floor reached about $606,333). One framing error: the original added the $12,000 senior deduction to the standard deduction as the bar to clear for itemizing. Under 26 U.S.C. 63(b)(2) and 63(d) with 151(d)(5)(C), the senior deduction is allowed whether or not you itemize, so it does not raise the itemizing bar; the 2027 bar for a joint couple both 65+ is $33,200 + 2 x $1,700 = $36,600. The original also omitted the 63(f) additional standard deduction for age. The refresh corrects both.

## verification block
2025 SALT cap $40,000; 2026 $40,400; 2027 and 2028 and 2029 = 101% of prior year; 2030 on $10,000 | 26 U.S.C. 164(b)(7)(A), https://www.law.cornell.edu/uscode/text/26/164 | 2026-12-22 | PRIMARY
2027 cap $40,804 (101% x $40,400, computed) | 26 U.S.C. 164(b)(7)(A)(iii) | 2026-12-22 | PRIMARY (computed from statute; IRS has not printed a 2027 figure in Rev. Proc. 2026-35, which does not list it; the statute sets no rounding rule)
Threshold 2025 $500,000; 2026 $505,000; 2027 $510,050 (101%, computed) | 26 U.S.C. 164(b)(7)(B)(ii) | 2026-12-22 | PRIMARY (2027 computed)
Reduction 30% of MAGI over threshold, not below $10,000; reduction ends 2029 | 26 U.S.C. 164(b)(7)(B)(i),(iii) | 2026-12-22 | PRIMARY
Worked caps: $530,000 to $34,819; $550,000 to $28,819; $575,000 to $21,319; $600,000 to $13,819; floor at $612,730 | computed from 164(b)(7) | 2026-12-22 | PRIMARY (computed)
Married filing separately half the cap and half the threshold ($20,402; $255,025) | 26 U.S.C. 164(b)(6)(B) and (b)(7)(B)(i) | 2026-12-22 | PRIMARY
Same cap single and joint (no joint doubling) | 26 U.S.C. 164(b)(6)(B) | 2026-12-22 | PRIMARY
Taxes covered: state and local income (or sales, by election under 164(b)(5)) and real property taxes | 26 U.S.C. 164(a), (b)(5), (b)(6) | 2026-12-22 | PRIMARY
2027 standard deduction $16,600 single / MFS, $24,925 HOH, $33,200 joint | IRS Rev. Proc. 2026-35 sec. .15, https://www.irs.gov/pub/irs-drop/rp-26-35.pdf | 2026-12-22 | PRIMARY
2027 additional for age $1,700, $2,100 unmarried not surviving spouse (so $18,700 single, $27,025 HOH, $36,600 joint both 65+) | Rev. Proc. 2026-35 sec. .15(3) | 2026-12-22 | PRIMARY
Senior deduction $6,000 per person 65+, taxable years before 2029, reduced 6% of MAGI over $75,000 ($150,000 joint) | 26 U.S.C. 151(d)(5)(C), https://www.law.cornell.edu/uscode/text/26/151 | 2026-12-22 | PRIMARY
Senior deduction allowed to non-itemizers | 26 U.S.C. 63(b)(2), https://www.law.cornell.edu/uscode/text/26/63 | 2026-12-22 | PRIMARY
Worked case $23,000 + $11,000 = $34,000 vs $33,200 and $36,600 | arithmetic on the figures above | 2026-12-22 | PRIMARY (illustrative, labeled as a worked case; assumes no other itemized deductions)

## changes from the original
REFRESH FULL. RETITLE (colon removed; reader and year in title). THIN-COMPLETED: the three-band speed limit becomes a 6-row lookup with bars from $510,050 to the $10,000 floor; cap by year table 2025 to 2030 with thresholds; 2027 standard deduction for single, head of household, joint, under 65 and 65+; senior deduction row corrected; worked case in the takeaway; MFS line and sources in the footnote. Current TWTW master, 1080x1350, footer photo. Caption opens with two new sentences on the 2027 figures; the old caption's who-benefits paragraph is kept in updated form; the "$44,200" claim is replaced by the correction.

## compliance gate
PASS. No public figure, product, provider, rate, or offer; no free-money language; no engagement instruction; nothing poll-like or button-like; no URL or phone on the card; no historical return; not a restricted category; banned words and retired phrases checked (none). Template: boxed lookup.

## render
render.py: FACE CHECK PASS; DIAG over [] ; lastBottom 1222 < footerTop 1229. Viewed at full size and 200px: the blue and red bars and the table stripes read at thumbnail. Body text 22px or more, labels and header strips 16 to 17px; footnote 16px.

## TW-20261222-RER-18
SKIPPED. Gross-to-taxable-income worked example for 2027 answers the same reader question as the Dec 15 card "The 2027 Standard Deduction and Tax Brackets Are Set" (6b1c5081b64bd9c0f1e1c873) and leans on the same standard deduction table as TW-20261222-RER-17 planned for Dec 26; a 2027 salary-to-tax walk also ran on the R.J. Weiss page Dec 16 and Dec 20 (cross-page subject). Not built.

REFRESH BUILD B LOG, worker w2, December 22, 2026

## TW-20261222-RER-19
Original image (69fa129e0a9e3a4bc1000789, sent May 5, 2026, 481,113 impressions): retired red chrome with "DEALS. POINTS. HACKS." band, headline "7 Home Maintenance Tasks for Every 3 to 10 Years", deck "Each costs $50 to $1,000. One missed task can cost $10,000 or more." Every 3 to 5 years: re-caulk tubs and windows ($4 tube); replace washer supply hoses (burst hoses average $5,000+ in claims, $20); flush water heater (sediment cuts life from 12+ years to 7, $100 hired); roof inspection ($150 to $400). Every 7 to 10 years: clean air ducts and dryer vents ($450 to $1,000 per EPA, avoid $49 specials); sewer camera scope ($250 to $500 vs $3,000 to $25,000 dig); replace smoke (10 years, NFPA) and CO (5 to 7) detectors, about $30 each. Navy box: sewer scope first. Sources: EPA, NFPA, IBHS, Clark.com. Original caption on #thewaystowealthsavings.

Key check: the original's intervals and costs came from Clark.com. EPA does not recommend routine duct cleaning (only as needed); a tank water heater is flushed yearly by the maker's guidance, not every 3 to 5 years; no cost figure, the burst-hose claim average, the "12+ to 7 years" sediment claim, the CO "5 to 7 years" life, caulking, roof, or sewer-scope intervals could be read at a primary source, so all were dropped. Card rebuilt to 10 jobs supported by USFA, CPSC, ENERGY STAR, DOE, EPA, GE, and Rheem.

Recency screen (buffer-scan-b.tsv): TW smoke alarm 10-year rule card sent Dec 8 (single-rule card, different question; 25 days before the earliest date); RJ shutoff valve tweet Dec 26, RJ furnace emergency card Dec 26, RJ "How Long 12 Things in Your House Last" Dec 28 (lifespan, not schedule); TW homeowners policy card Dec 27, property tax Jan 2, downsizing Jan 3 (different questions). No repeat of this card inside 30 days. Earliest 2027-01-02.

## verification block
Smoke alarms: test monthly | U.S. Fire Administration, Smoke alarms, https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/smoke-alarms/ | 2026-12-22 | PRIMARY
Smoke alarms: replace 10 years from the manufacture date | U.S. Fire Administration, same page | 2026-12-22 | PRIMARY
Smoke alarm 9-volt batteries at least once every year | U.S. Fire Administration, same page | 2026-12-22 | PRIMARY
CO and smoke alarms: test monthly, replace batteries annually | CPSC, CO Alarms, https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center/CO-Alarms | 2026-12-22 | PRIMARY
Dryer lint filter: clean before and after each cycle; clean the back of the dryer where lint builds up | U.S. Fire Administration, Clothes dryer fire safety flyer, https://www.usfa.fema.gov/downloads/pdf/publications/clothes_dryer_fire_safety_flyer.pdf | 2026-12-22 | PRIMARY
HVAC filters: inspect, clean, or change once a month | ENERGY STAR, Maintenance checklist, https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist | 2026-12-22 | PRIMARY (DOE energy.gov Maintaining your air conditioner says every month or two during the cooling season; consistent)
Annual pre-season contractor check-up: cooling in spring, heating in fall | ENERGY STAR, same page | 2026-12-22 | PRIMARY
GFCI: test at least once a month | CPSC Fact Sheet "What is a GFCI?", https://www.cpsc.gov/s3fs-public/099_0.pdf | 2026-12-22 | PRIMARY
Chimney and heating equipment cleaned and inspected each year by a professional | U.S. Fire Administration, Heating fire safety, https://www.usfa.fema.gov/prevention/home-fires/prevent-fires/heating/ | 2026-12-22 | PRIMARY
Fuel-burning furnace, stove, or fireplace serviced before each heating season | EPA, Should You Have the Air Ducts in Your Home Cleaned?, https://www.epa.gov/indoor-air-quality-iaq/should-you-have-air-ducts-your-home-cleaned | 2026-12-22 | PRIMARY
Air ducts: not routinely, only as needed (visible mold, vermin, excessive dust or particles released from registers) | EPA, same page | 2026-12-22 | PRIMARY
Tank water heater: flush once a year, every 6 months with hard water; sediment reduces efficiency and increases wear | Rheem (manufacturer), https://www.rheem.com/water-heating/articles/how-often-to-flush-your-water-heater-and-how-to-do-it/ | 2026-12-22 | PRIMARY (manufacturer standard; DOE Building America page confirms sediment reason but gives no interval)
Washer fill hoses: replace every 5 years or when installing a new washer | GE Appliances support, https://products.geappliances.com/appliance/gea-support-search-content?contentId=37076 | 2026-12-22 | PRIMARY (manufacturer standard)
No SECONDARY ONLY lines.

Changes from the original: RETITLE ("7 Home Maintenance Tasks for Every 3 to 10 Years" to "10 Jobs Your House Needs, and How Often to Do Each"); THIN-COMPLETED 7 to 10 jobs; all dollar figures removed; caulking, roof inspection, and sewer scope removed (no agency or maker interval found); duct cleaning moved to "If needed" in red with the EPA takeaway; water heater to yearly; smoke and CO split into monthly test and 10-year smoke replacement; added lint filter, HVAC filters, GFCI, HVAC tune-up, chimney; TWTW navy master, HOME topic mark, footer photo; sources line replaces Clark.com; hashtag moved from #thewaystowealthsavings to #thewaystowealthhome; caption rewritten (old caption figures unsupported).

Compliance gate: PASS. No public figure, product offer, rate, bonus, link, or engagement instruction; brand names (GE, Rheem) named in type as sources of maintenance intervals only, no logos; no free-money language; no banned words or retired phrases; no button or poll look (frequency pills are labels in a table, not controls); not a restricted category. Headline 0B: no colon, reader in the title ("Your House"), counted, two-part ", and" promise, 10 words, no percent sign.

Render: FACE CHECK PASS; DIAG over [] ; lastBottom 1224 below footerTop 1229; 1080x1350. Viewed full size, 360 and 200: frequency pills and red last row read as stripes at 200px. First render overflowed by about 240px; group header rows removed (the pills carry the grouping) and framing shortened to one line.

## TW-20261222-RER-20
SKIPPED at the recency screen, nothing built. Original 6aac4803e900010b7d394b51 (sent Sept 20, 2026, 198,270 impressions; caption "One of the easiest things to miss after someone dies is their mail."). The Ways To Wealth already sent 6b22841134ba6f6edeffdb6b on Dec 17, 2026 ("After a loved one dies, their mail keeps coming..."): the same reader question with the same facts (PS Form 3575 in person by the executor, death certificate alone not enough, 60 days for periodicals, 12 months for First-Class, update senders directly), with the Marketing Mail line already replaced by the Deceased Do Not Contact List. It reads as this card's refresh, 5 days ago, so the same card is inside 30 days. Earliest a refresh could run: 2027-01-16 (30 days after Dec 17), and only if the Dec 17 post is not already logged as this lineage's refresh.

LOG, Refresh build B worker w3, December 22, 2026

## RJ-20261222-RER-03
Original image (6afa091dc5b364e06279b4a0, sent Nov 16, 2026, 618,296 Buffer impressions): R.J. Weiss page red masthead, already in current chrome with footer photo. "6 Things to Change Before Your First 2027 Paycheck", deck "The IRS raised the limits. Your paycheck won't follow on its own." Three-column table (Change this / 2027 number / What to know): 401(k) or 403(b) $25,500 up $1,000, add $38.46 a check; catch-up 50+ $8,500 up $500, total $34,000, add $57.69; catch-up 60 to 63 $11,750 in place of $8,500, $37,250 in all, drops back at 64; Roth catch-up $155,000 2026 wage line (red); HSA $4,500 self / $9,000 family, +$1,000 at 55; health FSA $3,500 up $100, carryover $700. Takeaway band "A higher limit doesn't change your check. A new election does." Sources line Notice 2026-66, Rev. Proc. 2026-24, Rev. Proc. 2026-35.

Key check: every figure on the original held at the primary source today. Completed with two more paycheck elections the same sources support: dependent care FSA (26 U.S.C. 129(a)(2)(A), $7,500 / $3,750 MFS) and the 2027 qualified transportation fringe ($350 a month transit and vanpool, $350 parking, up from $340). Headline count 6 to 8. Recency: no paycheck-election card on the page Dec 8 to Jan 30; Dec 16 pay stub and Dec 19 year-end moves are 2026 questions; Dec 22 "5 Ways to Put Too Much in Your 401(k) or IRA" and Dec 25 "5 Most Common 401(k) Matches" are different questions. The other page's Dec 22 contribution-limits-by-age card is a retirement-saver lookup; this card stays about paycheck elections.

## verification block
401(k)/403(b)/TSP deferral $25,500, from $24,500 | IRS Notice 2026-66, https://www.irs.gov/pub/irs-drop/n-26-66.pdf | 2026-12-22 | PRIMARY
457(b) governmental limit $25,500 (caption) | IRS Notice 2026-66 | 2026-12-22 | PRIMARY
Catch-up 50+ $8,500, from $8,000 | IRS Notice 2026-66 | 2026-12-22 | PRIMARY
Catch-up ages 60 to 63 $11,750 | IRS Notice 2026-66 | 2026-12-22 | PRIMARY
Roth catch-up wage threshold $155,000 (2026 wages, applies to 2027 catch-ups) | IRS Notice 2026-66 | 2026-12-22 | PRIMARY
Roth catch-up rule: FICA wages (3121(a)) from the sponsoring employer, prior year; plan without Roth option cannot allow catch-up | 26 U.S.C. 414(v)(7)(A),(B), https://www.law.cornell.edu/uscode/text/26/414 | 2026-12-22 | PRIMARY
Box 3 not reduced by 401(k) deferrals | 26 U.S.C. 3121(v)(1)(A), settled rule, not re-read today | 2026-12-22 | SECONDARY ONLY (settled rule)
HSA $4,500 self / $9,000 family | Rev. Proc. 2026-24, https://www.irs.gov/pub/irs-drop/rp-26-24.pdf | 2026-12-22 | PRIMARY
HSA 55+ additional $1,000 | 26 U.S.C. 223(b)(3)(B), https://www.law.cornell.edu/uscode/text/26/223 | 2026-12-22 | PRIMARY
Health FSA $3,500, carryover $700 | Rev. Proc. 2026-35 sec. .16, https://www.irs.gov/pub/irs-drop/rp-26-35.pdf | 2026-12-22 | PRIMARY
Health FSA "up $100" (2026 $3,400, carryover $680) | Rev. Proc. 2025-32 sec. .15, https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | 2026-12-22 | PRIMARY
Dependent care FSA $7,500 / $3,750 MFS | 26 U.S.C. 129(a)(2)(A), https://www.law.cornell.edu/uscode/text/26/129 | 2026-12-22 | PRIMARY
Dependent care: child under 13 (qualifying individual) | 26 U.S.C. 21(b)(1), via 129(e)(1), not re-read today | 2026-12-22 | SECONDARY ONLY (settled rule)
Commuter $350 a month transit/vanpool, $350 parking, 2027 | Rev. Proc. 2026-35 sec. .18 | 2026-12-22 | PRIMARY
Commuter "up $10" (2026 $340) | Rev. Proc. 2025-32 sec. .16 | 2026-12-22 | PRIMARY
Math: $1,000/26 = $38.46; $1,500/26 = $57.69; $25,500 + $8,500 = $34,000; $25,500 + $11,750 = $37,250; $25,500/$80,000 = 31.9%; /$120,000 = 21.3%; $34,000/$80,000 = 42.5% | recomputed | 2026-12-22 | PRIMARY
Health FSA mid-year change needs a qualifying event (caption) | Treas. Reg. 1.125-4, settled rule, not re-read today | 2026-12-22 | SECONDARY ONLY (settled rule)
General-purpose health FSA ends HSA eligibility; limited-purpose FSA allowed (author reply 2) | 26 U.S.C. 223(c)(1), settled rule, not re-read today | 2026-12-22 | SECONDARY ONLY (settled rule)

Changes from the original: 6 rows to 8 (dependent care FSA, commuter benefit); headline count 6 to 8; pill now "Work & pay, 2027 limits"; source line adds 26 U.S.C. 129 and drops "assume" wording to "Per-check math assumes 26 paychecks"; row 1 now says "Maxed out in 2026?"; caption opens with two new sentences on the added rows and the re-check, new P.S., new first comment (adds the 50-plus percentage), two new author replies, IG caption.

Compliance gate: PASS. No public figure, no product or provider, no free-money language, no engagement instruction (first comment ends with a question from the reader's life), no URL or phone number on the card, no button or poll shapes, no percent sign or dollar figure in the title, no colon, counted list. Current P.S. Banned and retired phrases: none.

Render: FACE CHECK PASS; DIAG over [], lastBottom 1214 < footerTop 1234; full size, 360 and 200 checked; at 200px the dollar column and row stripes read.

## RJ-20261222-RER-04 (screen only, SKIPPED)
Original 6afcb487ca5f4f8df9cfde73 "Update These 9 Things Today to Help Keep Hackers Out" not built. Same reader question (which account and device settings to update against hackers) is already on the page within 7 days of Jan 2: "6 Security Settings to Change on Your Laptop" scheduled Jan 2, 2027 (6b28328f544619e16033fab4), the CyberSecLad 5 ways post Dec 26 (6b298db8451c73fc3362a44b), the saved-password breach check Dec 26 (6b26dd84425e7504c455f033), and "6 Settings That Protect Your Financial Accounts" Dec 23 (6b1c5197493a6639d4907edd). Earliest clean date would be about Jan 10, 2027; left for a later run.
