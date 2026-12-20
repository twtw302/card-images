"""face_fill.py: put R.J.'s footer photo into a card's HTML and refuse to pass a card without it.
Usage: python3 face_fill.py card.html [out.html]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
b64 = open(os.path.join(HERE, 'rj-face.b64')).read().strip()
assert len(b64) > 1000, 'rj-face.b64 is empty'
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
t = open(src, encoding='utf-8').read()
uri = 'data:image/jpeg;base64,' + b64
t = t.replace('data:image/jpeg;base64,__FACE__', uri).replace('__FACE__', uri)
t = t.replace('{{FACE}}', uri)
bad = []
for tag in re.findall(r'<img[^>]*class="(?:rj-face|face|f-face|av)\b[^"]*"[^>]*>', t):
    if not re.search(r'src="data:image/jpeg;base64,[A-Za-z0-9+/=]{1000,}"', tag):
        bad.append(tag[:100])
if not re.search(r'<img[^>]*class="(?:rj-face|face|f-face|av)\b', t):
    bad.append('no footer photo element at all')
if bad:
    print('FACE CHECK FAIL:', *bad, sep='\n  '); sys.exit(1)
open(out, 'w', encoding='utf-8').write(t)
print('FACE CHECK PASS', out)
