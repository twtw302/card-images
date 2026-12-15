REFRESH BUILD C WORKER BRIEF (Dec 15, 2026). Read fully before starting.

GOAL. Rebuild proven Facebook winners as REFRESHES: same headline and structure, image rendered new from HTML in the page's current chrome, every changing figure re-verified at its primary source today, at least one visible change a reader can see (tag SMALL-TWEAK only when the last run was already in current chrome; most of these originals are from Jan to Oct in older chrome, so the move to current chrome is the visible change). Caption opens with two NEW sentences (a FULL refresh leads with what changed), rest of old caption kept where still true. New first comment and two new author replies.

STEP PER CARD
1. mcp__Buffer__get_post with the post ID (load it with ToolSearch "select:mcp__Buffer__get_post"). Take the image URL from assets, download it with curl into the scratch folder, and LOOK at it at full size (Read tool on the image). Read every word and number. Keep the original caption text.
2. Verify every changing figure and rule at its PRIMARY source today (agency, statute, official terms, the dataset owner). Use WebFetch or WebSearch if you have them; if you have neither, use the Agent tool with subagent_type "web-fetch" giving it the URL. If a source cannot be reached, keep the figure only if a prior in-project check exists and mark it SECONDARY ONLY in the verification block for the 11:03 fact-check. If a claim no longer holds or cannot be supported, DROP the card (say why) rather than guess. Never invent numbers.
3. Decide LIGHT (no dated/dollar figure on card) or FULL (dated or dollar figures). Move figures to 2027 where the agency has published them.
4. Build the HTML by copying the chrome from a current card in /home/claude/card-images/src/2026-12-15-b/ (TWTW: twtw-rer-*.html; R.J. Weiss page: rj-rer-*.html). Keep masthead, 8px border, Lora/Poppins, footer with the img class rj-face and src="data:image/jpeg;base64,__FACE__" (leave the placeholder in the saved HTML). Canvas 1080x1350. Every multi-line headline as <span class="hl"> nowrap lines. No em or en dashes anywhere (HTML, captions, comments). No emojis on the image. Body text at least 22px.
5. Render: python3 /home/claude/work/tools/render.py <card.html> <scratch>/<slug>  -> writes <slug>.jpg, <slug>-360.png, <slug>-200.png and prints DIAG (overflow) and FACE CHECK. Look at the .jpg at full size and at the 360 and 200 versions; fix clipping, overflow, empty space, unreadable text; re-render until clean. Thumbnail test: at 200px something besides the headline must read (a number, bars, a table's stripes).
6. Save the final HTML (with __FACE__) to /home/claude/card-images/src/2026-12-15-c/<twtw|rj>-rer-<slug>-2026-12-15.html.
7. Time box: about 15 minutes per card. If a card cannot be finished, stop and report it as REFRESH NEEDED with what you found.

RULES THAT BLOCK A CARD (compliance gate, Creation System 2.5). No public figure beside a product, rate, or offer. No free-money language ("free money", "claim your", "you're owed", "free $X", "get $X when you open", "just for signing up", etc.). No engagement instructions (comment, share, tag, save). Nothing that looks like a button or poll. No URL or phone number on the card (an agency number inside a labeled table is the only exception). Drawn documents marked SAMPLE with placeholder numbers. Scam, fraud, identity theft, death topics: the step and the relief on the card at LEAD size (26px+), and the caption's first sentence states the practical point. Historical returns carry "a backtest, not a forecast" and no product. Banned words: quietly, crucial, dive into, unlock, navigate, game-changing, here's the thing, nobody tells you, "It's not just X, it's Y". Headline under 15 words; a list is a counted list.

CAPTION FORMAT (copy the structure of /home/claude/card-images/src/2026-12-15-b/rer-captions-2026-12-15-b.md exactly). For each card write:
## <CARD ID>
<CARD ID> | <original post id> | <promise key (reuse the original's)> | <TWTW or RJ> | REFRESH FULL or REFRESH LIGHT, plus SMALL-TWEAK | <original post id>, sent <date time CT>, <impressions> Buffer impressions | <html filename> | IG YES or NO: <one-line reason> | <earliest date>
WHAT CHANGED: one or two lines.
FLAG: lines only if something needs the fact-check.
CAPTION
(one opening emoji, then paragraphs; 8 to 16 short sentences for a reference card; then the hashtag; then the P.S. exactly as below; then "R.J. Weiss, CFP®"; then the disclaimer exactly as below)
FIRST COMMENT (on a lookup, end with one specific question from the reader's life; never an instruction)
AUTHOR REPLIES (two, numbered, in R.J.'s voice, from verified facts only)
IG CAPTION (n chars) only when IG YES, under 2,200 characters, P.S. may be dropped.

Hashtags: TWTW #thewaystowealth[topic] lowercase, one word, e.g. #thewaystowealthestate, #thewaystowealthtaxes, #thewaystowealthsocialsecurity, #thewaystowealthretirement. R.J. Weiss page: #thewaystowealthsavings.

P.S. (exact):
P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read.

Disclaimer (exact):
The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation.

IG rules: YES for broad rankings and lookups, car rankings, phone and account security with the step, family money, household tax lookups for any adult. NO for Social Security, Medicare, RMD or retirement-account mechanics, probate and estate mechanics, Medicaid, retiree worked examples.

EARLIEST DATE: the original send date plus 30 days (given to you per card), later if a card on the same reader question is scheduled within 7 days (you are told of known ones).

OUTPUTS (write only your own files, named with your worker number N):
- /home/claude/card-images/src/2026-12-15-c/captions-wN.md  (the caption blocks)
- /home/claude/card-images/src/2026-12-15-c/log-wN.md  (per card: "## <CARD ID>", "VERIFICATION BLOCK:", one line per figure or claim: figure | primary source name and URL | date checked | PRIMARY / TWO SECONDARY / SECONDARY ONLY; then "COMPLIANCE: PASS" or the rule failed)
- /home/claude/card-images/src/2026-12-15-c/ledger-wN.csv rows, columns exactly:
card_id,lineage,promise_key,page,source,date,family,register,headline,caption_open,buffer_post_id,ig_post_id,status,test_id
with source "rerun", date 2026-12-15, lineage = ADO-<original Buffer post id>, page TWTW or RJ, register BOXED/VISUAL/EDITORIAL, caption_open = first 100 characters of the caption with the emoji removed (quote the field), buffer_post_id empty, status BUILT, test_id = note starting "REFRESH FULL SMALL-TWEAK" or "REFRESH LIGHT SMALL-TWEAK" (add RESTRICTED or BROAD where it applies), "; earliest YYYY-MM-DD; IG YES/NO; lineage post <original post id>".
Do NOT write to the Claude project, do not touch Buffer beyond get_post, do not git commit. Final message: per card, BUILT (card id, headline, LIGHT/FULL, what changed, earliest date, flags) or DROPPED/REFRESH NEEDED with the reason; and the path of the final JPEG.

EXTRA FOR THIS RUN (Dec 15, 2026, run C, 2:38 PM)
- Render tool: python3 /home/claude/work/tools/render.py <card.html> <scratchdir>/<slug>  (fills __FACE__ on a temp copy, prints DIAG and FACE CHECK, writes .jpg, -360.png, -200.png). Use a scratch folder /home/claude/work/run/wN/.
- Chrome to copy: current cards in /home/claude/card-images/src/2026-12-15-b/ and /home/claude/card-images/src/2026-12-15-b/ (twtw-rer-*.html for The Ways To Wealth, rj-rer-*.html for the R.J. Weiss page). Caption format example: /home/claude/card-images/src/2026-12-15-b/rer-captions-2026-12-15-b.md.
- Lineage column: ADO-<original Buffer post id>. Reuse the promise key given per card.
- Recency screen BEFORE building: /home/claude/work/run/ledger-working.csv (last 35 days of ledger rows, both pages). grep both for your subject words and key. If this same card already ran on its page in the last 30 days, stop and report USED. If a card on the same reader question is dated within 7 days of a date, push the earliest date past it. If the other page ran the same question, report it.
- Earliest date never before 2026-12-17; per-card earliest dates are given.
- Public figures (task-rules 0o): a public figure's own published money advice may be explained; never a public figure beside a product, rate, offer, or account; no photo of the person.
- R.J. Weiss page: no sign-up bonus cards; no free-money language; a set of items is a counted-list headline; no two-sentence headline; never a card in paragraphs.
- Each refresh must carry at least one visible change from its last run (the move from old chrome to current chrome counts; these originals are all in old chrome).
- Never use the word "free" on a card as an offer.
- 2027 figures already verified in this project today: Medicare Part B standard premium $209.40 a month (2026: $202.90); Part B deductible $292; Part D base beneficiary premium $41.33; IRMAA 2027 lines $112,000 single / $224,000 joint (tier 1 Part B total $293.10); Social Security COLA for 2027 is 3.6%; 2027 401(k) limit $25,500, catch-up 50+ $8,500, 60 to 63 $11,750; IRA $7,500, IRA catch-up $1,100. Re-read the primary page for anything else.
- ssa.gov often blocks fetches; if so, use a prior in-project figure and mark SECONDARY ONLY, never guess.
- Time box is strict: about 15 minutes per card; your whole batch must finish within 45 minutes. Report what you have.
- Tag rule for the note: use "REFRESH FULL" or "REFRESH LIGHT"; add "SMALL-TWEAK" only when the card's last run was already in current chrome (told per card).
- The 2027 figures above are the project's checked values; anything else must be read at its primary source today.
- No Buffer calls other than get_post. Time box for your whole batch: 40 minutes.
