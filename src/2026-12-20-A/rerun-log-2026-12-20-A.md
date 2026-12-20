# Rerun log, restart part A, Dec 20, 2026
Run by four parallel workers (A1 T32 T37, A2 T33 T34, A3 T36 T38, A4 T39 T40), 7:20 to 7:45 AM Chicago. Buffer read-only checks: TWTW sent Nov 26 to Dec 20 and all scheduled/draft; RJ sent Nov 15 to Dec 20 and all scheduled/draft; key-index. T35 SKIPPED (see captions). T31 stays SKIPPED. Pool status note for T37 lineage (last ran 12-20) not found in Buffer; earliest set by 7-day spacing from T32.
# Rerun log, restart Dec 20 part A, worker A1 (T32, T37)

T32 TW-20261216-RPK-T32 BUILT, READY FOR 1:30. "14 Home Insurance Add-Ons, and Which Ones Your Kind of Home Needs" (RETITLE). Earliest 2026-12-20. IG YES. Files: tw-rer-home-insurance-addons-by-home-2026-12-20.html, T32.jpg. Original image read (raw.githubusercontent). Sources read today: NAIC A Consumer's Guide to Home Insurance (2022 ed., PDF; a second fetch later returned 403, the first returned the full text), FEMA FloodSmart agents guide and agent article (30-day wait and exceptions), Insurance Information Institute valuables page ($1,500). fema.gov and naic.org article pages returned 403 to this run. Title monitoring row dropped (R.J. Weiss page owns protect-title-lock-service-vs-county-alert); mold endorsement added. "25% to 50%" extended replacement range removed (no primary source). SECONDARY ONLY: $1,500 jewelry figure, service line and equipment breakdown descriptions, owner's title insurance (CFPB not re-read), home warranty (FTC not re-read).
COMPLIANCE: PASS. Render: FACE CHECK PASS, no overflow; looked at full size, 360, 200.

T37 TW-20261216-RPK-T37 BUILT, READY FOR 1:30. "12 Things Your Homeowners Policy May Not Cover, and What Does" (RETITLE). Earliest 2026-12-27 (7 days after T32). IG YES. Files: tw-rer-homeowners-policy-not-covered-by-cause-2026-12-20.html, T37.jpg. Original image read (Buffer S3). Tree row replaced by coastal wind (NAIC names it); Travelers credit removed. SECONDARY ONLY: slow leaks, termites and rodents, mechanical breakdown exclusions (ISO HO-3 text not reachable; III and Sep 23 card), $1,500 jewelry.
COMPLIANCE: PASS. Render: FACE CHECK PASS, no overflow; looked at full size, 360, 200.

Note for the parent: the repost-pool-status row for 6aafd15d said "last ran 12-20"; no post on this lineage was found in Buffer's sent or scheduled posts from Nov 15 on, so earliest is set by T32 spacing.

# Rerun log, restart part A, worker A2 (T33, T34), Dec 20, 2026

T33 BUILT TW-20261216-RPK-T33, "Your January to March 2027 Money Checklist, and the 4 Dates That Matter" (RETITLE), earliest 2027-01-11, IG YES. Original 6b10684f read (12-month grid). Sources read today: IRS Pub. 509 (2027) PDF; IRS IR-2026-140 (no filing season start date announced); CMS Product 11219 (March 2026); Medicare.gov GEP page; IRS Pub. 590-A and Pub. 969 contribution deadline rule. Renders: T33.jpg, T33-360.png, T33-200.png checked; no clipping; body 23 to 25px; month tabs read at 200px.
T34 BUILT TW-20261216-RPK-T34, "When You Must File a 2026 Return at 65+, and 5 Reasons to File Anyway" (RETITLE), earliest 2027-01-01, IG NO. Originals 6aff504b and 6b06d533 read. Sources read today: IRS Pub. 554 (2026 early-release draft) Table 1-1; 2026 Form 1040 instructions (early-release draft) Chart C, filing TIP, refund 3-year rule. Renders checked; no clipping.
Flags for the 11:03 fact-check: both rest on IRS early-release drafts (Pub. 554 2026, 1040 instructions 2026); if the final versions post before the run, re-read Table 1-1 and Chart C. T33's Jan. 15 line is past if the card slips past Jan 15; it still reads as a fixed date.
COMPLIANCE: both PASS.

# Restart Dec 20 part A, worker A3 log (T36, T38)
- Originals read from Buffer (get_post) and their images read at full size (raw.githubusercontent).
- Every figure read today at the primary source from the shell: IRS Notice 2026-66 (PDF), IRS Rev. Proc. 2026-24 (PDF), IRS Pub. 969 and Pub. 590-B (web), Medicare.gov coverage-start page. No SECONDARY ONLY lines.
- T36 TW-20261216-RPK-T36: BUILT, READY FOR 1:30, RETITLE, earliest 2027-01-02. HTML tw-rer-accounts-fill-first-yes-no-2027-2026-12-20.html, JPEG T36.jpg. Render checks: FACE PASS, no overflow, looked at full size, 360, 200. Smallest text: tile labels 17px uppercase, limits captions 19px, footnote 15px (labels and fine print, as in the template).
- T38 TW-20261216-RPK-T38: BUILT, READY FOR 1:30, RETITLE, earliest 2027-01-12. HTML tw-rer-hsa-or-roth-before-after-65-2026-12-20.html, JPEG T38.jpg. Render checks: FACE PASS, no overflow, looked at full size and 200.
- Compliance gate PASS on both. No dashes, banned words, URLs, phone numbers, or .gov names in captions.

# Fork A4 log, Dec 20, 2026
T39 BUILT TW-20261216-RPK-T39. Original read (image and caption). Damodaran histretSP.xls downloaded (updated 2026-01-01); figures computed in t39_data.py (window 1972 to 2025, 54 years, real return columns). Rendered and checked at 1080, 360, 200. Earliest 2026-12-31.
T40 BUILT TW-20261216-RPK-T40. Original read. Capital Group newsroom release (Oct 21, 2026) and white paper PDF RPGEWP-045-1091566 read in full via curl and pdftotext. Every figure confirmed; 74% vs 80% wording difference inside the paper flagged. Earliest 2027-01-06.
Promise key for T40 set to ret-portfolio-withdrawal-strategies (best match in key-index); parent should confirm against the original's ledger row.

