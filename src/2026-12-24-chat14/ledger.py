import json,csv
C=json.load(open('caps.json'));P=json.load(open('plan.json'))
I=dict(KIDPHONE=('6b2d3c0ca2e9933895ede0ad','6b2d3c0c780f48bf2a684735','sec-kid-new-phone-settings'),LOCATION=('6b2d3c0d9b795f9a8daaa643','','sec-who-sees-location'),VENMOCASH=('6b2d3c0d799bc4be8f2026ee','6b2d3c0da2e9933895ede0b2','sec-venmo-cash-app-settings'),CARDATA=('6b2d3c0ed256f8ae32238167','','cars-driving-data-sharing-settings'),DOORBELL=('6b2d3c0ea2e9933895ede0b4','','sec-doorbell-camera-who-sees'),RULES10=('6b2d3c0fbc1a406ff0a773d2','6b2d3c0f780f48bf2a68473f','money-new-rules-january-2027'),ACCOUNTS9=('6b2d3c0f799bc4be8f202731','','estate-accounts-at-death-by-type'),PARENTCALLS=('6b2d3c1061e424a9f89f3a82','','family-parent-dies-first-calls'),PTAX50=('6b2d3c1061e424a9f89f3a83','6b2d3c10780f48bf2a6848a2','home-property-tax-400000-by-county'))
I.update(GPTRUMP=('6b2d3d6da2e9933895ee5947','','family-grandparent-claim-trump-account'),BABY2026=('6b2d3d6d7d6a8c0c2278759c','6b2d3d6ebc1a406ff0a7e6ee','family-new-baby-money-steps-2026'),GRANDKID8=('6b2d3d6e61e424a9f89faf5f','','family-raising-grandchild-programs'),TRUMPVSUTMA=('6b2d3d6fbc1a406ff0a7e6ef','6b2d3d6f7d6a8c0c227875a1','family-trump-account-vs-custodial'))
W=[]
for k,p in P.items():
    s=k.split('-')[-1]
    if s not in I: continue
    f,g,key=I[s];v=C[k]
    W.append([k,k,key,v['page'],'chat14','2026-12-24','chat','BOXED',v['file']+'.html',v['head'],v['cap'][:100].replace('\n',' '),f,'SCHEDULED','2026-12-24',f"SLATE; {p['d']}T{p['t']}; image {p['hex']}; fact-checked in chat Dec 24"+('; RESTRICTED CATEGORY' if s=='PARENTCALLS' else '')+(f"; IG {g} {p['ig']}" if g else '')])
w=csv.writer(open('2026-12-24-chat14.csv','w'));w.writerow('card_id,lineage_id,promise_key,page,task,built_date,family,register,filename,headline,caption_open,buffer_post_id,status,status_date,note'.split(','));w.writerows(W)
print(len(W),*[x[9] for x in W],sep='\n')
