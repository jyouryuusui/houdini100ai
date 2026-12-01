from pathlib import Path
from bs4 import BeautifulSoup as B
import json,re
D=Path(__file__).resolve().parents[1]/'docs'
W=json.loads((D/'data/works.json').read_text(encoding='utf8'))
j=(Path(__file__).parent/'title_ja.txt').read_text(encoding='utf-8-sig').splitlines()
assert len(j)==len(W)==100
final={w['id']:(w['title'],v) for w,v in zip(W,j)}
old={'006':('The Stone Crown Crossing','石の王冠を戴く橋'),'007':('The Harp of the Gorge','峡谷のハープ'),'011':('The Broken Meridian','断たれた子午線'),'019':('The Obsidian Rain','黒曜石の雨'),'024':('The Giant Lotus Gate','巨大な蓮の門'),'041':('The Differential Archive','差動歯車の集積'),'048':('The Ringworld Excavation','リングワールドの発掘'),'052':('Voyager of the Hollow Moon','空洞の月の探査機'),'081':('The Synaptic Crossing','シナプスの交差点'),'082':('The Crystal Growth Laboratory','結晶成長の実験室'),'086':('Bridge at the Moment of Failure','崩壊する瞬間の橋'),'089':('The Tectonic Street','地殻変動の街路'),'095':('The Impossible Stair of Light','光の不可能階段'),'098':('The Penrose Horizon','ペンローズの地平線'),'099':('The Resonance Pendulum Chamber','共鳴する振り子の部屋')}
def add(s,el,en,ja):
 if el.select_one('.title-ja'):return
 content=el.get_text(strip=True)
 if en not in content:return
 # Preserve IDs or stage prefixes exactly.
 el.clear()
 a=s.new_tag('span',attrs={'class':'title-en','lang':'en'})
 a.string=content
 b=s.new_tag('span',attrs={'class':'title-ja','lang':'ja'});b.string=ja
 el.append(a);el.append(b)
def workid(el):
 href=el.get('href','')
 m=re.search(r'works/(\d{3})/',href)
 return m.group(1) if m else None
for p in D.rglob('*.html'):
 s=B(p.read_text(encoding='utf8'),'html.parser');route=p.parent.name
 for card in s.select('[data-search]'):
  i=next((workid(a) for a in card.select('a[href]') if workid(a)),None)
  if not i:continue
  h=card.select_one('h3')
  if h:
   el=h.find('a') or h
   en,ja=(old.get(i,final[i]) if route=='initial' else final[i]); add(s,el,en,ja)
  vals=[final[i][1]]
  if i in old:vals.append(old[i][1])
  existing=card['data-search']
  for v in vals:
   if v not in existing:existing+=' '+v
  card['data-search']=existing
 for a in s.select('a[href]'):
  i=workid(a)
  if not i or a.select_one('.title-ja'):continue
  en,ja=final[i]
  if p==D/'index.html':
   el=a.select_one('small')
   if el:add(s,el,en,ja)
  elif route=='metrics':add(s,a,en,ja)
 if p.parent.parent==D/'works' and route in final:
  en,ja=final[route];add(s,s.h1,en,ja);s.title.string=f'{ja} / {en} | Houdini × AI 100'
 if route=='evolution' or p.parent.parent==D/'works':
  for cap in s.select('figcaption'):
   text=cap.get_text(strip=True)
   if not ('初稿' in text or '最終' in text):continue
   for i,(en,ja) in final.items():
    en,ja=old.get(i,(en,ja)) if '初稿' in text else (en,ja)
    if text.endswith(en):add(s,cap,en,ja);break
 for link in s.select('link[rel=stylesheet][href]'):
  if 'assets/style.css' in link['href']:link['href']=link['href'].split('?')[0]+'?v=bilingual1'
 p.write_text(str(s),encoding='utf8')
for w in W:
 i=w['id'];w['title_ja']=final[i][1];w['initial_title_ja']=old.get(i,final[i])[1]
(D/'data/works.json').write_text(json.dumps(W,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
css=D/'assets/style.css'
t=css.read_text(encoding='utf8')
if '/* bilingual-title */' not in t:
 css.write_text(t+'''
/* bilingual-title */
.title-en,.title-ja{display:block;overflow-wrap:anywhere}
.title-ja{font-size:.88em;font-weight:500;color:#c0c0c0;line-height:1.4;margin-top:.2em}
h1 .title-ja{font-size:.53em;margin-top:.3em}
.home-images small .title-ja{color:#c0c0c0;font-size:1em}
figcaption .title-ja{font-size:.9em}
td .title-ja{font-size:.88em}
@media(max-width:600px){.title-ja{font-size:.9em}h1 .title-ja{font-size:.6em}}
''',encoding='utf8')
print('Bilingual titles:',len(final),'initial title changes:',len(old))
