def page(title,topic,body,extra=''):
    css=open('tw-base.css').read()
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{css}
{extra}</style></head>
<body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{topic}</span></div>
<main class="content">{body}</main>
<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt=""><span class="footer-text">thewaystowealth.com</span><span class="footer-div">|</span><span class="footer-text">R.J. Weiss, CFP<sup>&reg;</sup></span></div>
<div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer></div></body></html>'''
