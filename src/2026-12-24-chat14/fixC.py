def ap(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)>=1,(f,a[:60],s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
ap('cards.py',[
("'Family Sharing, in Find My'","'Settings, Family, Location Sharing'"),
("'Contacts, calls &amp; text, Sensitive content warnings'","'Controls, Contacts, calls &amp; text, Sensitive content warnings'"),
("It asks for your face, fingerprint, or PIN before money moves.","Choose \"Sending payments\" so it asks for your face, fingerprint, or PIN."),
("You find out within minutes if someone else sends money.","You find out sooner if someone else sends money."),
("'Shared Users')","'User Permissions')"),
("A clip that\\'s gone can\\'t be requested or leaked.','Video Management, Video Storage Time'","Covers new clips only. Delete old ones yourself.','Video and Snapshot Storage'"),
("Sharing is always your choice when police ask you.","You can always say no when police ask."),
("Your Car Shares Your Driving Data","Your Car May Share Your Driving Data"),
("<b>Ford:</b> Settings, Privacy, Data sharing with Ford","<b>Ford:</b> Settings, then look for privacy or data sharing"),
("<b>Ford app:</b> Privacy and data sharing, Manage Data with Third Parties","<b>Ford app:</b> Account, Legal and privacy, Privacy and data sharing"),
])
ap('caps.py',[
("On Android, a teen may be able to end supervision, but you'll get a notice.","On Android, a child under 18 needs a parent's approval to end supervision, and you both get a notice."),
("You can limit who your child can call and text, and","You can limit who your child can call and text in the phone's main apps, and"),
("It asks for your face, fingerprint, or PIN before a payment goes out, so someone holding your unlocked phone can't empty your balance.","Set it to cover sending payments. Then it asks for your face, fingerprint, or PIN first, which helps stop someone holding your unlocked phone."),
("Check the name, the photo, and the last four digits of the phone number before you tap Pay.","Check the name, the photo, and the username before you tap Pay. Venmo may also ask you to verify a new person's phone number."),
("You can choose a shorter time, and a video that's already been deleted can't be requested, hacked, or shared.","You can choose a shorter time. On Ring, that only covers new videos, so delete old ones you don't need."),
("Most cameras encrypt your video, but the company can still open it.","Many cameras encrypt your video, but the company may still be able to open it."),
("and some older models don't support it","and some models don't support it"),
("you can turn off the notices.","you can turn off the emails about them."),
("The company can be required to hand over saved video, and Ring says it notifies the owner first unless it's barred from doing so. Ring also reserves the right to respond in an emergency.","The company can be required to hand over saved video it can open. Ring says it tells the owner first, with some exceptions. In an emergency, it may respond first and tell you after."),
("They need you to share it or a legal order served on the company.","They need you to share video, or a search warrant to the company for saved clips."),
("finalized an order against GM and OnStar for collecting and selling that kind of data","finalized an order settling claims that GM and OnStar collected and sold that kind of data"),
("On many newer Fords, there are separate switches for vehicle data and driving data.","Ford lists vehicle data and driving data separately, and the taps vary by model."),
("In the Ford app, it's listed as Manage Data with Third Parties.","In the Ford app, it's listed as Manage Data with Third Parties, and it covers Google Maps and your preferred dealer."),
("On an iPhone, the person isn't sent an alert when you stop in Find My, but they won't see you on their list anymore. If you start again, they do get a notice.","They may notice. Your location disappears from their Find My, and on older iPhone software they may get a message that you stopped."),
("Everyone on that list who can see you is there. Tap a name, then Stop Sharing My Location. You can also hide your location for the rest of the day.","Check each name to see if you're sharing with them. Tap a name, then Stop Sharing My Location. You can also hide your location from someone, but sharing starts again the next day."),
])
