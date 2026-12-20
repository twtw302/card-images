def page(title,body,extra=''):
    css=open('rj-base.css').read()
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>{title}</title>
<style>
{css}
.card{{flex-shrink:0}}
{extra}
</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content">
{body}
</main>
<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt="R.J. Weiss"><span class="footer-text">thewaystowealth.com</span></div><div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer>
</div></body></html>'''
