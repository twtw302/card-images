# Independent fact-check, 8 list cards, Dec. 20, 2026

Checked against primary sources where they could be reached on Dec. 20, 2026. Compliance scan on all 8 cards: no em or en dashes in any HTML or in caps.json; no colon in any title; no free-money language; no phone numbers in captions; no invented first-person claims; no voting content; health content stays at coverage and cost. Two retired phrases from Section 5.2 were found (ABROAD card subhead and ABROAD fc); fixes below.

Pages that could not be fetched (blocked or site error): 29 CFR 1625.22 (eCFR and Cornell), DOL COBRA FAQ, eCFR 42 CFR 424 subpart H, Medicare.gov "how to get prescriptions" (mail order). Where a claim rests only on these, it is marked below.

Summary: ABROAD PASS WITH FIX. SNOWBIRD PASS WITH FIX. SEVERANCE PASS WITH FIX. FINALRETURN PASS WITH FIX. EARNREC PASS WITH FIX. JOBOFFER PASS. WARRANTY PASS. RX PASS WITH FIX. No HOLDs.

---

## TW-20261220-LST-ABROAD: PASS WITH FIX

Verified:
- Medicare usually doesn't cover care outside the U.S., with rare exceptions; Part B on a ship in a U.S. port or no more than 6 hours from one, with a doctor legally allowed to practice on board, regardless of emergency; the 3 foreign-hospital situations; Part D doesn't cover drugs bought abroad; Part D covers all ACIP-recommended vaccines with no copay or deductible. https://www.medicare.gov/coverage/travel-outside-the-u.s.?lang=en (PRIMARY)
- Foreign travel emergency at 80% in Medigap C, D, F, G, M, N; not in A, B, K, L. https://www.medicare.gov/health-drug-plans/medigap/basics/compare-plan-benefits (PRIMARY)
- $250 foreign travel deductible is separate from the high-deductible F and G deductible (r1). https://www.medicare.gov/publications/02110-medigap-guide-health-insurance.pdf (PRIMARY)
- First 60 days, $50,000 lifetime: not stated on Medicare.gov; standardized NAIC benefit carried in state Medigap rules (builder's Florida OIR FAQ; e.g. South Dakota med supp rules https://dlr.sd.gov/insurance/admin_rules/admin_rules_final/med_supp_052025.pdf, Indiana SHIP). Treat as state-regulator source, acceptable.
- r2: consistent with "no more than 6 hours away from a U.S. port when you get the services."

Fixes:
1. Card HTML (ABROAD.html), row 6 description. Medicare.gov requires a medical emergency for the Canada route; the card omits it.
   - Old: `Most direct route, no unreasonable delay, and closer than a U.S. hospital that can treat you.`
   - New: `An emergency on the most direct route, with no unreasonable delay, and closer than a U.S. hospital that can treat you.`
   - Source: https://www.medicare.gov/coverage/travel-outside-the-u.s.?lang=en ("when a medical emergency occurs"). Re-render and check row fit.
2. Card HTML, row 4 description. Medicare.gov says ACIP vaccines "including certain vaccines you might need before you travel"; it does not name yellow fever, and that shot is given only at certified centers that may not bill a Part D plan.
   - Old: `Part D covers ACIP-recommended vaccines, such as yellow fever, with no deductible or copay.`
   - New: `Part D covers ACIP-recommended vaccines, including some you need before a trip, with no deductible or copay.`
   - Caption (cap), same reason. Old: `travel shots recommended by the CDC's vaccine committee, like yellow fever, are covered by Part D with no deductible or copay.` New: `travel shots recommended by the CDC's vaccine committee are covered by Part D with no deductible or copay.`
   - Source: same Medicare.gov travel page.
3. Card HTML, subhead line 2 (retired phrase "Here is what", Section 5.2).
   - Old: `Here is what it does pay, and what fills the gap.`
   - New: `These are the bills it does pay, and what fills the gap.`
4. fc (retired phrase "trips people up", Section 5.2).
   - Old: `The rule that trips people up: Medigap's foreign travel benefit only covers`
   - New: `Two limits to know. Medigap's foreign travel benefit only covers`

---

## TW-20261220-LST-SNOWBIRD: PASS WITH FIX

Verified:
- NY statutory resident: permanent place of abode maintained for substantially all of the year plus 184 or more days in NY; any part of a day counts; days anywhere in the state count (fc correct). https://www.tax.ny.gov/pit/file/nonresident-faqs.htm (PRIMARY)
- Florida homestead up to $50,000; first $25,000 all taxes incl. school; second $25,000 on assessed value over $50,000, non-school only; permanent residence by Jan. 1; DR-501 by March 1 (card, caption, r1). https://floridarevenue.com/property/Documents/pt113.pdf (PRIMARY)
- MA visitor/traveler programs for enrollees out of area more than 6 but less than 12 months, CY2027 guidance sec. 20.3; required disenrollment for extended absence sec. 60.2.1.2. https://www.cms.gov/files/document/cy-2027-c-d-enrollment-disenrollment-guidance.pdf (PRIMARY)
- Declaration of Domicile, Fla. Stat. 222.17: not re-fetched; consistent with statute as known. Low risk.

Fixes:
1. Card HTML (SNOWBIRD.html) row 2, and caption. NY requires the home be kept for substantially all of the year; "keep a home there" alone overstates who is caught.
   - Card old: `New York taxes you as a resident if you keep a home there and spend` New: `New York taxes you as a resident if you keep a year-round home there and spend`
   - Caption old: `if you keep a home there and spend 184 days or more in the state` New: `if you keep a year-round home there and spend 184 days or more in the state`
   - Source: https://www.tax.ny.gov/pit/file/nonresident-faqs.htm
2. r2 (Advisor Bar: a reader could leave an Advantage plan and be refused Medigap).
   - Old: `If your Advantage plan has no visitor program, Original Medicare with a Medigap policy is the setup that travels between states without a network.`
   - New: `If your Advantage plan has no visitor program, Original Medicare with a Medigap policy travels between states without a network. Outside your first Medigap enrollment window, most states let insurers turn you down for health reasons, so check before you leave a plan.`
   - Source: https://www.medicare.gov/health-drug-plans/medigap/basics/when-can-i-buy-medigap (Medigap open enrollment and guaranteed issue rights).

---

## TW-20261220-LST-SEVERANCE: PASS WITH FIX

Verified:
- Pub. 15 (2027): supplemental wage withholding rate remains 22% (37% over $1 million); severance payments are wages subject to income tax withholding. https://www.irs.gov/publications/p15 (PRIMARY)
- Separation from service in or after the year you turn 55; age 50 for public safety employees in governmental plans; does not apply to IRAs (card, caption, fc). https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-tax-on-early-distributions (PRIMARY)
- Severance pay is listed as a special payment; usually doesn't affect benefits when for work before retirement. https://www.ssa.gov/faqs/en/questions/KA-01987.html (PRIMARY)
- COBRA isn't group health plan coverage for the Part B SEP; 8-month period tied to the end of employment or coverage, whichever first. https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start (PRIMARY)
- 21/45/7 days, written advice to consult an attorney, waiver written to be understood, may sign early (r1): 29 CFR 1625.22. Fetch was blocked on eCFR and Cornell; figures match the regulation as published (OWBPA, 29 U.S.C. 626(f)). Flag as NOT RE-FETCHED; R.J. may accept, values are long-standing statutory text.
- COBRA 18 months, 102%: DOL page blocked; statutory (29 U.S.C. 1162). NOT RE-FETCHED, long-standing.

Fix:
1. Card HTML (SEVERANCE.html) row 7, and caption. The 8-month SEP begins the month after employment or coverage ends.
   - Card old: `Part B's 8-month window starts when the job or its coverage ends, whichever is first.` New: `Part B's 8-month window starts the month after the job or its coverage ends, whichever is first.`
   - Caption old: `Your 8-month window for Part B starts when the job or its coverage ends, whichever comes first.` New: `Your 8-month window for Part B starts the month after the job or its coverage ends, whichever comes first.`
   - Source: https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start ; 42 CFR 407.20. Re-render and check row fit.

---

## TW-20261220-LST-FINALRETURN: PASS WITH FIX

Verified against IRS Pub. 559 https://www.irs.gov/publications/p559 (PRIMARY): due April 15 following the year of death; no joint return if the spouse remarried before year end; full standard deduction regardless of date of death; after-death interest and dividends on separate 1099s, not the final return; medical expenses paid within 1 year after death, election by statement "in duplicate" (r1 correct); Form 1310 exceptions (joint return by spouse; court-appointed representative with copy of court certificate); DECEASED, name, date of death across top; personal representative signs, spouse also signs joint, with no representative spouse signs "Filing as surviving spouse"; Form 56; qualifying surviving spouse for 2 years after the year of death.

Fixes:
1. fc. Qualifying surviving spouse requires a dependent child, not just a child at home.
   - Old: `A surviving spouse with a child at home may also file at joint rates for the next 2 years.`
   - New: `A surviving spouse with a dependent child may also be able to file at joint rates for the next 2 years.`
   - Source: https://www.irs.gov/publications/p559 (Qualifying surviving spouse); IRS Pub. 501.
2. Caption. The election treats the expense as paid when the care was given, which can be a prior year (an amended return), not always the final return.
   - Old: `they can be treated as paid by the person who died and deducted on the final return.`
   - New: `they can be treated as paid by the person who died when the care was given, which is usually on the final return.`
   - Source: https://www.irs.gov/publications/p559 (Medical expenses).

---

## TW-20261220-LST-EARNREC: PASS WITH FIX

Verified:
- Time limit 3 years, 3 months, 15 days after the year; exceptions exist (r2 correct). https://www.ssa.gov/OP_Home/handbook/handbook.14/handbook-1423.html and https://www.ssa.gov/faqs/en/questions/KA-02603.html (PRIMARY)
- W-2s and pay stubs helpful. KA-02603.
- 35 highest years; W-2 Box 3 Social Security wages vs Box 1 (r1); Schedule SE: standard, consistent with SSA and IRS W-2 instructions.

Fix:
1. SSA says you "may be able to" request a correction online; the card and caption state it flatly.
   - Card HTML (EARNREC.html) old: `Ask for a correction online in your my Social Security account, or by phone or at an office.` New: `You may be able to ask for a correction online in your my Social Security account, or by phone or at an office.`
   - Caption old: `You can ask for a correction online, by phone, or at an office, and it helps to have the W-2s or pay stubs in hand.` New: `You may be able to ask for a correction online, or you can call or visit an office, and it helps to have the W-2s or pay stubs in hand.`
   - Source: https://www.ssa.gov/faqs/en/questions/KA-02603.html

---

## RJ-20261220-LST-JOBOFFER: PASS

Verified:
- BLS ECEC, September 2026, released Dec. 16, 2026: private industry $47.39 per hour worked, wages $33.17, benefits $14.22, 30.0%. Arithmetic: 33.17 + 14.22 = 47.39; 33.17 / 47.39 = 0.700 ("about 70 cents"). https://www.bls.gov/news.release/ecec.nr0.htm (PRIMARY)
- Employer contributions: 3-year cliff or 6-year graded; employee deferrals always 100% vested (fc). https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-vesting (PRIMARY)
- 90-day waiting period limit, 29 CFR 2590.715-2708: not re-fetched (eCFR blocked); long-standing rule. Low risk.
- Compliance: IG copy, r1, r2 clean.

---

## RJ-20261220-LST-WARRANTY: PASS

Verified against FTC, Auto Warranties and Auto Service Contracts https://consumer.ftc.gov/articles/auto-warranties-and-auto-service-contracts (PRIMARY): price several hundred to several thousand; deductible per repair; overlap with factory warranty; administrator decides claims; selling dealer vs other shops, pre-approval; used or remanufactured parts, labor caps, towing and rental; teardown cost; transfer, fee, shorter term; dealers may slip it into paperwork without explaining; dealer may have to do the work if administrator goes out of business (r1); "Final Warranty Notice" calls, texts, letters probably not from dealer or manufacturer, push for financial information. fc advice to ask in writing about cancellation and refund is general guidance, not a sourced claim (FTC page doesn't address cancellation); acceptable as phrased ("ask").

---

## RJ-20261220-LST-RX: PASS WITH FIX

Verified:
- FDA: one generic competitor price reductions of 30%; five competitors nearly 85%; same active ingredient and strength. https://www.fda.gov/drugs/generic-drugs/generic-drug-facts (PRIMARY)
- Extra Help 2027: $0 premium, $0 deductible, up to $5.80 generic, $14.40 brand; 2026 income limits $23,940 / $32,460, resource limits $18,090 / $36,100 (fc "savings limits too" correct). https://www.medicare.gov/basics/costs/help/drug-costs (PRIMARY)
- Part D out-of-pocket limit $2,100 in 2026, $2,400 in 2027. https://www.medicare.gov/drug-coverage-part-d/costs-for-medicare-drug-coverage/yearly-deductible-for-drug-plans (PRIMARY)
- Pub. L. 115-262 (Know the Lowest Price Act, Medicare) and 115-263 (Patient Right to Know Drug Prices Act): 2018 pharmacy gag clause bans. Consistent with statute.
- Medicare Prescription Payment Plan (r2): consistent with CMS program.

Fixes:
1. Card HTML (RX.html) callout, and caption. Stated too flatly: CMS policy lets a Part D plan count a covered drug bought at a network pharmacy at a lower cash or discount price when it is run through or submitted to the plan (CMS lower cash price policy). The certain part is that such a buy may not count.
   - Card old: `On Medicare, cash and discount-card buys don't count toward the cap.` New: `On Medicare, a cash or discount-card buy may not count toward the cap unless your plan processes it.`
   - Caption old: `One catch on Medicare: drugs bought with cash or a discount card don't count toward that cap.` New: `One catch on Medicare: a drug bought with cash or a discount card may not count toward that cap unless your plan processes it.`
   - Note the caption old line also contains a colon; that is allowed in captions (the no-colon rule is for titles).
   - Source: Medicare Prescription Drug Benefit Manual, ch. 14 (TrOOP) and CMS lower cash price policy; lead https://q1medicare.com/faq/What-is-the-Lower-Cash-Price-Policy-/601/136.html. The softer wording is safe whichever way a plan handles it.
2. Caption attribution not verified (Medicare.gov mail-order page failed to load).
   - Old: `Third, compare mail order and a 90-day fill. Medicare says mail order is sometimes cheaper.`
   - New: `Third, compare mail order and a 90-day fill. For some drugs, mail order costs less.`
   - Source: removes an unverified attribution; no new claim.
