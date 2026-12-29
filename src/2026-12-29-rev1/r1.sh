python3 $1 || exit 1
for f in $(python3 -c "import json;print(' '.join('h/'+v[1]+'.html' for v in json.load(open('$2')).values()))"); do python3 ../2026-12-28-picks/fit.py $f | tail -1 | grep -v "\[\]"; python3 /home/claude/fc1220/render2.py $f o | tail -1 | grep -v "'ov': 0, 'clip': 0" && echo $f; done; rm -f h/_*
cd o; montage $(python3 -c "import json;print(' '.join(v[1]+'.jpg' for v in json.load(open('../$2')).values()))") -tile 5x -geometry 540x675+6+6 /home/claude/rev1/new1.png
