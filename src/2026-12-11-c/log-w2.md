# Refresh build C, worker 2, Dec 11, 2026. Verification blocks. WebFetch worked only on URLs returned by a search; ssa.gov planner pages, law.cornell.edu, and irs.gov/pub/irs-drop/rp-25-32.pdf were blocked (PROVENANCE_REQUIRED) and are flagged below.

## TW-20261211-RER-14
VERIFICATION BLOCK:
2027 MFJ standard deduction $33,200 | IRS Rev. Proc. 2026-35 sec. 3.15(1), https://www.irs.gov/pub/irs-drop/rp-26-35.pdf | Dec 11, 2026 | PRIMARY
2027 additional standard deduction $1,700 per married aged spouse | Rev. Proc. 2026-35 sec. 3.15(3), same URL | Dec 11, 2026 | PRIMARY
2027 MFJ brackets: 10% to $25,600; $2,560 plus 12% to $104,050 | Rev. Proc. 2026-35 Table 1; IRS newsroom IR-2026-133, https://www.irs.gov/node/166966 | Dec 11, 2026 | PRIMARY
2027 MFJ 0% capital gains maximum $102,100 (not on card; supports reply 1) | Rev. Proc. 2026-35 sec. 3.03 | Dec 11, 2026 | PRIMARY
Senior deduction $6,000 per person 65+, 2025 to 2028, phase-out above $150,000 MAGI joint | IRS newsroom, OBBBA deductions for seniors (verified PRIMARY in run B log today, claude/rerun-log-2026-12-11-b.md line 33); 26 U.S.C. 151(d)(5)(C) | Dec 11, 2026 | PRIMARY (in-project same-day check)
Taxable Social Security formula, $32,000 / $44,000 joint bases, 85% cap | IRS Pub. 915 worksheet; 26 U.S.C. 86 (Pub. 915 verified PRIMARY in run B today for the base amounts) | Dec 11, 2026 | PRIMARY (in-project same-day check)
2026 MFJ standard deduction $32,200; 10% bracket to $24,800; 22% starts above $100,800 | IRS newsroom, tax year 2026 inflation adjustments, https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill | Dec 11, 2026 | PRIMARY
2026 additional standard deduction $1,650 per married aged spouse | Rev. Proc. 2025-32 (pdf fetch blocked); figure from the run brief and secondary listings | Dec 11, 2026 | SECONDARY ONLY
Computation, version one 2027: provisional income 24,000 + 72,000 = 96,000; taxable SS = min(0.85 x 48,000 = 40,800; 0.85 x (96,000 - 44,000) + min(6,000, 24,000) = 50,200) = 40,800; AGI 72,000 + 40,800 = 112,800; deductions 33,200 + 2 x 1,700 + 2 x 6,000 = 48,600; taxable 64,200; tax 2,560 + 0.12 x 38,600 = 2,560 + 4,632 = 7,192 | recomputed | Dec 11, 2026 | PRIMARY
Computation, version two 2027: provisional 24,000 + 32,000 = 56,000; taxable SS = min(40,800; 0.85 x 12,000 + 6,000 = 16,200) = 16,200; AGI 32,000 + 16,200 = 48,200 (Roth qualified, excluded); taxable max(0, 48,200 - 48,600) = 0; tax 0 | recomputed | Dec 11, 2026 | PRIMARY
Computation, 2026 return: deductions 32,200 + 2 x 1,650 + 12,000 = 47,500 (deductions $1,100 smaller than 2027); version one taxable 112,800 - 47,500 = 65,300; tax 0.10 x 24,800 + 0.12 x 40,500 = 2,480 + 4,860 = 7,340; version two taxable 48,200 - 47,500 = 700, all of it qualified dividends/gains (ordinary income 16,200 is fully absorbed), taxed at 0%, so $0 | recomputed | Dec 11, 2026 | depends on $1,650 (SECONDARY ONLY)
COMPLIANCE: PASS (named worked example in a table; no product, no return claim, no free-money language; disclaimer and current P.S.)

