import sys
from PIL import Image
fs=sys.argv[2:];W,H=760,950
s=Image.new('RGB',(W*2+10,H*((len(fs)+1)//2)+10),'#888')
for i,f in enumerate(fs): s.paste(Image.open(f).resize((W,H),Image.LANCZOS),((i%2)*(W+10),(i//2)*(H+10)))
s.save(sys.argv[1],quality=88)
