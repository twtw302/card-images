#!/bin/bash
# build.sh card.html outdir/name -> name.jpg plus -360 and -200 thumbs
set -e
K=$(dirname "$0"); N=$2
python3 $K/face_fill.py "$1" $N.filled.html >/dev/null && echo FACE CHECK PASS
node $K/render.js $N.filled.html $N.png
python3 -c "
from PIL import Image
im=Image.open('$N.png').convert('RGB'); assert im.size==(2160,2700), im.size
im=im.resize((1080,1350),Image.LANCZOS); im.save('$N.jpg',quality=90,optimize=True,subsampling=0)
im.resize((360,450),Image.LANCZOS).save('$N-360.png'); im.resize((200,250),Image.LANCZOS).save('$N-200.png')
print('JPEG',Image.open('$N.jpg').size)"
rm -f $N.filled.html
