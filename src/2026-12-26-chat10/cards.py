exec(open('head.py').read())
import json
P='TW-20261226-CHT-';J='RJ-20261226-CHT-'
sec=lambda x,c:f'<div style="background:{c};color:#FAF9F7;font-size:18px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:9px 22px;flex:0 0 auto">{x}</div>'
def G(t,c,rs,w='330px'): return sec(t,c)+''.join(f'<div class="rw {k}" style="grid-template-columns:{w} 1fr"><div><b>{a}</b></div><div>{b}</div></div>' for k,a,b in rs)
tw(P+'VADIC','twtw-cht-va-survivor-benefits-2027-'+D,'VA Survivor Benefits for 2027: Who Qualifies for $1,760.53 a Month?','VETERANS',
H(66,'VA Survivor Benefits for 2027:','Who Qualifies for $1,760.53','a Month?')+
'<div class="cd">'+sec('One of these is true about the death','#293352')+
''.join(f'<div class="rw" style="grid-template-columns:42px 1fr"><div class="n">{i}</div><div>{x}</div></div>' for i,x in enumerate(['<b>They died on active duty</b> or during military training.','<b>A service-connected illness or injury caused it,</b> even decades later.','<b>It was something else, but VA had rated them totally disabled</b> from a service-connected condition for at least 10 years before they died.*'],1))+
sec('And this is true about you','#293352')+
''.join(f'<div class="rw" style="grid-template-columns:42px 1fr"><div class="n">{i}</div><div>{x}</div></div>' for i,x in [(4,'<b>You were married at least 1 year,</b> or had a child together, or married within 15 years after the service period when the illness or injury began.****'),(5,'<b>You lived together until the death.</b> If you were separated, it wasn\'t your fault.'),(6,'<b>You aren\'t remarried now,</b> or you remarried at 55 or older on or after January 5, 2021.**')])+
sec('What VA can add each month','#3e74b4')+
'<div class="rw b" style="grid-template-columns:1fr 1fr;font-size:21px"><div><b class="v" style="font-size:26px">+$436.15</b> each child under 18</div><div><b class="v" style="font-size:26px">+$436.15</b> you need daily help</div></div>'
'<div class="rw b" style="grid-template-columns:1fr 1fr;font-size:21px"><div><b class="v" style="font-size:26px">+$373.84</b> 8-year rule***</div><div><b class="v" style="font-size:26px">+$204.31</b> you\'re housebound</div></div></div>'+
pn('What it\'s worth','<b>$21,126 a year, with no federal income tax.</b> It isn\'t automatic for most families. You have to apply.')+
fn('*Or since leaving active duty and at least 5 years, or 1 year for some former POWs. **Or at 57 or older on or after December 16, 2003. ***Rated totally disabled for the 8 full years before death, and married to you for those 8. ****Died on active duty? Apply even if you were married less than a year. For deaths on or after January 1, 1993. Rates from December 1, 2026. Source: VA. Checked Dec. 26, 2026.'),'.rw{padding:6px 22px}.n{width:36px;height:36px;font-size:19px}')
c=lambda p,cap,ex,col='':f'<b class="v {col}" style="font-size:38px">{p}</b><br><span style="font-size:20px">of your one-way fare,<br>up to <b>{cap}</b></span>'
rj(J+'BUMPED','rj-cht-airline-bumps-you-what-they-pay-'+D,'How Much Does an Airline Have to Pay When It Bumps You?','TRAVEL',
H(62,'How Much Does an Airline Have','to Pay When It Bumps You?')+fr('When a flight is oversold and you <b>didn\'t volunteer to give up your seat.</b>')+
T('250px 1fr 1fr',['You arrive late by','Flight inside the U.S.','Flight leaving the U.S.'],[
('',('<b>1 hour or less</b>','<b class="v">$0</b>','<b class="v">$0</b>')),
('',('<b>More than 1 hour, less than 2</b>',c('200%','$1,075',''),c('200%','$1,075',''))),
('b',('<b>2 hours to less than 4</b>',c('400%','$2,150','','bl'),c('200%','$1,075',''))),
('b',('<b>4 hours or more,</b> or no new flight',c('400%','$2,150','','bl'),c('400%','$2,150','','bl')))])+
'<div class="cd fx" style="margin-top:14px">'+sec('When they owe you nothing extra','#A51C30')+'<div class="rw r" style="grid-template-columns:1fr 1fr;padding:10px 22px"><div>&bull; <b>You checked in or got to the gate late</b><br>&bull; <b>They swapped in a smaller plane</b> for safety or operations</div><div>&bull; <b>The plane has fewer than 30 seats</b><br>&bull; <b>You volunteered.</b> Then you get what you agreed to</div></div></div>'+
pn('Ask for a check','On a $300 one-way ticket, 400% is $1,200. <b>You can turn down the voucher and take a check that same day.</b>')+
fn('Fare includes taxes and mandatory fees. Late means your new flight\'s planned arrival. If that flight leaves before they can pay you, they have 24 hours. Planes with 60 or fewer seats can also bump for weight limits. A canceled or delayed flight has different rules. Sources: 14 CFR Part 250; U.S. Department of Transportation. Checked Dec. 26, 2026.'),'.rw{padding:8px 22px}')
rj(J+'NOAI','rj-cht-turn-off-ai-on-your-phone-'+D,'Don\u2019t Want AI on Your Phone? Here\u2019s What You Can Turn Off','PHONE SETTINGS',
H(60,'Don\'t Want AI on Your Phone?','Here\'s What You Can Turn Off')+
'<div class="cd">'+G('iPhone on iOS 27 (15 Pro, or 16 and newer)','#293352',[('','The new Siri AI','Settings, Siri, <b>Turn Off Siri.</b> Turn Siri back on and pick <b>Siri Classic</b> for the old one'),('','Notification summaries','Settings, Notifications, <b>Summarize Notifications</b>'),('','Text and email summaries','Settings, Apps, <b>Messages</b> or <b>Mail,</b> then the Summarize switch'),('','Replies in your style in Mail','Settings, Apps, Mail, <b>Personalize Smart Replies</b>')])+
G('Android phones with Gemini','#293352',[('','Gemini as your assistant','Settings, Apps, Default apps, Digital assistant app, <b>None</b>'),('','The power button','Settings, System, Gestures, <b>Press &amp; hold power button</b>'),('','"Hey Google"','Gemini app, Menu, your picture, Settings, <b>Talk to Gemini hands-free,</b> off'),('','Your saved chats','Gemini app, Menu, your picture, <b>Gemini History,</b> Turn off')])+
G('Samsung Galaxy (extra steps)','#293352',[('','Galaxy AI features','Settings, Galaxy AI, <b>turn off each one you can,</b> then restart'),('b','Keep it off the cloud','Settings, Galaxy AI, <b>Process data only on device</b>')])+'</div>'+
pn('What you can\'t do','<b>There\'s no single off switch on any of these.</b> And Google no longer lets you go back to the old Google Assistant on a phone.')+
fn('Still on iOS 26? One switch covers most of it, under Settings, Apple Intelligence &amp; Siri. iPhones older than the 15 Pro don\'t have Apple Intelligence. Names vary by phone and update, so search Settings if yours differ. Sources: Apple, Google, and Samsung support pages. Checked Dec. 26, 2026.'),'.rw{padding:5px 22px;font-size:21px}')
json.dump(OUT,open('out.json','w'),indent=1)
