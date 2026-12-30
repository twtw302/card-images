from chrome import *
H={}
sg=lambda n,h,t:f'<div class="do"><i>{n}</i><div><b>{h}</b><span>{t}</span></div></div>'
do=lambda n,h,t:f'<div class="do"><i>{n}</i><p><b>{h}</b> {t}</p></div>'
H['RJ-20261230-CHT-KIDSSN']=rj("7 Things Parents Should Do to Protect Their Child's Social Security Number","Don't get taken",""".content{padding:8px 44px 0}.pill{margin:4px 0 6px}
.headline{font-size:60px;letter-spacing:-1.4px;margin-bottom:14px}
.card{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 8px 22px rgba(41,51,82,.06)}
.dos{padding:4px 22px;border-left:7px solid var(--bluefill);margin-bottom:14px}
.do{display:flex;align-items:center;gap:20px;padding:11px 0;border-top:1px solid var(--hairline)}.do:first-child{border-top:0}
.do i{font-family:var(--font-display);font-style:normal;font-weight:700;font-size:56px;line-height:1;color:var(--blue);width:44px;text-align:center;flex-shrink:0}
.do b{display:block;font-family:var(--font-display);font-size:32px;line-height:1.14;color:var(--navy)}
.do span{display:block;font-size:22px;line-height:1.24;color:var(--ink-soft)}
.warn{padding:10px 22px 11px;border-left:7px solid var(--red);background:var(--red-tint);margin-bottom:8px}
.warn h3{font-family:var(--font-display);font-size:27px;color:var(--red);line-height:1.15;margin-bottom:4px}
.warn p{font-size:22px;line-height:1.28;color:var(--ink-soft)}.warn p b{color:var(--navy)}
""",'<h1 class="headline"><span class="hl">7 Things Parents Should Do</span><span class="hl">to Protect Their Child&rsquo;s</span><span class="hl">Social Security Number</span></h1>'
'<div class="card dos">'
+sg(1,'Check for a credit file','Ask Equifax, Experian, and TransUnion for a manual search. Under 18, there usually isn&rsquo;t one.')
+sg(2,'Freeze their credit at all three','No charge. You make the request for a child under 16. At 16 or 17, they can.')
+sg(3,'Question every form that wants it','Ask why they need it, how they&rsquo;ll protect it, and whether another ID or the last four digits will do.')
+sg(4,'Lock up the card','Keep it and their medical bills in a locked cabinet or another safe place.')
+sg(5,'Shred what you throw away','No shredder? Check for a community shred event.')
+sg(6,'Wipe old phones and computers','Delete their information before you sell, donate, or recycle one.')
+sg(7,'Request an IRS identity PIN for them','It helps block a tax return filed with their number.')
+'</div><div class="card warn"><h3>Signs someone may already be using it</h3><p>A bill collector, an IRS letter, a denied benefit or loan, or an e-filed return rejected because your child was already claimed. <b>Find out what happened first. If it&rsquo;s theft, close any account in their name, freeze their credit, and report it to the FTC.</b></p></div>'
'<p class="src">Sources: FTC, How To Protect Your Child From Identity Theft; IRS, identity protection PIN and identity theft guidance.</p>')
st3=lambda n,t:f'<div class="card sx"><b>{n}</b><span>{t}</span></div>'
H['RJ-20261230-CHT-TSAAPP']=rj("TSA's New PreCheck App, and 5 Things to Know Before You Fly","The alert",""".content{padding:8px 44px 0}.pill{margin:4px 0 6px}
.headline{font-size:62px;letter-spacing:-1.4px;margin-bottom:8px}
.framing{font-size:25px;line-height:1.28;margin-bottom:12px}.framing b{color:var(--navy)}
.card{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 8px 22px rgba(41,51,82,.06)}
.sts{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:14px}
.sx{padding:12px 12px 13px;text-align:center;border-top:5px solid var(--navy)}
.sx b{display:block;font-family:var(--font-display);font-size:60px;line-height:1;color:var(--navy);letter-spacing:-1px}
.sx span{display:block;font-size:22px;line-height:1.2;color:var(--ink-soft);margin-top:6px}
.dos{padding:3px 22px;margin-bottom:14px}
.do{display:flex;align-items:center;gap:20px;padding:13px 0;border-top:1px solid var(--hairline)}.do:first-child{border-top:0}
.do i{font-family:var(--font-display);font-style:normal;font-weight:700;font-size:50px;line-height:1;color:var(--blue);width:40px;text-align:center;flex-shrink:0}
.do b{display:block;font-family:var(--font-display);font-size:30px;line-height:1.14;color:var(--navy)}
.do span{display:block;font-size:22px;line-height:1.24;color:var(--ink-soft)}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:14px;padding:14px 24px;color:var(--cream);margin-bottom:8px}
.pan .h{font-family:var(--font-display);font-size:29px;font-weight:700;margin-bottom:4px}
.pan p{font-size:23px;line-height:1.3}
""",'<h1 class="headline"><span class="hl">TSA&rsquo;s New PreCheck App,</span><span class="hl">and 5 Things to Know</span><span class="hl">Before You Fly</span></h1>'
'<p class="framing">It&rsquo;s called <b>MyTSA PreCheck ID</b>, and TSA announced it December 29, 2026.</p>'
'<div class="sts">'+st3('$0','to download, on iPhone or Android')+st3('340+','U.S. airports take it in PreCheck lanes')+st3('24 hrs','or less before each flight, you set it')+'</div>'
'<div class="card dos">'
+sg(1,'It shows you have PreCheck','Even when the PreCheck mark is missing from your boarding pass.')
+sg(2,'You set it up before the trip','Enter your name, birth date, and Known Traveler Number, then take a selfie.')
+sg(3,'You reopen it before every flight','Within 24 hours of leaving, enter the airport you&rsquo;re flying out of.')
+sg(4,'You still bring your physical ID','Check in with your airline as usual. A TSA officer can still ask to see it.')
+sg(5,'Global Entry members can use it, too','Your number is your PASSID. You&rsquo;ll also enter your passport number.')
+'</div><div class="pan"><div class="h">Also new, the face-scan line is automatic</div><p>Touchless ID is at 65 airports. If you joined PreCheck directly and had your photo taken, you don&rsquo;t have to sign up with each airline anymore. With Global Entry, NEXUS, or SENTRI, add your passport first. It&rsquo;s optional either way.</p></div>'
'<p class="src">For travelers 18 and older with an active Known Traveler Number. Source: TSA, December 29, 2026.</p>')
if __name__=='__main__':
    for k,v in H.items(): open(f'h/{k}.html','w').write(v)
