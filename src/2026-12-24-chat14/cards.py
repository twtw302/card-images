exec(open('head.py').read())
import json
P='TW-20261224-CHT-';R='RJ-20261224-CHT-'
K=lambda a,b='':f'<span class="k">{a}</span>'+(f'<br>{b}' if b else '')
V=lambda a,s=30,c='':f'<span class="v {c}" style="font-size:{s}px">{a}</span>'
n=lambda i:f'<div class="n">{i}</div>'
# 1 Trump vs custodial
tw(P+'TRUMPVSUTMA','twtw-cht-trump-account-vs-custodial-account-'+D,'Trump Account vs. Custodial Account for Your Child, Side by Side','FAMILY',
H(66,'Trump Account vs. Custodial','Account for Your Child,','Side by Side')+
T('222px 1fr 1fr',['2027 rules','Trump Account','Custodial (UTMA)'],[
('',('<b>Yearly limit</b>','<b>$5,000</b> from family, friends, and an employer combined','<b>No limit.</b> Over $20,000 from one person takes a gift tax return')),
('b',('<b>Federal deposit</b>','<b>$1,000</b> on request, for U.S. citizens born 2025 to 2028','None')),
('',('<b>What it can hold</b>','Low-cost funds that track U.S. stocks','Almost anything: funds, stocks, bonds, cash')),
('r',('<b>Money out early</b>','<b>Mostly locked</b> until January 1 of the year your child turns 18','Any time, if it\'s for your child\'s benefit')),
('',('<b>Tax along the way</b>','None while it grows','Yearly. Investment income over <b>$2,800</b> can be taxed at your rate')),
('r',('<b>Tax on the growth</b>','Regular income tax when it comes out, plus 10% before 59&frac12; unless an exception fits','Usually the lower long-term capital gains rates, often 0%')),
('',('<b>Roth conversion</b>','Allowed from the year your child turns 18','Not available')),
('',('<b>Your child takes over</b>','At 18','Usually 18 or 21, and later in some states'))])
+pn('How to choose','A Trump Account is <b>retirement money for a child.</b> A custodial account can pay for a first car, a move, or school with far fewer strings.')
+fn('The $1,000 does not count toward the $5,000. Both belong to your child. Sources: IRC 530A; IRS Notice 2025-68; 26 CFR 1.530A-1T; IRS Rev. Proc. 2026-35 (kiddie tax and gift amounts); state Transfers to Minors Acts. Checked Dec. 24, 2026.'),'.rw{padding:5px 20px;font-size:22px;line-height:1.2}')
# 2 baby
tw(P+'BABY2026','twtw-cht-baby-2026-8-money-steps-'+D,'You Had a Baby in 2026, and 8 Money Steps Before the First Birthday','FAMILY',
H(66,'You Had a Baby in 2026, and','8 Money Steps Before the','First Birthday')+
T('42px 1fr 214px',None,[(c,(n(i+1),x,V(w,25,k))) for i,(c,x,w,k) in enumerate([
('',K('Get the Social Security number','Ask for it on the birth certificate form at the hospital.'),'At birth',''),
('r',K('Add your baby to health insurance','Job plans must allow at least 30 days. A Marketplace plan allows 60.'),'30 to 60 days','rd'),
('r',K('Ask about a dependent care FSA','A birth usually lets you join midyear. The limit is $7,500 a household.'),'Often 30 days','rd'),
('',K('Name a guardian in your will','It tells the court who you want to raise your child.'),'Month 1 to 3',''),
('',K('Check your life insurance','Buy term if someone depends on your pay, and update the beneficiary.'),'Month 1 to 3',''),
('b',K('Claim the Child Tax Credit','Up to $2,200 on your 2026 return, even for a December 31 baby.'),'By April 15','bl'),
('b',K('Claim the Trump Account','Ask for the $1,000 federal deposit on the same form.'),'Any time','bl'),
('',K('Open a 529 and automate it','A small monthly amount works. Many states give a tax break.'),'By month 12','')])])
+pn('If you only do one this week','Make it number 2. <b>Miss the health insurance window,</b> and you may wait for the next open enrollment.')
+fn('The FSA depends on your employer\'s plan. The credit phases out above $200,000 of income ($400,000 joint). The $1,000 is for U.S. citizens born 2025 to 2028. Sources: SSA; DOL; HealthCare.gov; IRS Rev. Proc. 2025-32, IRC 129, and Form 4547 instructions. Checked Dec. 24, 2026.'),'.rw{padding:5px 20px;line-height:1.2}.rw .k{font-size:26px}.rw .v{text-align:right}')
# 3 grandchild
tw(P+'GRANDKID8','twtw-cht-raising-grandchild-8-programs-'+D,'Raising a Grandchild, and 8 Programs That Can Help Pay','FAMILY',
H(72,'Raising a Grandchild, and 8','Programs That Can Help Pay')+
T('42px 300px 1fr',None,[(c,(n(i+1),K(a),b)) for i,(c,a,b) in enumerate([
('b','Child-only TANF','A monthly cash benefit for the child. <b>It\'s usually based on the child\'s income,</b> not yours.'),
('b','Medicaid or CHIP','Health coverage for the child. States generally don\'t count a grandparent\'s income.'),
('','SNAP and WIC','Adding the child to your household can raise SNAP. WIC covers children until age 5.'),
('','School meals','Free when your household gets SNAP or, usually, TANF.'),
('','Social Security','A child may collect on a parent\'s record, or on yours if both parents are deceased or disabled.'),
('','Child Tax Credit','<b>Up to $2,200</b> for 2026 if the child is under 17 and lived with you more than half the year.'),
('','Earned Income Credit','<b>Up to $4,427</b> for 2026 with one child, if you had earnings from work.'),
('','Guardianship assistance','Monthly payments in most states when a foster child in your care becomes your legal ward.')])])
+pn('Where to start','Ask your state\'s child welfare office for its <b>kinship navigator program.</b> You usually don\'t need custody papers to apply for numbers 1 to 3.')
+fn('Each program has its own income, age, and state rules. Only one person can claim a child for the tax credits. Sources: ACF Children\'s Bureau; ACL kinship care legal basics; USDA; SSA (20 CFR 404.364); IRS Rev. Proc. 2025-32. Checked Dec. 24, 2026.'),'.rw{padding:6px 20px;line-height:1.22}')
# 4 parent dies
tw(P+'PARENTCALLS','twtw-cht-parent-dies-10-calls-'+D,'When a Parent Dies, These 10 Calls Come First','FAMILY',
H(76,'When a Parent Dies, These','10 Calls Come First')+
T('42px 316px 1fr',None,[(c,(n(i+1),K(a),b)) for i,(c,a,b) in enumerate([
('hi','The funeral home','Ask it to report the death to Social Security and order certified death certificates.'),
('hi','Social Security','Confirm the report. <b>A payment for the month of death has to go back.</b>'),
('','Pension or VA','Stop the payments, then ask if anyone is owed a survivor benefit.'),
('','The home insurer','Tell them if the house is empty. Coverage can shrink when a home sits vacant.'),
('','The mortgage company','Ask what it needs to talk with you as an heir, and keep the payments current.'),
('','Banks and brokerages','Ask who is named on each account. Don\'t use your parent\'s cards.'),
('','Life insurance companies','Each beneficiary files a claim directly.'),
('','A former employer','Ask about life insurance, a final paycheck, and retirement accounts.'),
('','A credit bureau','Ask for a deceased notice, so no one opens accounts in that name.'),
('','The probate court or an attorney','Find out where the original will goes and who has authority to act.')])])
+pn('Before you pay any bill','Your parent\'s debts are <b>usually paid by the estate, not by you.</b> A collector can\'t say you owe a debt that isn\'t yours.')
+fn('You can owe a debt you co-signed or held jointly, and some states have other exceptions. A power of attorney ends at death. Sources: SSA; VA; CFPB; FTC, Debts and Deceased Relatives; NAIC. Checked Dec. 24, 2026.'),'.rw{padding:5px 20px;line-height:1.2}.rw .k{font-size:25px}')
# 5 accounts
tw(P+'ACCOUNTS9','twtw-cht-accounts-when-you-die-'+D,'What Happens to Your Accounts When You Die, Account by Account','ESTATE',
H(58,'What Happens to Your Accounts','When You Die, Account by Account')+
T('278px 306px 1fr',['Account','Who gets it','What they should know'],[
('r',('<b>Bank account,</b> your name only','<b>Your estate</b>','May wait on the court. Small estates often have a shortcut.')),
('',('<b>Joint bank account</b>','Usually the other owner','Goes straight to them, whatever your will says.')),
('',('<b>Bank account with a POD name</b>','The person you named','They bring ID and a death certificate.')),
('',('<b>Brokerage account</b>','The TOD name, the joint owner, or your estate','The tax cost usually resets at death, but often only half if it\'s joint.')),
('',('<b>IRA</b>','The beneficiary on file','Most heirs other than a spouse have <b>10 years</b> to empty it.')),
('',('<b>401(k)</b>','<b>Your spouse</b> if married, or else the name on file','A spouse comes ahead of the form unless they signed a waiver.')),
('r',('<b>HSA</b>','The beneficiary on file','A spouse keeps it as an HSA. <b>Anyone else owes income tax on it that year.</b>')),
('',('<b>529 plan</b>','The successor owner you named','That person controls it, including who it pays for.')),
('',('<b>Savings bonds</b>','The co-owner or POD name','With no second living name, they go to your estate.'))])
+pn('Ten minutes this week','<b>Look up the name on each account.</b> The form on file usually beats the will.')
+fn('State law and each plan\'s terms control the details. Sources: Uniform Probate Code; FINRA; IRS Pubs. 551, 590-B, and 969; 26 CFR 1.401(a)-20; 31 CFR 360.70. Checked Dec. 24, 2026.'),'.rw{padding:5px 20px;line-height:1.2}')
# 6 rules
tw(P+'RULES10','twtw-cht-10-new-money-rules-january-2027-'+D,'10 New Money Rules That Start January 1, 2027, and Who Each One Affects','NEW FOR 2027',
H(66,'10 New Money Rules That Start','January 1, 2027, and Who','Each One Affects')+
T('42px 1fr 318px',['','What changes','Who it affects'],[(c,(n(i+1),a,b)) for i,(c,a,b) in enumerate([
('b','<b>Saver\'s Match.</b> A federal match of up to $1,000 a year goes into your retirement account.','Savers under $35,500 single, $71,000 joint'),
('b','<b>Scholarship credit.</b> Up to $1,700 off your federal tax for gifts to approved K-12 scholarship groups.','Donors to groups in states that joined'),
('','<b>401(k) limit</b> goes to $25,500, plus $8,500 at 50 and older ($11,750 at 60 to 63).','Workers with a plan'),
('','<b>Social Security and SSI</b> go up 3.6%. The average retired worker gets about $2,170.','About everyone on benefits'),
('','<b>Social Security tax</b> applies to pay up to $192,300, from $184,500.','Earners above $184,500'),
('b','<b>Medicare\'s negotiated prices</b> start for 15 more drugs, including Ozempic and Trelegy.','People with Part D'),
('r','<b>Medicaid work rule.</b> 80 hours a month of work, school, or service, and renewal every 6 months.','Adults 19 to 64 in the expansion group'),
('r','<b>Medicaid back coverage</b> drops from 3 months to 2, or to 1 for expansion adults.','New applicants with older bills'),
('','<b>Minimum wage</b> goes up in 16 states, by $0.26 to $1.27 an hour.','Hourly workers from Arizona to Washington'),
('b','<b>Lower top income tax rates</b> in Indiana, Mississippi, Montana, Nebraska, and North Carolina.','Taxpayers in those 5 states')])])
+fn('Match: 2027 contributions, claimed on the return you file in 2028; it shrinks above $20,500 single, $41,000 joint. The IRA limit stays $7,500 ($8,600 at 50 and older). The work rule has exemptions. Some states started early, and many won\'t end coverage over it before July. Sources: IRS; SSA; CMS; EPI; state revenue departments. Checked Dec. 24, 2026.'),'.rw{padding:5px 20px;line-height:1.2}')
# 7 property tax
city={'Los Angeles':'','Cook':'Chicago','Harris':'Houston','Maricopa':'Phoenix','Miami-Dade':'','Kings':'Brooklyn','Riverside':'','Clark':'Las Vegas','Queens':'','King':'Seattle','Tarrant':'Fort Worth','Bexar':'San Antonio','Broward':'Fort Lauderdale','Santa Clara':'San Jose','Wayne':'Detroit','Middlesex':'Cambridge','New York':'Manhattan','Alameda':'Oakland','Hillsborough':'Tampa','Suffolk':'Long Island','Bronx':'','Nassau':'Long Island','Travis':'Austin','Franklin':'Columbus','Collin':'Plano','Hennepin':'Minneapolis','Wake':'Raleigh','Mecklenburg':'Charlotte','Cuyahoga':'Cleveland','Allegheny':'Pittsburgh','Fulton':'Atlanta','Pima':'Tucson','Duval':'Jacksonville','Oakland':'Pontiac'}
ab={'California':'CA','Illinois':'IL','Texas':'TX','Arizona':'AZ','Florida':'FL','New York':'NY','Nevada':'NV','Washington':'WA','Michigan':'MI','Massachusetts':'MA','Pennsylvania':'PA','Ohio':'OH','Minnesota':'MN','North Carolina':'NC','Utah':'UT','Virginia':'VA','Georgia':'GA','Maryland':'MD'}
q=[]
for nme,pop,rt in json.load(open('ptax.json')):
    c,s=nme.split(', ');c=c.replace(' County','');t=city.get(c,'');q.append((rt*400000,f'{c}, {ab[s]}'+(f' <i>{t}</i>' if t else ''),ab[s]))
