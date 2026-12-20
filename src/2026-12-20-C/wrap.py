import sys
base=open('base.css').read(); foot=open('footer.html').read()
def card(title,extra_css,body):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>{title}</title>
<style>{base}
{extra_css}
</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content">
{body}
</main>
{foot}
</div></body></html>'''
