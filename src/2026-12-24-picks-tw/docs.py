import json,csv,datetime as d
C=json.load(open('caps.json'));P=json.load(open('plan.json'))
S={'P1':('6b2d4fbf61e424a9f8a671fb','2026-12-25T12:04','6b2d5178a2e9933895f5ac05','2026-12-25T16:32'),
'P2':('6b2d4fe761e424a9f8a69703','2026-12-25T12:57','',''),
'P3':('6b2d4fe89b795f9a8db157c8','2027-01-01T05:00','6b2d5179799bc4be8f2826c1','2027-01-01T11:41'),
'P4':('6b2d51db61e424a9f8a76e84','2027-01-02T16:29','6b2d51dda2e9933895f5cb27','2027-01-03T09:28'),
'P5':('6b2d51dc17c09749fe0aaaa7','2027-01-05T12:04','',''),
'P6':('6b2d51dd9b795f9a8db21db2','2027-01-08T12:04','6b2d51de799bc4be8f284b4a','2027-01-08T14:46'),
'P7':('6b2d51dd7d6a8c0c228048e2','2027-01-07T12:04','6b2d51df799bc4be8f284b59','2027-01-07T14:46')}
M={'P1':('family|lookup|trump-account','CHAT HIT-ATTEMPT','earliest Dec 25, best Dec 25 12:04 PM'),
'P2':('bonds|comparison|year-end','SLATE CHANGE','earliest Dec 25, last useful day Dec 28'),
'P3':('consumer|state-lookup|wages','CHAT BROAD','earliest Dec 30, best Jan 1'),
'P4':('home|worked-example|waterfall','SLATE BROAD','earliest Jan 2, any day after'),
'P5':('social-security|lookup|rules','CHAT','earliest Jan 5 (30-day date Dec 30)'),
'P6':('family|matrix|counted-list','CHAT','earliest Jan 8, best before students go back'),
'P7':('family|by-birth-year|illustration','CHAT','earliest Jan 7')}
IGNO={'P2':'IG NO (a cash card is already on Instagram Dec 29)','P5':'IG NO (Social Security, Section 10)'}
F={
'P1':('trumpaccounts.gov Dec 21 and Dec 14 releases; ir.spacex.com Dec 21; investamerica.org gift pages; irs.gov (Brooklyn 11234); IRS Notice 2025-68; Hawaii, Oklahoma, Dalio and Micron pages',
 'Share deadline read as open for children born 2010 and 2011; urgency wording; Montana and address wording; first comment said Only',
 'Deadline limited to children born 2012 to 2026, older teens named by the rule; status words, tax line and address sentence corrected; three rounds until PASS'),
'P2':('Treasury I bond rate chart effective Nov 1 2026; 31 CFR 359 and 363.52; FDIC national rate 0.43% (Dec 2026); IRS Pub 550',
 'First comment and one reply left out what happens if the second rate or the bank rate changes',
 'First comment now states the break-even second rate; reply 2 and the wording usually none corrected; round 2 PASS'),
'P3':('EPI Nov 20 2026 table; state labor department pages; Va. Code 40.1-28.10; Ohio 2027 poster; New York governor page',
 'Virginia counted as a formula state; city wage line too broad; New York March 1 proposal missing',
 'Twelve of 16 by formula, lawmakers in MI, RI and VA; city line and pay-period line reworded; New York proposal added; round 2 PASS'),
'P4':('12 CFR 1024.17; CFPB mortgage servicing FAQ and Ask CFPB pages',
 'Annual statement written without its exceptions; negative balance not separated from a shortage; county tax bill too narrow',
 'Panel now says generally; negative balance sentence added; local tax bill; surplus reply names the cushion; round 2 PASS'),
'P5':('20 CFR 404.331, 404.333, 404.336; SSA 2027 COLA fact sheet; SSA survivors chart and EN-05-10084',
 'Fifth rule left out an ex who already gets disability; $4,188 labeled as the overall maximum; survivor line gave no amount at 60',
 'Rule 5 rewritten; row now new-retiree max with a footnote; survivor line gives 71.5% at 60 rising to 100%; round 2 PASS'),
'P6':('HHS HIPAA guidance; U.S. Department of Education FERPA pages; IRS Forms 2848 and 8821; Federal Student Aid; CFPB; Illinois Department of Public Health and gac.illinois.gov',
 'Title said can\'t, but doctors and colleges may share without a form; state law line too absolute; student loan row wording',
 'Title now says may need; rows, footnote and caption reworded; round 2 PASS'),
'P7':('26 USC 530A; IRS Notice 2025-68; Form 4547 instructions; irs.gov Trump Accounts page; Treasury release sb0642 (Oct 1 2026)',
 'Caption tied claiming the account only to family contributions; alt text wording on who puts in the $1,000',
 'Caption and reply 1 now give Treasury\'s instruction to claim the account; all 51 table cells recomputed and correct'),
}
V={
'P1':'''2 SpaceX shares in every account claimed as of Dec 17; claim window for children born by Dec 31, 2026 runs to Dec 2028; shares must be deposited before the year the child turns 18 | trumpaccounts.gov Dec 21, 2026 news; ir.spacex.com Dec 21 release | PRIMARY
$1,000 Treasury deposit, born 2025 to 2028, requested on Form 4547 | IRS Notice 2025-68; Form 4547 instructions | PRIMARY
$250, born 2016 to 2024, ZIP median family income $117,300 or less | Invest America gift page (Dell) | PRIMARY
Third share, born 2009 to 2015, ZIP median family income $57,000 or less or too small to report, due by the end of 2026 | Invest America gift page (Shotwell); Treasury release Dec 14 | PRIMARY
Share value: $154.91 close on Dec 23, 2026, so 2 shares about $310 and 3 about $465 | Yahoo Finance and FinanceFeeds | TWO SECONDARY
Indiana $250, San Francisco $100, Brooklyn 11213 $184.94 | Invest America gift pages (Gerstner, Mehta, Loeb) | PRIMARY
Brooklyn 11234 $250 | IRS release Oct 29, 2026 | PRIMARY
Montana $1,000 commitment | Treasury and trumpaccounts.gov (Slootman) | PRIMARY; that it was deposited | Montana Newsroom, NBC Montana, Fortune | TWO SECONDARY
Connecticut, Oklahoma, Hawaii foster youth, Micron counties, $250 each, announced | Dalio Philanthropies; Oklahoma treasurer; Hawaii governor; Micron investor page | PRIMARY
Left off the card: San Francisco 2026 newborn gift, Wyoming, Kern County (no primary page read)
Donors are not named on the card or in the caption. Pledged shares are not in any total.''',
'P2':'''5.51% composite, 1.40% fixed, Nov 1, 2026 to Apr 30, 2027 | Treasury I bond rate chart (Fiscal Data), read from the copy saved Dec 22 because TreasuryDirect refuses automated reads | PRIMARY
$10,000 per person per calendar year; interest from the first of the month; 12-month lock; 3 months of interest before 5 years | 31 CFR part 359 and 363.52 | PRIMARY
0.43% national average savings rate, December 2026 | FDIC national rate through FRED | PRIMARY
4.00% savings rate | an example, labeled "if your bank pays" | EXAMPLE
State tax exemption and federal deferral | IRS Publication 550 | PRIMARY
$276, $198, $21 | recomputed: 10,000 x 2.755%; 10,000 x (1.04^0.5 - 1); 10,000 x (1.0043^0.5 - 1) | OUR MATH''',
'P3':'''Rates in 14 states | each state labor department's 2027 page | PRIMARY
Colorado $15.71 | state labor department headline and EPI | TWO SECONDARY
Vermont $14.91 | Valley News and WCAX citing the Vermont Department of Labor | TWO SECONDARY
All 16 cross-checked, 6.6 million workers, 50 cities and counties | EPI, Nov 20, 2026 | PRIMARY for the estimate
Virginia set by law | Va. Code 40.1-28.10 | PRIMARY
New York pause and March 1 proposal | governor.ny.gov | PRIMARY
Ohio $419,000 | Ohio 2027 minimum wage poster | PRIMARY
Weekly raise | raise times 40, all 16 recomputed | OUR MATH''',
'P4':'''One-sixth cushion; yearly statement; shortage of a month or more spread over at least 12 months; negative balance rule; $50 surplus refund in 30 days | 12 CFR 1024.17 | PRIMARY
Lapsed coverage and force-placed insurance; notice of error address; reasons a payment changes | CFPB servicing FAQ and Ask CFPB | PRIMARY
$2,000 to $2,200 to $2,100 | worked example, labeled as an example | OUR MATH''',
'P5':'''5 rules | 20 CFR 404.331 | PRIMARY
Half of the full benefit, own benefit first | 20 CFR 404.333; SSA | PRIMARY
32.5% at 62, 41.67% at 65, 50% at 67, rounded down | SSA reduction rules, born 1960 or later; 15 cells recomputed | PRIMARY and OUR MATH
$4,188 at full retirement age and $25,560 earnings limit, 2027 | SSA 2027 fact sheet | PRIMARY
Survivor 71.5% at 60 to 100%; remarriage after 60 | 20 CFR 404.336; SSA survivors chart; EN-05-10084 | PRIMARY''',
'P6':'''Doctors may share when the patient doesn't object | HHS HIPAA guidance | PRIMARY
Colleges may share if the student is a tax dependent, and may refuse | U.S. Department of Education student privacy site | PRIMARY
Form 8821 to see, Form 2848 to act, parent allowed | IRS instructions | PRIMARY
Separate federal student aid accounts | Federal Student Aid | PRIMARY
Loan servicer release | Edfinancial authorization form; CFPB | PRIMARY
Illinois spouse ahead of parent; one witness who isn't a parent or relative | Illinois statutory form; Illinois Guardianship and Advocacy Commission | PRIMARY''',
'P7':'''Born 2025 to 2028, U.S. citizen, $1,000 on request | 26 USC 530A; Form 4547 instructions | PRIMARY
Claim the account to receive it | Treasury release sb0642, Oct 1, 2026 | PRIMARY
$5,000 a year in 2026 and 2027; funds that track mostly U.S. stocks; tax on withdrawal; IRA rules from Jan 1 of the year the child turns 18 | IRS Notice 2025-68 | PRIMARY
51 table cells and $1,629 | 1,000 x (1 + r)^n, recomputed twice | OUR MATH''',
}
t=lambda x:d.datetime.fromisoformat(x).strftime('%b %-d %-I:%M %p CT')
W=[];K=[];O=['# Chat captions, Dec 24, 2026: R.J.\'s slate picks P1 to P7 (The Ways To Wealth)\nAll seven were built, independently fact-checked, and scheduled on Dec 24. Source brief: claude/slate-picks-2026-12-24.md. Build files: card-images/src/2026-12-24-picks-tw/. Fact-check record: claude/factcheck-2026-12-24-picks-tw.csv.\n']
for k in S:
    c=C[k];fb,ft,ig,it=S[k];cid='TW-20261224-CHT-'+k;lin='6ac3f7488f617b5a64b679bd' if k=='P5' else cid;fam,tag,dt=M[k];hx=P[k]['hex']
    igs=f"IG YES ({ig}, {t(it)})" if ig else IGNO[k]
    W.append([cid,lin,c['key'],'TWTW','CHT','2026-12-24',fam,'BOXED',c['file']+'.html',c['head'],c['cap'].split(' ',1)[1][:100].replace('\n',' '),fb,'SCHEDULED','2026-12-24',f"{tag}; {igs}; slot {t(ft)}; {dt}; fact-check PASS WITH FIX Dec 24; image {hx}; compliance gate PASS"+('; lineage is the Oct 7 original by Buffer ID' if k=='P5' else '')])
    K.append([cid,'TWTW',c['head'],'claude/chat-captions-2026-12-24-picks-tw.md','PASS WITH FIX',*F[k],'2026-12-24'])
    O.append(f"\n---\n\n## {k}. {c['head']}\nCard ID: {cid} | Lineage: {lin if k=='P5' else 'itself'} | Promise key: {c['key']} | Page: The Ways To Wealth | HTML: claude/{c['file']}.html\nFormat: {tag} | Dates: {dt} | {igs}\nStatus: SCHEDULED, Facebook {t(ft)} ({fb}); image {hx}. Fact-check: PASS WITH FIX.\n\nCAPTION\n{c['cap']}\n\nFIRST COMMENT\n{c['fc']}\n\nAUTHOR REPLIES\n1. {c['rep'][0]}\n2. {c['rep'][1]}\n"+(f"\nIG CAPTION ({len(c['ig'])} characters)\n{c['ig']}\n" if c['ig'] else '')+f"\nALT TEXT\n{c['alt']}\n\nVERIFICATION (checked Dec 24, 2026)\n{V[k]}\nFixed after the independent check: {F[k][2]}.\nCompliance gate: PASS.\n")
cols='card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(',')
w=csv.writer(open('ledger-picks-tw.csv','w'),lineterminator='\n');w.writerow(cols);w.writerows(W)
w=csv.writer(open('factcheck-picks-tw.csv','w'),lineterminator='\n');w.writerow('card_id,page,headline,captions_file,verdict,sources,issues,fixes,date'.split(','));w.writerows(K)
s=''.join(O);assert '\u2013' not in s and '\u2014' not in s;open('captions-picks-tw.md','w').write(s)
for r in W: print(r[0],r[2],r[10][:60],'|',r[14])
