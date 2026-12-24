exec(open('head.py').read())
D='2026-12-24'
K=lambda a,b='':f'<span class="k">{a}</span>'+(f'<br>{b}' if b else '')
V=lambda a,s=30,c='':f'<span class="v {c}" style="font-size:{s}px">{a}</span>'
n=lambda i:f'<div class="n">{i}</div>'
# ---------- P4 escrow waterfall
def bar(x,w,y0,y1,fill,op=1): return f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" rx="5" fill="{fill}" fill-opacity="{op}"/>'
base=286; sc=0.30 # px per dollar of escrow
def Y(v): return base-v*sc
t=lambda x,y,s,txt,fam='Poppins',wt=600,col='#293352',an='middle':f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{wt}" font-size="{s}" fill="{col}" text-anchor="{an}">{txt}</text>'
PX=[28,268,508,748]; W=190
svg='<svg viewBox="0 0 966 392" width="966" height="392" style="display:block;flex:0 0 auto">'
svg+=f'<rect x="0" y="{base+4}" width="966" height="44" rx="6" fill="#e9ecf3"/>'+t(483,base+33,22,'Loan payment: $1,500 every month, the same as before','Poppins',600)
svg+=bar(PX[0],W,Y(500),base,'#293352')+t(PX[0]+95,Y(500)-14,40,'$2,000','Lora',700)+t(PX[0]+95,Y(500)+34,22,'$500 escrow','Poppins',600,'#FAF9F7')
svg+=bar(PX[1],W,Y(600),Y(500),'#7d87a3')+t(PX[1]+95,Y(600)-14,40,'+$100','Lora',700,'#5b6478')
svg+=bar(PX[2],W,Y(700),Y(600),'#A51C30')+t(PX[2]+95,Y(700)-14,40,'+$100','Lora',700,'#A51C30')
svg+=bar(PX[3],W,Y(500),base,'#293352')+bar(PX[3],W,Y(600),Y(500),'#7d87a3')+bar(PX[3],W,Y(700),Y(600),'#A51C30')+t(PX[3]+95,Y(700)-14,46,'$2,200','Lora',700)+t(PX[3]+95,Y(500)+34,22,'$500 escrow','Poppins',600,'#FAF9F7')+t(PX[3]+95,Y(550)+8,22,'+$100','Poppins',600,'#FFFFFF')+t(PX[3]+95,Y(650)+8,22,'+$100','Poppins',600,'#FFFFFF')
for a,b,v in((PX[0]+W,PX[1],500),(PX[1]+W,PX[2],600),(PX[2]+W,PX[3],700)): svg+=f'<line x1="{a}" y1="{Y(v)}" x2="{b}" y2="{Y(v)}" stroke="#8996A0" stroke-width="2" stroke-dasharray="5 4"/>'
for x,a,b in zip(PX,('Old payment','Higher taxes','Repaying last','New payment'),('','and insurance','year\'s shortage','for 12 months')):
    svg+=t(x+95,base+73 if b else base+73,22,a,'Poppins',600)+(t(x+95,base+100,22,b,'Poppins',600) if b else '')
