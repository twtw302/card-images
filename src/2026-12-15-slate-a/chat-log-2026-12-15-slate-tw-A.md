BATCH A LOG, December 15, 2026 (slate build run A, F1 and F2)

PROJECT WRITE REFUSED FOR BOTH CARDS. Projects project_write returned "would put the project over its maximum size" for both HTML files. Nothing was deleted to make room. Both HTML files (with __FACE__) are kept locally:
- /home/claude/work/slate/A/tw-cht-car-insurance-cost-every-state-2026-12-15.html
- /home/claude/work/slate/A/tw-cht-family-tax-credits-full-vs-shrink-2027-2026-12-15.html
Copies also in the session scratchpad. The 1:30 run cannot find them in the project until room is made and they are uploaded.

F1, TW-20261215-SLT-F1, What Car Insurance Costs in Every State (and Why Yours Might Be Higher)
- Recency: ledger-working.csv and fragments-1213-15.csv have no other TWTW card on this key; the Nov 4 card is the page's own (refresh). R.J. Weiss page has cars-insurance-five-premium-changes (Nov 23) and cars-insurance-when-to-reshop-8-moments (Dec 8), plus a dropped cost-by-brand rerun; none is a state average lookup. The "why higher" band names rating factors as the reason a bill differs from the state average, not premium changes or when to reshop. Overlap noted, not a same-question match.
- Lineage: Buffer read-only, The Ways To Wealth Facebook channel, sent posts Nov 4 (Chicago day): 18 posts listed, none about car insurance by state. Lineage left blank.
- Data: NAIC 2024 Auto Insurance Database Average Premium Supplement, published September 2026 (newest vintage; the full 2023/2024 report is not yet out). PDF downloaded from naic.org; Table 4 read for all 50 states and D.C. (51 of 51 rows, rounded to whole dollars), countrywide $1,431.63; Table 5 countrywide combined premium $1,612.81; definition from pages 2 and 4. 17 states and D.C. above the national figure.
- Rating factors: NAIC consumer insight on credit-based insurance scores (ZIP code, make/model/age, miles, credit score where allowed, not all states allow); Maine Bureau of Insurance factors page (garaging, 3 to 5 years of accidents and violations, vehicle type, claims). Limits and deductibles from the NAIC report itself. Which states ban or limit credit scoring was NOT verified, so the card says only "where your state allows it."
- Card: 6 numbered factors (title has no count). Table body 20px (allowed by assignment), factor text 21px; source and definition 15px.
- Render clean: scrollH = clientH, no overflow, viewed at 1080, 360, 200.

F2, TW-20261215-SLT-F2, Who Gets the Full Family Tax Credits in 2027 (and Where They Start to Shrink)
- Recency: Dec 13 family-tax-credits-2026-2027 (amounts by year), Dec 17 dependent care refresh, Jan 5 2027 CTC card. This card answers where each credit starts to shrink. No R.J. Weiss page card on these keys found in the ledger.
- Rev. Proc. 2026-35 downloaded from irs.gov and read: sec. 3.05 (CTC $2,300, refundable $1,800), sec. 3.06 (EITC table and $12,600 investment income limit). No care credit item in the rev proc, consistent with no indexing in section 21.
- Statute: P.L. 119-21 full text from govinfo read for sec. 70104 (CTC permanent, 24(i) indexing only the credit and refundable amounts) and sec. 70405 (new 21(a)(2) schedule, effective tax years after 2025). 26 U.S.C. 24 and 21 (2024 edition, govinfo) read for 24(b)(1) $50 per $1,000, 24(h)(3) $200,000 / $400,000, 24(h)(4) $500, and 21(c) $3,000 / $6,000. Cornell LII fetch for section 21 was blocked (permission request timed out); uscode.house.gov returned page not found; govinfo used instead. Section 32 statute text was not separately read; EITC figures rest on the revenue procedure.
- Computed: care credit 35% from AGI above $43,000; 20% floor above $103,000 single, $206,000 joint (1 point per $2,000 or fraction). FLAG FOR FACT-CHECK: the Dec 7 refresh of the child care credit card (TW-20261207-RER-10) says 20% "from $105,000 or $210,000 joint" and "35% from $45,000"; the statute's "or fraction thereof" puts those at above $103,000 / $206,000 and above $43,000. Its caption already says $43,000.
- Display choice: the EITC phaseout start ($24,660 single / $32,170 joint with children) is at display size because it is the lowest income at which any of these credits begins to shrink, and it is in red with its rows.
- Caption examples: CTC at $410,000 joint with 2 kids loses $500, keeps $4,100; care credit at $160,000 joint, $6,000 costs: excess $10,000 / $4,000 = 2.5, rounds up to 3 points, 32%, $1,920.
- Render clean: scrollH = clientH, viewed at 1080, 360, 200.

Both: compliance gate PASS; no em or en dashes; banned-word scan clean; P.S. included.
