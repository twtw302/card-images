import json,os,re
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
SG="R.J. Weiss, CFP®"
DS="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
J='caps.json'
def add(k,file,title,key,body,tag,fc,replies,alt,ig=None,igfc=None,**kw):
    C=json.load(open(J)) if os.path.exists(J) else {}
    cap='\n\n'.join([body.strip(),tag,PS,SG,DS])
    igc='\n\n'.join([ig.strip(),tag,SG,DS]) if ig else ''
    for t in (cap,igc,fc,alt,*replies):
        assert not re.search('[\u2013\u2014]',t),k
        assert not re.search(r'\.gov|free money|claim your|\d{3}-\d{4}',t,re.I),(k,re.search(r'\.gov|free money|claim your|\d{3}-\d{4}',t,re.I))
    assert len(igc)<=2200,(k,len(igc))
    C[k]=dict(file=file,head=title,key=key,cap=cap,ig=igc,fc=fc,igfc=igfc or (fc if ig else ''),rep=replies,alt=alt,**kw)
    json.dump(C,open(J,'w'),indent=1,ensure_ascii=False)
    open('t/'+k+'.txt','w').write(cap)
    if ig: open('t/'+k+'.ig.txt','w').write(igc)
    print(k,len(cap),len(igc),len(alt))