svg+='</svg>'
tw('P4','twtw-cht-mortgage-payment-went-up-4-checks-'+D,"Why Your Mortgage Payment Went Up When Your Rate Didn't, and 4 Things to Check",'HOME',
H(59,'Why Your Mortgage Payment Went',"Up When Your Rate Didn't, and",'4 Things to Check')+
'<div class="cd fx" style="padding:12px 0 8px;align-items:center">'+svg+'</div><div style="height:12px"></div>'+
T('42px 1fr',None,[('',(n(1),'<b>The tax bill.</b> Match it to your local tax bill. Look for a new assessment or an exemption that dropped off.')),
('',(n(2),'<b>The insurance premium.</b> Match it to your policy. If coverage lapsed, your servicer may have bought a costlier one.')),
('',(n(3),'<b>The cushion.</b> Federal rules cap the extra your servicer can hold at one-sixth of a year\'s escrow bills.')),
('',(n(4),'<b>The shortage.</b> Ask if you can pay it all at once. In this example, that takes $100 off the new payment.'))])
+pn('Where to look',"Your servicer generally has to send you <b>an escrow statement every year.</b> It shows what you paid in, what was paid out, and how any shortage gets repaid.")+
fn('Example: taxes and insurance rise from $6,000 to $7,200 a year, and the yearly escrow review finds a $1,200 shortage, spread over 12 months. After that, the payment is $2,100 if the bills hold steady. Your shortage depends on when bills were paid and on the cushion. Bars show escrow only. Sources: CFPB; 12 CFR 1024.17. Checked Dec.&nbsp;24, 2026.'),
'.content{padding:20px 48px 0}.rw{padding:6px 22px;line-height:1.24}.pn{margin-top:12px;padding:10px 24px 12px}.pn .x{font-size:26px}.fn{margin:8px 4px 4px;font-size:14.5px}')
# ---------- P5 ex's record
import math
def fl(p,num,den): return f'${p*num//den:,}'
R=[]
for pia,lab in((1500,''),(2000,''),(2500,''),(3000,''),(4188,'new-retiree max*')):
    R.append(('',(V(f'${pia:,}',30)+(f' <small>{lab}</small>' if lab else ''),V(fl(pia,325,1000)),V(fl(pia*36,125,300*36)) if 0 else V('$'+format(math.floor(pia/2*(1-25/36*24/100)+1e-9),',')),V('$'+format(pia//2,','),30,'bl'))))
print([r[1] for r in R])
tw('P5','twtw-cht-ex-social-security-record-2027-5-rules-'+D,"What Your Ex's Social Security Record Can Pay You in 2027, and the 5 Rules to Qualify",'SOCIAL SECURITY',
H(61,"What Your Ex's Social Security","Record Can Pay You in 2027, and",'the 5 Rules to Qualify')+
T('1.5fr 1fr 1fr 1fr',["Your ex's full monthly benefit",'You claim at 62','You claim at 65','You claim at 67'],R,'fx')+'<div style="height:14px"></div>'+
T('42px 1fr',None,[('',(n(1),'You were married <b>at least 10 years</b> before the divorce became final.')),
('',(n(2),'You\'re <b>62 or older.</b> Starting before full retirement age means a smaller check for good.')),
('',(n(3),'You\'re <b>not married now.</b> A later marriage that ended usually doesn\'t count against you.')),
('',(n(4),'Your own full benefit is <b>less than half</b> of your ex\'s. Otherwise, you get your own.')),
('',(n(5),'Your ex already gets Social Security retirement or disability, or is 62 or older and you\'ve been <b>divorced at least 2&nbsp;years.</b>'))])
+pn('What it costs your ex','<b>Nothing.</b> Your claim doesn\'t lower your ex\'s check, or a check paid to their current spouse.')+
fn('Full benefit means what your ex gets at full retirement age, not the check they actually receive. Amounts are monthly if you were born in 1960 or later and have no retirement benefit of your own, rounded down. If you have one, Social Security pays yours first and adds any difference. Waiting past full retirement age doesn\'t add more. *Most a worker can get by retiring at full retirement age in 2027. An ex who retired in an earlier year can have more. Other rules apply if your ex has died. Sources: SSA; 20 CFR 404.331 and 404.333. Checked Dec.&nbsp;24, 2026.'),
'.content{padding:20px 48px 0}.hd{font-size:16px;letter-spacing:.6px;text-transform:none;padding:10px 22px;line-height:1.2;align-items:end}.rw{padding:8px 22px;line-height:1.22}.rw small{font-size:17px;color:#5b6478}.cd.fx .rw{padding:9px 22px}.pn{margin-top:12px;padding:10px 24px 12px}')
# ---------- P6 kid at 18
F=lambda a,b:f'<b style="font-size:24px;line-height:1.15">{a}</b><br><span style="color:#5b6478">{b}</span>'
tw('P6','twtw-cht-kid-turned-18-6-signed-forms-'+D,'Your Kid Turned 18, and 6 Things You May Need a Signed Form to Do','FAMILY',
H(66,'Your Kid Turned 18, and','6 Things You May Need a','Signed Form to Do')+
T('312px 1fr 322px',['What you want to do','Now, without a form','The form, and who has it'],[
('',(K('Get medical updates'),'Doctors may share some things, but they can also say no',F('HIPAA authorization','The doctor or hospital'))),
('r',(K('Make decisions in an emergency'),'State law usually picks who decides, and it may not be you',F('Health care power of attorney','Your state\'s official form'))),
('',(K('See college grades and bills'),'The college can refuse, even if you pay the tuition',F('FERPA release','The college'))),
('',(K('Use their bank account'),'You can\'t touch an account in their name alone',F('Power of attorney, or a joint account','The bank'))),
('',(K('Talk to the IRS about their taxes'),'The IRS won\'t talk to you without your child\'s okay',F('Form 8821 to see it, 2848 to act','The IRS'))),
('',(K('Ask about their student loans'),'The loan servicer needs their permission first',F('Release form','The loan servicer')))])
+pn('No form fixes this one','Your child has to use <b>their own federal student aid account.</b> You can\'t sign in as them, even to help with the FAFSA.')+
fn('Your child has to sign each of these and can say no. The age of adulthood is 18 in most states. Schools can share records if your child is your tax dependent, but they don\'t have to. Sources: HHS; U.S. Department of Education; IRS; CFPB; Federal Student Aid; Illinois Department of Public Health. Checked Dec.&nbsp;24, 2026.'),
'.content{padding:20px 44px 0}.hd{text-transform:none;letter-spacing:.3px;font-size:19px;padding:10px 20px}.rw{padding:6px 20px;line-height:1.2}.rw>div:last-child{background:#e3ecf5;margin:-6px -20px -6px 0;padding:6px 14px;align-self:stretch;display:flex;flex-direction:column;justify-content:center}.rw>div:last-child br{display:none}.hd span:last-child{padding-left:14px}.pn{margin-top:12px;padding:10px 24px 12px}')
# ---------- P7 $1,000 by birth year
q=''
for y in range(2010,2027):
    k=y+18-2027
    c='tr' if y>=2025 else ''
    q+=f'<div class="q {c}"><b>{y}</b><span>{k} year'+('s' if k>1 else '')+'</span>'+''.join(f'<strong>${round(1000*(1+r)**k):,}</strong>' for r in(.04,.06,.08))+'</div>'
tw('P7','twtw-cht-1000-trump-account-by-18-by-birth-year-'+D,"What $1,000 in Your Child's Trump Account Could Be by Age 18, by Birth Year",'FAMILY',
H(63,"What $1,000 in Your Child's",'Trump Account Could Be by','Age 18, by Birth Year')+
'<p class="fr ill"><b>An illustration, not a forecast.</b> One $1,000 deposit on January 1, 2027, at three hypothetical growth rates.</p>'+
'<div class="cd"><div class="hd qh"><span>Born</span><span>Time to grow</span><span>4% a year</span><span>6% a year</span><span>8% a year</span></div>'+q+'</div>'+
pn('Who puts in the $1,000?','<b>The Treasury,</b> for U.S. citizens born 2025 to 2028, once someone requests it. For the other years here, <b>it\'s $1,000 your family adds.</b>')+
fn('Compounded yearly and valued on Jan. 1 of the year the child turns 18, before fees and taxes. Actual returns change every year and can be negative. Growth and the Treasury\'s $1,000 are taxed as income when withdrawn, and a 10% penalty can apply before 59&frac12;. After-tax money your family adds isn\'t taxed again. Sources: IRS Form 4547 instructions and Notice 2025-68; our math. Checked Dec.&nbsp;24, 2026.'),
'.content{padding:20px 48px 0}.ill{font-size:26px;line-height:1.25;margin-bottom:10px}.q,.qh{display:grid;grid-template-columns:130px 1fr 170px 170px 170px;column-gap:10px;align-items:center;padding:0 26px}.qh{padding:9px 26px;text-transform:none;letter-spacing:.3px;font-size:19px}.qh span:nth-child(n+3),.q strong{text-align:right}.q{flex:1;border-top:1px solid #e5e2dc;font-size:22px;color:#3f4a64;line-height:1}.q b{font-family:Lora,serif;font-size:26px;color:#293352}.q strong{font-family:Lora,serif;font-size:26px;color:#293352}.q.tr{background:#e3ecf5}.pn{margin-top:12px;padding:10px 24px 12px}.fn{font-size:14.5px;margin:8px 4px 4px}')
