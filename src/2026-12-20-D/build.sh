#!/bin/bash
# build.sh card.html name -> name.jpg plus thumbs
set -e
python3 face_fill.py "$1" /tmp/claude-0/-home-claude-card-images/75221c43-4c72-5dd0-a5c4-f49861718a79/scratchpad/filled.html >/dev/null && echo FACE CHECK PASS
node render.js /tmp/claude-0/-home-claude-card-images/75221c43-4c72-5dd0-a5c4-f49861718a79/scratchpad/filled.html /tmp/claude-0/-home-claude-card-images/75221c43-4c72-5dd0-a5c4-f49861718a79/scratchpad/$2.png
python3 -c "
from PIL import Image
s='/tmp/claude-0/-home-claude-card-images/75221c43-4c72-5dd0-a5c4-f49861718a79/scratchpad/'
im=Image.open(s+'$2.png').convert('RGB'); assert im.size==(2160,2700), im.size
im=im.resize((1080,1350),Image.LANCZOS); im.save('$2.jpg',quality=90,optimize=True,subsampling=0)
im.resize((360,450),Image.LANCZOS).save(s+'$2-360.png'); im.resize((200,250),Image.LANCZOS).save(s+'$2-200.png')
print('JPEG',Image.open('$2.jpg').size)"
