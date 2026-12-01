from pathlib import Path
import json,csv,re,html
from bs4 import BeautifulSoup as B
D=Path(__file__).resolve().parents[1]/'docs'
groups={
'空間・建築':[1,2,5,6,8,9,10,12],
'地形・鉱物':[3,13,14,15,16,17,18,20,28],
'工芸・オブジェ':[7,11,19,24,41,48,52,81,86,95,99],
'有機・自然':[21,22,23,25,26,27,74],
'布・構造':list(range(29,37)),
'機械・宇宙':[37,38,39,40,42,43,44,45,46,47,49,50,51],
'流体・水':list(range(53,61)),
'数理・幾何':[4]+list(range(61,74))+[94,96,98],
'生命・パターン':[75,76,77,78,79,80,82,83,84],
'破壊・抽象':[85,87,88,90,91,92],
'光・錯視':[89,93,97,100]}
m={f'{i:03}':g for g,ids in groups.items() for i in ids};assert len(m)==100 and sum(map(len,groups.values()))==100
f=D/'data/works.json';w=json.loads(f.read_text(encoding='utf8'));old={r['id']:r['category'] for r in w}
for r in w:r['category']=m[r['id']]
f.write_text(json.dumps(w,ensure_ascii=False,indent=2),encoding='utf8')
f=D/'data/scene-metrics.csv'
with f.open(encoding='utf-8-sig') as z:a=list(csv.DictReader(z))
for r in a:r['category']=m[r['id']]
with f.open('w',encoding='utf-8-sig',newline='') as z:wr=csv.DictWriter(z,fieldnames=list(a[0]));wr.writeheader();wr.writerows(a)
for route in ('gallery','migration','intent','initial','evolution'):
 f=D/route/'index.html';s=B(f.read_text(encoding='utf8'),'html.parser')
 select=s.select_one('#category');select.clear();tag=s.new_tag('option',value='');tag.string='すべて';select.append(tag)
 for g in groups:tag=s.new_tag('option');tag.string=g;select.append(tag)
 for card in s.select('[data-search]'):
  i=card['data-search'].split()[0];c=card['data-group'];new=m[i];card['data-group']=new;card['data-search']=card['data-search'].replace(c,new,1)
  if route=='gallery':
   label=card.select_one('.caption small');label.string=new
  if route=='intent':card.select_one('.num').string=i+' / '+new
 f.write_text(str(s),encoding='utf8')
for i,g in m.items():
 f=D/'works'/i/'index.html';s=f.read_text(encoding='utf8');s=re.sub(r'(<p class="eyebrow">'+i+r' / 100 · )[^<]+',lambda x:x.group(1)+g,s,count=1);s=s.replace('ものではない。。','ものではない。');f.write_text(s,encoding='utf8')
print('classification updated')
