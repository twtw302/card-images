python3 - <<'P'
import json
O={}
for n in('tw1','tw2','tw3','brk','rj'): O.update(json.load(open(f'out_{n}.json')))
json.dump(O,open('out.json','w'),indent=1);print(len(O))
P
python3 caps.py
