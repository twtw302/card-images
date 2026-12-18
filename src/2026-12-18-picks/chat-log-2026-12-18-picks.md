# Log, December 18 slate picks build run

Run: one-time build, started about 3:02 PM CT. Six parallel workers, one per card. Buffer read-only checks: both pages' scheduled queue through Jan 20 and sent posts Dec 16 to 18; key-index.csv read. Combined files written by the parent run.

After the workers: a second read of OPM's survivor benefits page confirmed P3's FERS and CSRS rows; DFAS and TRS of Texas pages could not be read (access refused). bls.gov CPS table 11b was read only in part and OEWS national medians were refused, so P6 stays HOLD with no figures on the card.

## P1

# P1 build log, December 18, 2026 (TW-20261218-PK-P1)
Sources fetched today:
- https://www.cms.gov/files/document/2027-announcement.pdf (Table V-2: deductible $615/$700; OOP threshold $2,100/$2,400; LIS copays)
- https://www.cms.gov/files/document/july-28-2026-parts-c-d-announcement.pdf ($38.99 x 1.06 = $41.33; BBP 2027 $41.33)
- https://www.cms.gov/newsroom/fact-sheets/medicare-part-d-2027-national-average-monthly-bid-amount-information (BBP $41.33; demonstration discontinued end of 2026)
- https://www.medicare.gov/basics/costs/medicare-costs ("$2,100 (in 2026) ($2,400 in 2027)", cap includes deductible and Extra Help payments)
- https://www.medicare.gov/prescription-payment-plan , /before-payment-option , /using-payment-option (voluntary, no interest or fees, cap applies, switching plans ends participation)
- https://www.cms.gov/newsroom/fact-sheets/contract-year-2026-policy-and-technical-changes-medicare-advantage-program-medicare-prescription-final (automatic election renewal for the next calendar year unless the enrollee opts out)
- Project: 11579medicarecosts.pdf (2026 base premium $38.99; base premium used for late penalty and IRMAA amounts)
Title: "4 Numbers That Changed" to "4 Things That Changed" (row 4 is the payment plan rule). Render: 1080x1350, headline 95.4%/92.9%, footer gap 51px, face check pass, body 22px+, labels/footnote 15 to 16px. Thumbnail: $2,400 hero and the two value columns read at 200px.
Queue: TWTW Part D penalty/base premium card scheduled Dec 22 9:31 AM; earliest Dec 29.

## P2

# P2 log, TW-20261218-PK-P2, Dec 18, 2026
Separate-pages check: R.J. Weiss page post of Nov 21, 2026 (Buffer, sent 2026-11-21T20:16Z) was "Where the Average Household's $81,905 Went in 2025", all-household categories only, no age table. P2 uses the age-of-reference-person table: different question and table. Caption avoids its $81,905 opening.
Sources (BLS Consumer Expenditure Surveys 2025, read Dec 18, 2026 on data.bls.gov series pages):
https://data.bls.gov/timeseries/CXUTOTALEXPLB0401M through ...LB0409M (and the same pattern for FOODTOTL, HOUSING, TRANS, HEALTH, INCBEFTX, INSPENSN). LB04 = age of reference person; 01 all, 02 under 25, 03 25-34, 04 35-44, 05 45-54, 06 55-64, 07 65+, 08 65-74, 09 75+.
Release: https://www.bls.gov/news.release/archives/cesan_10292026.htm (Oct 29, 2026; www.bls.gov returned 403 here; api.bls.gov hit its daily limit).
Build: 1080x1350, footer gap 18px, headline lines 81.6/47.4/57.7% (third is the smaller sub line), body 22px+, header labels 15px uppercase, monthly 16px, footnote 15px. Face check PASS. No dashes. Thumbnail: totals and bars readable at 200px.

## P3

# P3 log, Dec 18, 2026
Searches run (WebSearch, standard): OPM FERS survivor; DFAS SBP cost; OPM CSRS reduction; TRS Texas payment options.
Primary pages found, not read (page reader not available to this worker; curl to opm.gov and dfas.mil returned 403):
- https://www.opm.gov/retirement-center/fers-information/survivors/tabs/overview/
- https://www.opm.gov/retirement-center/csrs-information/survivors/tabs/spouse/
- https://www.opm.gov/frequently-asked-questions/retire-faq/post-retirement/how-is-the-reduction-calculated/
- https://www.dfas.mil/RetiredMilitary/provide/sbp/cost
- https://militarypay.defense.gov/Benefits/Survivor-Benefit-Plan/Costs-and-Benefits/Spouse-Coverage
- https://trs.texas.gov/Pages/active_member_annuity_payment_options.aspx
- https://www.trs.texas.gov/TRS%20Documents/instructions-for-service-retirement.pdf
Worked example in caption: CSRS $30,000 base: 2.5% x 3,600 = 90; 10% x 26,400 = 2,640; total 2,730.
Render: 1080x1350, headline 92.1/79.6/78.5%, footer gap 41, face check pass; labels 15 to 19px are column heads and sub-labels only; body 22px+.
Status HOLD: all rows SECONDARY ONLY.

