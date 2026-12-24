import json,re,html,hashlib,os,secrets,shutil
import importlib.util
PS="P.S. If you like learning about money this way, you'll like my book, 50 Lessons Every Adult Should Know About Money. Sign up for my Friday email on the Ways to Wealth home page and I'll send you the whole book as a PDF. The email itself is short: the week's top post, what's new on the blog, and the best article I read."
DC="The content shared here is for educational and informational purposes only. It is not personalized investment, tax, legal, or financial advice. Consult a licensed professional before making decisions based on your specific situation."
def end(b,tag,ig=False): return b.strip()+'\n\n#thewaystowealth'+tag+('' if ig else '\n\n'+PS)+'\n\nR.J. Weiss, CFP®\n\n'+DC
C={}
def add(k,tag,body,ig=None): C[k]=dict(cap=end(body,tag),ig=end(ig,tag,True) if ig else '')
w=open('../2026-12-23-c/rer-captions-2026-12-23-c.md').read()
b=w[w.index('🏦'):]; b=b[:re.search(r'\n\n(P\.S\.|#thewaystowealth|R\.J\. Weiss)',b).start()]
o='These limits go up each year, and the card will show the new ones once Medicare posts them.'; assert o in b
add('TW-20261223-RER-09','medicare',b.replace(o,"These limits go up each year, so check Medicare's website for the current figures when you apply."))
w=open('../2026-12-23-chat-weddings/chat-captions-2026-12-23-weddings.md').read()
b=w[w.index('📝'):]; b=b[:b.index('\n\n#thewaystowealthsavings')]
o='the average rate banks charged on a two-year personal loan this fall'; assert o in b
add('RJ-20261223-CHT-WEDDECIDE13','savings',b.replace(o,'the average rate the Federal Reserve reported for two-year personal loans at banks in the third quarter of 2026'))
add('TW-20261222-CHT-CY01','retirement','''🔒 Someone may be able to move your retirement account to another brokerage without ever knowing your password.

They open an account in your name at a different firm, using details stolen somewhere else. Then they ask that firm to bring your investments over. That's how a normal transfer works too, which is the problem. It starts at the new firm, not at yours. The request usually needs your account number, so be careful with old statements.

A transfer lock closes that door. While it's on, your brokerage turns away requests to move the account. When you want to move, you turn it off first.

Fidelity, Vanguard, Interactive Brokers, Robinhood, and Webull let you do it yourself in the security or account settings. J.P. Morgan and Wells Fargo have it, but customer service has to turn it on. Merrill Edge has no dedicated lock, according to the senators' letter, but it's worth calling to ask what restriction it can add.

Schwab, Citi, E*TRADE, and Morgan Stanley are the ones to ask about. An August letter from two U.S. senators to the industry's regulator said they had no lock. A November guide reported that E*TRADE and Morgan Stanley have since added one, but the firms' own pages don't confirm it. If you're with one of the four, call and ask what it can do today.

Ask one more question wherever you are: does the lock cover my IRA? Vanguard's, Robinhood's, and Webull's public pages don't clearly say. Webull does say retirement accounts pending a full distribution aren't eligible. Check that the account you care about most shows as locked.

Then find out what else the lock stops. Robinhood's blocks withdrawals too. Fidelity's stops electronic money going out. Webull's leaves bank transfers alone.

If you help a parent with their accounts, do this one together. The IRA may be the largest thing they own besides the house.'''.replace("according to the senators' letter","according to an August letter from two U.S. senators to the industry's regulator").replace("An August letter from two U.S. senators to the industry's regulator said they had no lock.","The same letter said they had no lock."))
t3='''🍕 If your bank asks for your mother's maiden name when you set up a security question, there's a good argument for giving a completely made-up answer.

Your mother's maiden name is a fact about your family. It's also something someone else may be able to look up.

Other answers don't even need looking up. In a 2015 study, Google found that guessing "pizza" for favorite food worked nearly 20% of the time among English speakers, on the first try. Ten guesses got the father's middle name about 15% of the time.

The federal government's own password standard now says sites shouldn't use security questions. Its example of one to avoid is the name of your first pet. Plenty of sites still ask anyway, so the fix falls to you.

Treat the answer like a password. The site doesn't check whether your favorite food is really lasagna. It only checks that you type the same thing next time. So make the answer a few random words with no link to you.

This only applies to recovery questions you set up yourself. When a bank, lender, or government form asks for facts about you, or quizzes you from your credit file to confirm who you are, give the true answer.

Just making something up isn't enough. In the same research, 37% of people had given false answers on purpose, and it often backfired because so many picked the same fakes. Random is what helps, not merely untrue.

Then save it. Google found 40% of its English-speaking U.S. users couldn't remember their own answers when they needed them. Put the question and your answer in the notes section of that login in your password manager.

Use a different answer at each site. If one company gets hacked, the answer it stored shouldn't open your account somewhere else.

If a site offers a passkey or an authenticator app instead of questions, take that.

Start with your email, your bank, and your cell phone carrier. Those three can be used to reset nearly everything else.'''
add('RJ-20261222-CHT-CY03','savings',t3,t3.replace('If a site offers a passkey or an authenticator app instead of questions, take that.\n\n',''))
t4='''🔑 "What if the password company gets hacked?" is a fair question, and the answer depends on one thing: whether the company has the key.

Apple Passwords, 1Password, Bitwarden, Dashlane, Keeper, LastPass, NordPass, and Proton Pass all say they don't. Your passwords are scrambled on your own device before anything gets stored, and only you can unscramble them. If somebody breaks in and copies the files, they still need your key.

This isn't just theory. In 2022, someone copied backups of LastPass customers' vaults. The passwords inside were still encrypted, but the website addresses weren't. How well each person was protected came down to how strong their main password was. That's the reason to make yours long and never use it anywhere else.

Google Password Manager is the one to check. Its standard setup protects your passwords with Google's own encryption. Turn on on-device encryption, and Google says only you have the key to unlock them. That also means a lost key can lock you out, so add a recovery phone and email before you start.

Microsoft says Edge encrypts your synced passwords, including on your device before they sync. Its security page doesn't say whether Microsoft could unlock them. That's not proof that it can. It's a question the page leaves open.

There's a trade-off with the first group. When a company can't see your passwords, it often can't rescue you if you lose your way in. Save your recovery key or emergency kit on paper, somewhere your spouse could find it.

Don't let any of this push you back to a notebook of repeated passwords. Reusing one password is the bigger danger for most people. When one site leaks, thieves try that same login at banks and email accounts.

If you have an iPhone, Apple's Passwords app is already on it, and it's in the first group.'''
add('RJ-20261222-CHT-CY04','savings',t4,t4)
add('RJ-20261222-CHT-CY05','savings','''🛡️ Many people assume that if a thief empties their brokerage account, the brokerage pays them back. It may. But that promise comes with conditions, and some of them depend on what you did.

Start with codes. A caller says there's fraud on your account and asks you to read back the number they just texted you. If you do, the firm may treat what happens next as something you authorized. Fidelity, Schwab, Vanguard, and E*TRADE all say something like that about shared logins.

Remote access is next. If a "support" agent wants you to install something so they can see your screen, stop. Schwab says activity by someone outside the firm that you let into your device isn't covered.

Apps count too. Schwab and Fidelity both say activity through an outside app or AI tool you gave access to can be treated as yours. Take back access from anything you've stopped using.

The fourth one catches careful people. If a scammer talks you into making the transfer yourself, nobody broke in. Vanguard says a transaction you make at someone else's request may count as authorized.

Then there's time. Fidelity wants you to review new statements and alerts within 30 days, and to call right away if something looks wrong. Schwab won't cover extra losses caused by a late report.

None of this makes the guarantees worthless. They're written for the case where a thief gets in without your help and you report it quickly. So protect that case. Keep codes to yourself, turn on alerts, and read what your brokerage sends you.

And if someone calls to say your account is in trouble, hang up. Call the number on your statement.''')
add('RJ-20261222-CHT-CY06','savings','''🎧 You join a video call, you can see the other person, and then a message says they can't hear you. There's a link to fix your audio. The link is the scam.

The FBI put out an alert about this one on November 12. In the version it described, the invitation comes from the real account of someone you know, because that person was hacked first. The video you see was recorded earlier. The people being targeted worked mainly in crypto and software, but the trick would work on anyone who takes video calls.

The FBI's advice is to never run an update from inside a meeting. Close it and update the app on its own. Then check with the person another way, such as a text or a phone call.

The other five have been around longer, and they share a design. Each one gives you a small problem and a fast way to fix it. A login you don't recognize. A package that's stuck. A toll you may have forgotten. You're busy, so you tap.

You don't have to figure out whether the message is real. That's the part I like about the right-hand column. If your bank did see a strange login, it'll be there when you open the bank's app yourself. If a package is stuck, your order page will say so. You get the true answer either way, and the link never matters.

Old advice said to look for bad spelling. I wouldn't lean on that anymore. AI writes clean English, and it can work in details about you.

If you already clicked, don't be embarrassed, and don't wait. Update your security software and run a scan. If you typed in a password, change it from a different device. If you gave out a card or bank number, call the bank.

The person in your family who answers every text may need the short version: close it, then go there yourself.''')
F={'TW-20261223-RER-09':'twtw-rer-medicare-savings-programs-part-b-2027-2026-12-23','RJ-20261223-CHT-WEDDECIDE13':'rj-cht-13-wedding-money-decisions-2026-12-23'}
for k,n in dict(CY01='twtw-cht-brokerage-transfer-lock-12-firms',CY03='rj-cht-7-security-questions-dont-answer',CY04='rj-cht-password-managers-who-can-see',CY05='rj-cht-lose-brokerage-fraud-protection-5',CY06='rj-cht-6-scam-excuses-to-click',CY07='rj-cht-face-id-does-bank-get-your-face',CY08='rj-cht-unsubscribe-or-block-emails',CY09='rj-cht-ai-assistant-email-5-limits',CY10='rj-cht-guest-wifi-which-devices').items(): F[('TW' if k=='CY01' else 'RJ')+'-20261222-CHT-'+k]=n+'-2026-12-22'
bad=re.compile(r"[\u2013\u2014]|free money|free cash|claim your|you're owed|\b\d{3}-\d{3}-\d{4}|quietly|crucial|dive into|navigate|\beveryone\b|\bfree\b",re.I)
P=json.load(open('plan.json')) if os.path.exists('plan.json') else {}
for k,f in F.items():
    h=re.sub(r'<style.*?</style>|<[^>]+>',' ',html.unescape(open('h/'+f+'.html').read()),flags=re.S)
    for n,x in [('card',h)]+([('cap',C[k]['cap'])] if k in C else []):
        for m in bad.finditer(x): print('HIT',k,n,x[max(0,m.start()-30):m.end()+20])
    x=P.get(k,{}).get('hex') or secrets.token_hex(8); shutil.copy('o/'+f+'.jpg','../../c/'+x+'.jpg'); P[k]=dict(hex=x,file=f)
    s=''
    if k in C:
        for e,q in(('txt',C[k]['cap']),('ig.txt',C[k]['ig'])):
            if q: open(f't/{k}.{e}','w').write(q); s+=f"\n  {e} {len(q)} sha256:{hashlib.sha256(q.encode()).hexdigest()}:{os.path.abspath('t/'+k+'.'+e)}"
    print(k,x,s)
json.dump(P,open('plan.json','w'),indent=1);json.dump(C,open('caps.json','w'),indent=1,ensure_ascii=False)
