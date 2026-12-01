from pathlib import Path
import json,csv,html,hashlib,collections,datetime,re
from PIL import Image
from bs4 import BeautifulSoup as B
P=Path(__file__).resolve().parents[1];D=P/'docs';W=Path.home()/'Documents/HoudiniAC_Work';S=W/'Solaris100_20261129';R=W/'stage_variety_pilot_20261121_a/review'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def esc(x):return html.escape(str(x),quote=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
works=load(D/'data/works.json');src={x['id']:x for x in load(S/'source_inventory.json')}
feedback=collections.defaultdict(list)
for r in csv.DictReader((S/'direction_audit_20261130/human_feedback_selected.csv').open(encoding='utf-8-sig')):feedback[r['id']].append(r['feedback_summary'])
br={x['id']:x for x in csv.DictReader((S/'direction_audit_20261130/brightness_all_100.csv').open(encoding='utf-8-sig'))}
stages=collections.defaultdict(list)
for f in R.glob('*_still_pair.json'):
 r=load(f);img=Path(r.get('png') or '')
 if not img.is_file() or not r.get('png_sha256') or sha(img)!=r['png_sha256']:continue
 i=f.name[:3];v=r.get('version') or f.name[4:-16]
 stages[i].append({'version':v,'path':img,'time':f.stat().st_mtime,'sha256':r['png_sha256']})
for a in stages.values():a.sort(key=lambda x:x['time'])
notes={
'icefall03':'氷山の割れ目と面の凹凸を追加','cablekeepengineering03':'橋脚・桁・アンカーの構造を再設計','cablekeepworld04':'河岸・丘陵・植生を追加','limestone01':'石のアーチ橋','vault02':'アーチをヴォールト空間へ配置','vaultorgan05':'橋をパイプオルガンに置換','harpvoid01':'橋・ハープ型の構造','kintsugibowl02':'金継ぎの器へ変更','kintsugilacquer03':'不均一な割れと漆の表現','urushiteaset04':'茶器の縁と輪郭を変更','meridianvoid01':'橋を主役とした案','roserupture01':'花状ガラスの破片を主役に変更','canalgatecourt03':'橋・対岸の構造を追加','canalworld04':'河岸と周辺景観を拡張','sandstorm04':'砂嵐を追加した地形','prismstorm03':'抽象的な鉱物・光の案','prismstorm04':'明暗を修正した鉱物案','cloisonnemoth01':'七宝風の蛾に変更','cloisonnebutterfly02':'翅・触覚・胴体の輪郭を調整','screecathedral02':'岩層と斜面の岩を追加','screecathedral03':'岩の密度と地形の接続を調整','meanderingboatvalley04':'蛇行する川と船体','lotusjewel01':'花を主役にした案','moonlacquerfan02':'扇のモチーフに変更','auricarchive02':'金色の枝と先端球の案','auricarchive03':'先端表現の修正','wovenpavilioncourt01':'反復する屋根構造','wovencontinuum02':'連続するアーチと配置','wovenartisan03':'材質・配色を変更','luthiervoice01':'ギアから弦楽器へ変更','luthiervoice02':'ヴァイオリンの形状を調整','excavationfolio01':'発掘構造の案','ammonitearchive01':'アンモナイトを主役に変更','amberflight02':'トンボのモチーフへ変更','jadefiligreeflight03':'翅・胴体の装飾と輪郭を調整','stormgallery02':'発光効果を加えた構図','luminousecho03':'発光線と配置を調整','crownplinth01':'初期の水冠形状','crownwaterglass01':'透明な材質を試行','crownwaterglass02':'透明材質を再調整','crownliquid05':'液膜・縁・飛沫の形状を修正','crownfluidjet06':'水滴クラウンの形状と反射を修正','inkhelix01':'初期のDNA形状','helixchroma02':'色と構図を変更','verticalribbon04':'細長い全景の二重らせん','radialporcelain03':'放射状の花形モチーフ','midnightharvest01':'月・衛星から別の主役へ変更','chromaticinterference01':'街路から抽象的な色・形へ変更'}
preferred={'005':['drydock01','cablekeepengineering03'],'006':['limestone01','vault02'],'007':['harpvoid01','kintsugilacquer03'],'012':['gateplaza01','canalgatecourt03'],'019':['prismstorm04','cloisonnemoth01'],'020':['glacialfissure04','screecathedral03'],'033':['wovenpavilioncourt01','wovencontinuum02'],'048':['ammonitearchive01','amberflight02'],'053':['crownwaterglass02','crownliquid05'],'077':['inkhelix01','helixchroma02'],'081':['winesignal02','synapsecontrast02']}
out=D/'assets/direction';out.mkdir(exist_ok=True);records=[];cards=[]
for w in works:
 i=w['id']; title=w['title']; group=w['category']; folder=D/'assets/works'/i
 source=Path(src[i]['png']); sourcehash=sha(source)
 selected=next((x for x in stages[i] if x['sha256']==sourcehash),None)
 candidates=[x for x in stages[i] if x['sha256']!=sourcehash and (selected is None or x['time']<=selected['time'])]
 if i in preferred:
  chosen=[x for x in candidates if x['version'] in preferred[i]]
 else:chosen=[]
 if not chosen and candidates:chosen=[candidates[0]] if len(candidates)==1 else [candidates[0],candidates[-1]]
 if len(chosen)>2:chosen=chosen[:2]
 timeline=[{'label':'初稿','file':folder/'initial-thumb.webp','caption':'初期画像'}]
 for x in chosen:
  fn=out/f'{i}_{x["version"]}.webp'
  with Image.open(x['path']) as im:
   im=im.convert('RGB');im.thumbnail((480,480));im.save(fn,'WEBP',quality=76,method=5)
  timeline.append({'label':'修正候補','file':fn,'caption':notes.get(x['version'],'制作途中の候補画像')+' / '+x['version'],'source_sha256':x['sha256']})
 source_version=next((x['version'] for x in stages[i] if x['sha256']==sourcehash),None)
 timeline.append({'label':'Mantra 採用原版','file':folder/'mantra-thumb.webp','caption':notes.get(source_version,'移行に採用した原版（候補とは別系統の場合あり）')+(' / '+source_version if source_version else '')})
 if len(timeline)<4:timeline.append({'label':'Solaris 移行試験','file':folder/'parity-thumb.webp','caption':f'原版との平均表示輝度比 {float(br[i]["parity_display_ratio"]):.2f}'})
 timeline.append({'label':'Solaris 最終版','file':folder/'thumb.webp','caption':f'平均表示輝度比 {float(br[i]["final_display_ratio"]):.2f} / {br[i]["final_version"]}'})
 assert 2<=len(timeline)<=5
 figures=[]
 for t in timeline:
  with Image.open(t['file']) as im:dw,dh=im.size
  rel='../'+t['file'].relative_to(D).as_posix();figures.append(f'<figure><img loading="lazy" decoding="async" src="{rel}" width="{dw}" height="{dh}" alt="{esc(title+" "+t["label"])}"><figcaption><b>{esc(t["label"])}</b><small>{esc(t["caption"])}</small></figcaption></figure>')
 fbs=feedback[i]; fb=''.join('<li>'+esc(x)+'</li>' for x in fbs)
 instruction=f'<h4>個別指示（記録の要約、記録順）</h4><ol>{fb}</ol>' if fbs else '<p class="muted">選定した個別指示記録なし。途中画像と全体の明るさ調整を表示。</p>'
 if fbs:instruction+='<p class="muted">候補の出力記録順と指示の要約を併記。各指示と各画像の一対一対応は未確認。</p>'
 cards.append(f'<article class="direction-card" data-search="{esc(i+" "+title+" "+group+" "+" ".join(fbs))}" data-group="{esc(group)}"><h3><a href="../works/{i}/">{i}　{esc(title)}</a></h3><div class="direction-strip" style="--cols:{len(timeline)}">'+''.join(figures)+'</div>'+instruction+'</article>')
 records.append({'id':i,'title':title,'images':[{'label':t['label'],'caption':t['caption'],'asset':t['file'].relative_to(D).as_posix(),**({'source_sha256':t['source_sha256']} if 'source_sha256' in t else {})} for t in timeline],'feedback':fbs})
base=B((D/'evolution/index.html').read_text(encoding='utf8'),'html.parser');base.title.string='制作過程・ディレクション | HoudiniとAI';base.main.clear()
intro='<h1>制作過程・ディレクション</h1><p class="lead">100作品の初稿、記録が残る修正候補、移行前原版、最終版を最大5枚で比較。個別指示は選定した記録の要約（59件・38作品）。初期画像・候補・最終版は制作時の画像を縮小したものです。</p><p>全体への指示：Mantra原版と同程度の明るさを基準にし、材質や照明が改善する場合は暗さも許容する。表示輝度比は画像の平均値であり、品質の点数ではありません。</p>'
filters='<div class="filters"><label>作品検索<input id="search" placeholder="番号・タイトル・指示"></label><label>分類<select id="category"><option value="">すべて</option>'+''.join('<option>'+esc(x)+'</option>' for x in dict.fromkeys(w['category'] for w in works))+'</select></label><span id="count" aria-live="polite">100作品</span></div>'
base.main.append(B(intro+filters+''.join(cards),'html.parser'));(D/'direction').mkdir(exist_ok=True);(D/'direction/index.html').write_text(str(base),encoding='utf8')
(D/'data/direction.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
for p in D.rglob('*.html'):
 s=B(p.read_text(encoding='utf8'),'html.parser');depth=len(p.relative_to(D).parts)-1;prefix='../'*depth or './'; nav=s.select_one('header nav')
 if nav and not nav.select_one('a[href$="direction/"]'):
  a=s.new_tag('a',href=prefix+'direction/');a.string='制作過程';ref=next((x for x in nav.find_all('a') if x.get('href','').endswith('evolution/')),None);ref.insert_after(a) if ref else nav.append(a)
 if p==D/'index.html':
  links=s.select_one('.home-links')
  if links and not links.select_one('a[href="direction/"]'):
   a=s.new_tag('a',href='direction/');a.append('制作過程・ディレクション ');span=s.new_tag('span');span.string='100点';a.append(span);links.append(a)
 p.write_text(str(s),encoding='utf8')
css=D/'assets/style.css';t=css.read_text(encoding='utf-8-sig')
if '.direction-strip' not in t:css.write_text(t+'\n.direction-card{border-bottom:1px solid #333;padding:16px 0 20px}.direction-strip{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:7px}.direction-strip figure{margin:0;min-width:0}.direction-strip img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:contain;background:#000}.direction-strip figcaption{font-size:12px;color:#bbb;padding:6px 0;overflow-wrap:anywhere}.direction-strip figcaption small{display:block;font-size:11px}.direction-card h4{font-size:13px;margin:10px 0 3px}.direction-card ol{font-size:13px;margin:3px 0 8px;padding-left:22px}.direction-card p{font-size:12px;margin:5px 0}@media(max-width:600px){.direction-strip{gap:3px}.direction-strip figcaption{font-size:10px}.direction-strip figcaption small{font-size:9px}.direction-card ol{font-size:12px}}\n',encoding='utf8')
print('Works',len(records),'images',sum(len(x['images']) for x in records),'additional',len(list(out.glob('*.webp'))),'individual feedback',sum(bool(x['feedback']) for x in records))