## TW-20261211-RER-15
VERIFICATION BLOCK:
2027 earnings test $25,560/yr under FRA; $67,920/yr in FRA year (2026: $24,480 and $65,160) | SSA 2027 COLA fact sheet, https://www.ssa.gov/cola/factsheets/2027.html | Dec 11, 2026 | PRIMARY
30% reduction at 62 when FRA is 67 | SSA, Benefits planner age reduction, https://www.ssa.gov/benefits/retirement/planner/agereduction.html | Dec 11, 2026 | PRIMARY
8% delayed retirement credit per year past FRA to 70; 77% (124/70 = 1.771) in caption | SSA delayed retirement credits page (not read today; carried from Nov 9 check) | Nov 9, 2026 | SECONDARY ONLY
Divorced-spouse conditions: married 10+ years, unmarried, 62+ | SSA blog, Social Security Benefits for Divorced Spouses, https://www.ssa.gov/blog/en/posts/2026-10-27.html | Dec 11, 2026 | PRIMARY
Voluntary withholding at 7%, 10%, 12%, 22%; up to 85% taxable | IRS Form W-4V / Pub. 915 (carried from Nov 9 check) | Nov 9, 2026 | SECONDARY ONLY
Medicare: sign up yourself if not collecting 4 months before 65; window opens 3 months before birth month | Medicare.gov / SSA (carried from Nov 9 check) | Nov 9, 2026 | SECONDARY ONLY
Apply up to 4 months before benefits start; apply even with a missing document | SSA (carried from Nov 9 check) | Nov 9, 2026 | SECONDARY ONLY
Earnings test counts wages and net self-employment only; stops at FRA (author replies) | SSA, How work affects your benefits (carried; standard rule) | Nov 9, 2026 | SECONDARY ONLY
COMPLIANCE: PASS (counted list; no engagement instruction; one genuine question in caption)

## TW-20261211-RER-16
VERIFICATION BLOCK:
1 in 10 people divorcing in the U.S. is 65 or older | Bowling Green State University news release (NCFMR research), https://www.bgsu.edu/news/2024/10/bgsu-research-finds-divorce-among-older-adults-has-nearly-tripled-since-1990.html | Dec 11, 2026 | PRIMARY (dataset owner's release)
Old line "nearly 4 in 10 people who divorce are 50 or older" | not found on BGSU pages read today | Dec 11, 2026 | REMOVED from card and caption
QDRO alternate-payee exception to the 10% additional tax applies to qualified plans, not IRAs (72(t)(2)(C)) | IRS, Retirement topics: exceptions to tax on early distributions, https://www.irs.gov/node/4008 (page marked historical) | Dec 11, 2026 | PRIMARY
IRA transfer incident to divorce not taxable (408(d)(6)); cash withdrawal taxable to owner plus 10% under 59½ | 26 U.S.C. 408(d)(6), 72(t) (law.cornell fetch blocked; carried from Nov 17 check) | Nov 17, 2026 | SECONDARY ONLY
10% of $100,000 = $10,000 | recomputed | Dec 11, 2026 | PRIMARY
401(k) split by QDRO approved by the plan | U.S. DOL EBSA, QDROs guidance (carried from Nov 17 check) | Nov 17, 2026 | SECONDARY ONLY
Social Security divorced spouse: 10+ years, 62+, unmarried | SSA blog Oct 27, 2026, https://www.ssa.gov/blog/en/posts/2026-10-27.html | Dec 11, 2026 | PRIMARY
Social Security divorced spouse: up to 50% of ex's full benefit; ex's check not reduced; 10 years counted to final decree | SSA (not on page read today; carried from Nov 17 check) | Nov 17, 2026 | SECONDARY ONLY
Military one-year deadline (DFAS) | not re-verified; removed from card and caption | Dec 11, 2026 | REMOVED
COMPLIANCE: PASS (no product; no free-money language; tragedy/legal-adjacent topic leads with the practical point; first sentence states the topic and the rule)
