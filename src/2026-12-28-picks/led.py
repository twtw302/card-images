import json,csv,re,os
C=json.load(open('caps.json'));O=json.load(open('out.json'));G=json.load(open('/home/claude/b1228/orig.json'))
gm={re.sub(r'^\d+','',k):v for k,v in G.items()}
# key: promise|family|register|earliest|kind|extra
M='''RMD|rmd-first-deadline-2027|retirement|01-06|CHANGE|WHO-AND
KID|tax-claim-child-by-age-2026|tax|01-09|FAMILY-TAX|
SNAP|snap-work-rule-exempt-55|benefits|01-10|WHO|WHO-AND
EBIKE|home-ebike-laws-by-state-2027|family|01-03|BROAD CHANGE|WHO-COMMA
WARR|car-new-warranty-by-brand|cars|01-03|RANKING|
LOOP|retire-mega-backdoor-roth|retirement|01-03|FULL|
LEND|family-intrafamily-mortgage-afr|family|01-03|FULL|RETITLE
YEAR|retire-one-more-year|retirement|01-03|FULL|
SSINC|ss-check-by-income|social-security|01-04|FULL|
DEBT|estate-parent-debts-who-owes|estate|01-06|LIGHT|
LOAN|loan-federal-rules-changed-2026|student-loans|01-06|FULL|RETITLE
MORT|home-mortgage-extra-payment|home|01-06|FULL|
W12|retire-12-month-checklist|retirement|01-06|FULL|RETITLE
TAX8|tax-changes-2026-over-55|tax|01-07|FULL|
ST13|state-ira-401k-tax|tax|01-07|FULL|RETITLE
ACC9|tax-9-accounts-in-out|tax|01-08|LIGHT|
DIV|ss-divorced-spousal-vs-survivor|social-security|01-08|LIGHT|
CHILD|estate-joint-account-one-child|estate|01-08|LIGHT|RETITLE
MCAID|medicaid-work-rule-2027|medicaid|01-09|FULL|RETITLE
SP|invest-100-month-birth-year|investing|01-09|FULL|
BRK|tax-brackets-2027-all-statuses|tax|01-03|FULL|
NET|phone-budget-carrier-network|bills|01-03|LIGHT|
ENER|home-energy-cuts-raises|home|01-03|FULL|RETITLE
USED|car-used-days-to-sell|cars|01-03|FULL|
CARD|credit-close-oldest-card|credit|01-03|LIGHT|RETITLE
WAL|security-wallet-save-first|security|01-04|LIGHT|RETITLE
LEASE|car-lease-vs-loan-vs-cash|cars|01-04|FULL|
GROC|price-grocery-vs-walmart|prices|01-05|FULL|
SUBS|price-subscriptions-cancel-offer|prices|01-05|LIGHT|
AIR|travel-airline-refund-situations|travel|01-06|LIGHT|RETITLE
PRE|travel-precheck-vs-touchless|travel|01-06|FULL|
PW|security-password-length|security|01-07|LIGHT|
UPG|home-upgrades-resale|home|01-08|FULL|RETITLE
CASH|money-cash-at-home|everyday|01-08|FULL|
AMEX|card-amex-pay-over-time-2027|cards|01-08|FULL|
SAI|college-sai-by-income-2027-28|college|01-08|FULL|RETITLE
BUR|security-fourth-bureau-freeze|security|01-09|LIGHT|RETITLE'''
N={'GROC':'34 prices confirmed on AOL reprint of the Consumer Reports table, not on Consumer Reports itself: SECONDARY',
'USED':'averages and 4 rows re-read at iSeeCars; full table read once, at build',
'EBIKE':'ages read at state statute or agency for most states; AZ DE ID KY NE NV SC and some helmet ages from two published 50-state tables: SECONDARY for those',
'WARR':'checked against Cars.com, U.S. News, and brand comparison tables: TWO SECONDARY',
'ST13':'13/21/16 count and Alabama $6,000 confirmed Dec 28; SC and RI at state source',
'NET':'Visible, Total, Mint at own sites; Consumer Cellular from its blog',
'LOAN':'title was "Every Federal Student Loan Rule That Changed in 2026"','UPG':'title was "12 Upgrades That Lose Money When You Sell Your Home"',
'BRK':'replaces HELD TW-20261228-RER-01; not next to another tax card'}
KEY={k:[x for x in C if x.endswith('-'+k)][0] for k in [l.split('|')[0] for l in M.split('\n')]}
R=[]
for l in M.split('\n'):
    k,pk,fam,d,kind,x=l.split('|');i=KEY[k];pg,f,t=O[i];new='SLT' in i or 'CHT' in i
    lin=i if new else ('6a85d2311d258fbac19601fc' if k=='BRK' else gm[k]['id'])
    tag=('SLATE ' +kind if 'SLT' in i else 'CHAT '+kind if 'CHT' in i else 'REFRESH '+kind)+(' '+x if x else '')
    R.append([i,lin,pk,{'TW':'TWTW','RJ':'RJ'}[pg],'chat','2026-12-28',fam,'VISUAL' if k=='ST13' else 'BOXED',f+'.html',t,C[i]['cap'][:100].replace('\n',' '),'','PASS','2026-12-28',f"{tag}; EARLIEST 2027-{d}; IG {'YES' if C[i]['ig'] else 'NO'}; {N.get(k,'')}".rstrip('; ')])
assert len(R)==37 and len({r[2] for r in R})==37
w=csv.writer(open('ledger.csv','w'));w.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','));w.writerows(R)