## P6

P6 log, Dec 18 2026
- WebSearch found the sources: https://www.bls.gov/cps/cpsaat11b.htm (also .pdf) and https://www.bls.gov/news.release/ocwage.t01.htm (OEWS May 2025). Search returns titles and URLs only, no figures.
- curl to https://www.bls.gov/cps/cpsaat11b.htm returned 403 Access Denied; a retry with browser headers was refused by the session's permission check. The web-fetch agent cannot be spawned from a worker.
- Result: HOLD with a layout-only draft HTML; nothing claimed as checked.

## P7

# P7 log, RJ-20261218-PK-P7, Dec 18, 2026
Sources fetched today (text saved locally, read in full):
- https://www.fdic.gov/bank-failures/when-bank-fails-facts-depositors-creditors-and-borrowers ($250,000 per depositor, per insured bank, per ownership category; FDIC as insurer and receiver; written notice; no depositor lost insured deposits since 1933)
- https://www.fdic.gov/bank-failures/payment-depositors (P&A most common; payoff; goal within two business days; direct deposits incl. Social Security redirected; offices reopen next business day; checks in a payoff returned unpaid, not a credit mark; Receiver's Certificate; safe deposit box access next business day)
- https://www.fdic.gov/bank-failures/priority-payments-and-timing (uninsured dividends over several years)
- https://www.fdic.gov/bank-failures/borrowers (obligation to pay unchanged; notified within a few days)
- https://fdic.gov/bank-failures/borrowers-guide-fdic-insured-bank-failure
- https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance (covered and not covered products; ownership categories)
Design: render 1080x1350, headline lines 89.6% and 86.3% centered, footer gap 38px, face check PASS, body 22px+ (labels 15px uppercase, source line 14px), thumbnail shows $250,000 hero and numbered rows. No bank named. Title unchanged.
Repo copy: /home/claude/card-images/src/2026-12-18-picks/rj-cht-bank-fails-5-things-money-2026-12-18.html (not committed).

## U1

# U1 log, Dec 18, 2026 (RJ-20261218-PK-U1)
- https://support.google.com/youtubetv/answer/9285852 : read via curl. "The new price for a main plan is $89.99 per month. This change takes effect on December 3, 2026, for new members, and existing members will see the updated price on their bill starting January 6, 2027." "You will be billed the updated price on your next bill that occurs on or after January 6, 2027." Promotions and trials honored. Old standard pre-tax price $82.99. Genre plans "starting at $54.99/mo" (this is a new-user promo; left off the card).
- https://support.google.com/youtubetv/answer/16865391 : plan list (Sports, Sports + News, ... Entertainment + Family); DVR content lost from removed channels returns if re-upgraded within 21 days.
- https://tv.youtube.com/welcome/ (headless browser): YouTube TV $89.99/mo; Sports Plan $64.99/mo (30+ channels); Sports + News $71.99/mo regular (new users $54.99 for 6 months, ends 2/28/2027), "Includes local channels"; main plan new users $74.99 for 4 months.
- https://pluto.tv/ "All free, no payment required. Ever."; https://tubitv.com/ "Watch Free Movies and TV Shows Online"; https://therokuchannel.roku.com/ "Enjoy thousands of free movies, shows, and 500+ live TV channels"; https://www.samsungtvplus.com/ "Find free movies, TV channels and shows on demand".
- https://www.fcc.gov/media/engineering/dtvmaps and /consumers/guides/antennas-and-digital-television : 403 Access Denied (curl and headless browser). Antenna line SECONDARY ONLY.
- Queue: no streaming card on the R.J. Weiss page scheduled through Jan 20; last streaming-price card Dec 11.
- Render: 1080x1350, headline fills 80 to 92%, footer gap 31px, face check pass, body 22px+ (labels 15 to 16px uppercase, source line 14px), no dashes. Thumbnail: $89.99 and both dates readable at 200px.
