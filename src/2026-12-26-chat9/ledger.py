import json,csv
C=json.load(open('caps.json'));P=json.load(open('plan.json'))
P['RJ-20261226-CHT-NORECEIPT']['ig']='2027-01-01T20:45'
I=dict(MED27=('6b2fbd181190b2fe8408b55a','','medicare-2027-costs'),LTCODDS=('6b2fbd166a8dfd2bf73974c1','','ltc-odds-after-65'),PHOTOS=('6b2fbd176a8dfd2bf73974c2','6b2fbd1a6a8dfd2bf73976fd','estate-digital-accounts-access'),PAIDHOME=('6b2fbd176a8dfd2bf73974ed','6b2fbd1bb240e18b87f23dec','home-paid-off-costs-by-state'),PAY3=('6b2fbd196a8dfd2bf7397548','6b2fbd1c2b0a87107443f04e','work-3-paycheck-months-2027'),CHEAPCARS=('6b2fbd1ab240e18b87f23ddb','6b2fbd1c20526577bbcb1235','cars-cheapest-new-2027'),NORECEIPT=('6b2fbd18b240e18b87f23d6b','6b2fbd1b3b7750b7eafece34','consumer-returns-no-gift-receipt'),COMPLAINTS=('6b2fbd1920526577bbcb1226','6b2fbd1cb240e18b87f23e3b','cars-insurers-complaint-rank'),EXPIRE=('6b2fbd193b7750b7eafecdc5','6b2fbd1b3b7750b7eafece35','travel-points-expiration'))
W=[]
for k,p in P.items():
    s=k.split('-')[-1];f,g,key=I[s];v=C[k]
    W.append([k,k,key,v['page'],'chat9','2026-12-26','chat','BOXED',v['file']+'.html',v['head'],v['cap'][:100].replace('\n',' '),f,'SCHEDULED','2026-12-26',f"SLATE; {p['d']}T{p['t']}; image {p['hex']}; fact-checked in chat Dec 26"+('; SECONDARY ONLY complaint indexes' if s=='COMPLAINTS' else '')+(f"; IG {g} {p['ig']}" if g else '')])
w=csv.writer(open('2026-12-26-chat9.csv','w'));w.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','));w.writerows(W)
with open('../../grok/brief.md','a') as b:
    b.write('\n## Already scheduled, added December 26 (nine chat cards; 36 older posts also moved to January 4 to 30)\n\n')
    for x in W:b.write(f"- {x[3]}: {x[9]} ({x[14].split('; ')[1]})\n")
print(*[(x[9],x[14]) for x in W],sep='\n')
