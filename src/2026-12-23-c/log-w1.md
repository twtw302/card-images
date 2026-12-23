# Refresh build C worker w1 log, Dec 23, 2026

## TW-20261223-RER-09
Original image (Buffer 6aa2adc5ff0a8f4d68fcae5b, sent Sep 12, 2026 Chicago): TWTW boxed card in the older chrome (no footer photo). Headline "Your State May Pay Your Entire Part B Premium"; framing "It's called a Medicare Savings Program. Here's who may qualify and how to apply."; hero $2,435 PER YEAR beside "The 2026 standard Part B premium is $202.90 a month"; table "2026 federal monthly income limits": QMB $1,350 / $1,824, Part B premium plus deductibles, copays and coinsurance; SLMB $1,616 / $2,184, Part B premium; QI $1,816 / $2,455, Part B premium; box "Don't assume you make too much" (states may allow higher limits; resource limit $9,950 single, $14,910 couple; Extra Help); box "How to check" (state Medicaid office; SHIP; apply even if over).

Key check: buffer-scan-c.tsv Dec 23 to 30 has no Medicare Savings Program card; Medicare cards on other questions Dec 23 (IRMAA income), Dec 24 (travel), Dec 26 (dentures), Dec 27 (mistakes; Roth and IRMAA), Dec 28 (couple's costs), Dec 29 (Part D), Dec 30 (hearing aids, SHIP phones). Ledger-working: no MSP key; TW-20261119-CHT-XHELP (Extra Help resource limit, Nov 21) is a different question. Same card not run inside 30 days. Earliest 2026-12-24, kept out of slots adjacent to the other Medicare cards.

## verification block
2027 standard Part B premium $209.40 a month (from $202.90) | CMS fact sheet "2027 Medicare Parts A & B Premiums and Deductibles," Nov 17, 2026, https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles | 2026-12-23 | PRIMARY
2027 Part B deductible $292 | same CMS fact sheet | 2026-12-23 | PRIMARY
$2,512.80 a year | computed 209.40 x 12 | 2026-12-23 | PRIMARY (arithmetic)
QMB pays Part A premium (if any), Part B premium, deductibles, coinsurance, copayments | Medicare.gov, Medicare Savings Programs, https://www.medicare.gov/basics/costs/help/medicare-savings-programs | 2026-12-23 | PRIMARY
QMB 2026 income $1,350 single / $1,824 couple | Medicare.gov MSP page | 2026-12-23 | PRIMARY
SLMB 2026 income $1,616 / $2,184; pays Part B premium only | Medicare.gov MSP page | 2026-12-23 | PRIMARY
QI 2026 income $1,816 / $2,455; Part B premium; reapply every year; first come, first served; only for people with no other Medicaid | Medicare.gov MSP page | 2026-12-23 | PRIMARY
Resource limit $9,950 / $14,910 for QMB, SLMB, QI (2026) | Medicare.gov MSP page | 2026-12-23 | PRIMARY
2027 MSP limits not yet posted; "these limits go up each year" | Medicare.gov MSP page still shows 2026 | 2026-12-23 | PRIMARY
Income limits slightly higher in Alaska and Hawaii; some states don't count certain income or resources; apply even if you don't think you qualify | Medicare.gov MSP page | 2026-12-23 | PRIMARY
QMB providers can't bill for Medicare-covered cost sharing | Medicare.gov MSP page | 2026-12-23 | PRIMARY
Qualifying for QMB, SLMB, QI gives Extra Help | Medicare.gov MSP page | 2026-12-23 | PRIMARY
QDWI pays Part A premium only for certain working people with disabilities | Medicare.gov MSP page | 2026-12-23 | PRIMARY
Apply through the state (Medicaid office) | Medicare.gov MSP page ("These programs are run by your state. Contact your state to apply") | 2026-12-23 | PRIMARY
What counts as a resource (first comment) | Medicare.gov MSP page, "What counts in resource limits?" | 2026-12-23 | PRIMARY
SHIP free counseling | long-standing program, not re-read today | 2026-12-23 | SECONDARY ONLY (settled rule)

Changes from the original: retitled (year, $209.40, count of 3 programs, "Entire" dropped); hero moved from $2,435 (2026) to a 3-cell strip $209.40 / $2,512.80 / $292 (2027 CMS); income table relabeled "2026, the latest posted; they rise each year"; QMB coverage completed (Part A premium); QI reapply rule; resource limit as a table row; Alaska/Hawaii line; footnote adds QMB no-billing, QI first come first served, and QDWI; current master with footer photo; caption opens with two new sentences on the 2027 premium and deductible; new P.S.; new first comment and replies. Original caption's "$202.90" opening replaced.

Compliance gate: PASS. No public figure, no product, no free-money language (no "free", "claim", "you're owed"; benefits stated as agency rules with the state office as the step), no engagement instruction, no URL or phone number on the card, nothing button-like. Not a scam/death topic. Banned and retired phrases: none found. Title has no colon, no percent sign, 13 words.

Render: FACE CHECK PASS; DIAG over [] ; lastBottom 1217 < footerTop 1229. Full size, 360 and 200 checked: at 200px the three dollar figures and the table stripes read. Body text 22px; strip labels 19px and footnote 15px (supporting labels).