q.sort(reverse=True);assert len(q)==50
tw(P+'PTAX50','twtw-cht-property-tax-400000-home-50-counties-'+D,'Property Tax on a $400,000 Home in the 50 Biggest Counties','HOME',
H(62,'Property Tax on a $400,000 Home','in the 50 Biggest Counties')+
fr('One year\'s bill at the rate homeowners in each county actually pay.')+
'<div class="cd"><div class="ct">'+''.join(f'<div class="q {"r" if i<5 else "b" if i>44 else ""}"><em>{i+1}</em><span>{a}</span><b>${round(v):,}</b></div>' for i,(v,a,s) in enumerate(q))+'</div></div>'+
pn('Buying in California, Florida, or Michigan?','These averages include people who bought years ago under a tax cap. <b>A new buyer usually pays more than the figure shown.</b>')+
fn('Total real estate taxes paid divided by total home value, times $400,000. Your city, exemptions, and purchase date change the bill. Counties ranked by population. Source: U.S. Census Bureau, 2025 American Community Survey (tables B25090, B25082, B01003), our math. Checked Dec. 24, 2026.'),
'.ct{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(25,1fr);flex:1}.q{display:grid;grid-template-columns:34px 1fr auto;align-items:center;padding:0 18px 0 14px;border-bottom:1px solid #e5e2dc;border-right:1px solid #e5e2dc;font-size:21px;color:#293352;font-weight:600;line-height:1}.q i{font-style:normal;font-weight:400;font-size:18px;color:#5b6478;margin-left:4px}.q em{font-style:normal;font-size:17px;color:#5b6478;font-weight:400}.q b{font-family:Lora,serif;font-size:25px}.q.r{background:#fcf2f3}.q.r b{color:#A51C30}.q.b{background:#e3ecf5}.q.b b{color:#3e74b4}.fr{margin-bottom:10px}.pn{margin-top:10px;padding:11px 24px 13px}.pn .x{font-size:26px}')
# 8 reader question
tw(P+'GPTRUMP','twtw-cht-can-grandparent-claim-trump-account-'+D,'Can a Grandparent Claim a Trump Account?','READER QUESTION',
H(78,'Can a Grandparent Claim','a Trump Account?')+
hero('Yes,','<b>but you\'re usually last in line.</b> The IRS lets a grandparent open one only when no guardian, parent, or adult sibling is available to do it.')+
T('1fr 1fr',['Your situation','What it means'],[
('b',('<span class="k">You\'re the court-appointed guardian</span>','<b>You\'re first in line.</b> You can claim the account and manage it until they turn 18.')),
('b',('<span class="k">You\'re raising the child without court papers</span>','The claim form lists grandparents, but the rules call for legal authority over the child\'s money. Ask the help center first.')),
('r',('<span class="k">The parents are in the picture</span>','<b>Leave the claim to them.</b> The first authorized person to activate it runs it, and each child gets one.')),
('',('<span class="k">You just want to help</span>','Once it\'s claimed, you can add money. Everyone together can put in up to <b>$5,000 a year.</b>')),
('',('<span class="k">You want the $1,000 federal deposit for them</span>','You can request it only if you expect the child to be your <b>qualifying child</b> for taxes this year.'))])
+pn('The IRS order','<b>Legal guardian, then parent, then adult brother or sister, then grandparent.</b>')
+fn('Most eligible children under 18 already have an account the Treasury opened. The rules give the claim to a guardian or legal custodian, so without court papers, ask the Trump Accounts help center what it needs. The $1,000 is for U.S. citizens born 2025 to 2028. Sources: IRS Form 4547 instructions; 26 CFR 1.530A-1T(f). Checked Dec. 24, 2026.'))
# RJ
def S5(rows,head,cols,css=''): return T(cols,head,rows)
rj(R+'KIDPHONE','rj-cht-kid-phone-7-settings-'+D,'Your Kid Got a Phone for Christmas, and 7 Settings to Turn On First','PHONE SETTINGS',
H(56,'Your Kid Got a Phone for Christmas,','and 7 Settings to Turn On First')+
T('42px 1fr 312px 312px',['','Setting','iPhone','Android'],[(c,(n(i+1),K(a,b),x,y)) for i,(c,a,b,x,y) in enumerate([
('b','Purchase approval','You say yes before anything is bought.','Apps &amp; Websites, Restrictions, Ask to Buy','Controls, Google Play, Require approval for'),
('','A parent passcode','So limits can\'t be switched off.','Passcode &amp; Management, Lock Screen Time Settings','Built in. You manage it from your own phone'),
('','Age limits on apps','Match them to your child\'s age.','Content &amp; Privacy Restrictions','Controls, Google Play, content filters'),
('','A bedtime','Apps go quiet overnight.','Screen Time Schedule','Screen time, Downtime'),
('','Who can contact them','Start with people they know.','Allowed Contacts','Controls, Contacts, calls &amp; text'),
('','Nude photo warnings','Blurs the image first.','Communication Safety','Controls, Contacts, calls &amp; text, Sensitive content warnings'),
('','Location sharing','For a lost phone or a late ride.','Settings, Family, Location Sharing','Location tab'),])])
+pn('Where to find these','<b>iPhone:</b> Settings, Family, your child\'s name (1 to 6). <b>Android:</b> the Family Link app on your phone.')
+fn('iPhone steps are for iOS 27 with Family Sharing and a Child Account. Android steps are for a supervised Google Account. Purchase approval on Android covers buying through Google Play\'s billing. Sources: Apple Support; Google Family Link Help. Checked Dec. 24, 2026.'),'.rw{padding:5px 18px;line-height:1.18;column-gap:14px}.rw .k{font-size:25px}')
rj(R+'VENMOCASH','rj-cht-venmo-cash-app-6-settings-'+D,'6 Venmo and Cash App Settings to Change Before You Send Money','MONEY APPS',
H(56,'6 Venmo and Cash App Settings to','Change Before You Send Money')+
T('42px 1fr 372px',['','Venmo','Where'],[(c,(n(i),K(a,b),w)) for i,c,a,b,w in [
(1,'hi','Make payments private','New accounts can start as public, so strangers may see who you paid and the note.','Me, Settings, Privacy, <b>Private</b>'),
(2,'','Hide your past payments','Changing number 1 only covers new ones.','Same Privacy screen, past payments'),
(3,'','Hide your friends list','It shows who you know, which helps an impersonator.','Privacy, Friends List, <b>Private</b>')]],'fx')+'<div style="height:14px"></div>'+
T('42px 1fr 372px',['','Cash App','Where'],[(c,(n(i),K(a,b),w)) for i,c,a,b,w in [
(4,'hi','Turn on Security Lock','Choose "Sending payments" so it asks for your face, fingerprint, or PIN.','Profile icon, Security, <b>Security Lock</b>'),
(5,'','Limit who can request money','Random requests are a common scam.','Profile icon, Privacy, Payment requests, <b>Contacts only</b>'),
(6,'','Turn on payment alerts','You find out sooner if someone else sends money.','Profile icon, Notifications')]])
+pn('What no setting can fix','These apps work like cash. <b>If you send money to the wrong person or a scammer, you may not get it back.</b> Check the name and photo first.')
+fn('Menu names can change with app updates. Sources: Venmo Help Center and User Agreement; Cash App Support and Security pages. Checked Dec. 24, 2026.'),'.rw{padding:10px 20px}')
rj(R+'DOORBELL','rj-cht-doorbell-camera-4-settings-'+D,'Who Can See Your Doorbell Camera Video (and 4 Settings That Keep It Yours)','PRIVACY',
H(56,'Who Can See Your Doorbell Camera','Video (and 4 Settings That','Keep It Yours)')+
T('330px 1fr',['Who','When they can see it'],[
('',(K('People you added'),'Any time, until you remove them.')),
('',(K('The camera company'),'Saved clips sit on its servers. End-to-end encryption locks it out.')),
('',(K('Police'),'When you share a clip, with a search warrant, or in some emergencies.'))],'fx')+'<div style="height:14px"></div>'+
T('42px 1fr 384px',['','Setting to change','Ring example, in Control Center'],[(c,(n(i+1),K(a,b),w)) for i,(c,a,b,w) in enumerate([
('b','Remove old shared users','An ex, a former roommate, or a past house sitter.','User Permissions'),
('b','Save clips for less time','Covers new clips only. Delete old ones yourself.','Video and Snapshot Storage'),
('b','Turn on end-to-end encryption','Only your enrolled devices can open the video.','Video Encryption'),
('b','Choose your police request setting','You can always say no when police ask.','Public Safety')])])
+pn('The trade-off','With end-to-end encryption on, <b>shared users and some smart alerts stop working.</b> Decide which matters more to you.')
+fn('Settings and names differ by brand; look for a privacy or security menu in your camera\'s app. End-to-end encryption isn\'t available on every model. Sources: Ring Support (Control Center, end-to-end encryption, Community Requests, law enforcement guidelines). Checked Dec. 24, 2026.'),'.rw{padding:8px 20px}')
rj(R+'CARDATA','rj-cht-car-driving-data-4-settings-'+D,'Your Car May Share Your Driving Data, and 4 Settings to Turn It Off','CARS',
H(50,'Your Car May Share Your Driving Data,','and 4 Settings to Turn It Off')+
fr('Many newer cars send location, speed, and hard braking to the automaker. Some of it has reached insurers.')+
T('42px 1fr 420px',['','Setting','Where to look'],[(c,(n(i+1),K(a,b),w)) for i,(c,a,b,w) in enumerate([
('','The switch in the car','Turn off vehicle and driving data sharing on the screen.','<b>Ford:</b> Settings, then look for privacy or data sharing'),
('','The switch in the automaker\'s app','Look for data, privacy, or connected services.','<b>Toyota:</b> Account, Data Privacy Portal, decline the Vehicle Connectivity Consent'),
('','Driving scores','Leave any program that grades your driving or offers an insurance quote from it.','Often called Driving Score, Driver Feedback, or Driving Insights'),
('','Sharing with other companies','This can be separate from sharing with the automaker.','<b>Ford app:</b> Account, Legal and privacy, Privacy and data sharing')])])
+pn('See what\'s already out there','LexisNexis collects driving data for insurers. <b>You can get your report once a year at no charge,</b> dispute mistakes, and ask for a freeze.')
+fn('Turning sharing off can also turn off remote start, crash alerts, and stolen-car help. A January 2026 FTC order bars GM from giving driving data to consumer reporting agencies for 5 years. Sources: FTC; CFPB; Ford and Toyota privacy pages. Checked Dec. 24, 2026.'),'.rw{padding:12px 20px}')
rj(R+'LOCATION','rj-cht-who-sees-your-location-5-settings-'+D,'Who Can See Your Location Right Now (and 5 Settings to Check)','PRIVACY',
H(54,'Who Can See Your Location Right Now','(and 5 Settings to Check)')+
T('42px 1fr 440px',['','Who may see you','Check it here'],[(c,(n(i+1),K(a,b),w)) for i,(c,a,b,w) in enumerate([
('','People on your iPhone','Family, friends, or an ex you shared with once.','Find My, People, tap a name, <b>Stop Sharing My Location</b>'),
('','People on Google Maps','It keeps going until the time you picked runs out, or until you stop it.','Maps, your photo, Location sharing, tap a name, <b>Stop</b>'),
('','Friends on social apps','Snapchat and Instagram both have maps. Sharing is off until you turn it on.','<b>Snapchat:</b> Map, gear icon, Ghost Mode<br><b>Instagram:</b> map sharing, No one'),
('hi','Apps running in the background','Weather, games, and store apps rarely need it all day.','<b>iPhone:</b> Privacy &amp; Security, Location Services<br><b>Android:</b> Location, App location permissions'),
('hi','Someone with a hidden tracker','A tag in a bag or a car isn\'t tied to your phone\'s settings.','<b>Android:</b> Safety &amp; Emergency, Unknown tracker alerts, Scan now<br><b>iPhone:</b> keep tracking alerts on')])])
+pn('Two minutes, once a season','Open Find My or Google Maps and read the list of names. <b>If you wouldn\'t text that person where you are, stop sharing.</b>')
+fn('If you\'re worried about someone tracking you, talk with a domestic violence advocate first, since changes can tip them off. Sources: Apple Personal Safety guide; Google Maps and Android Help; Snapchat Support; Instagram. Checked Dec. 24, 2026.'),'.rw{padding:9px 20px;line-height:1.22}')
json.dump(OUT,open('out.json','w'),indent=1)
