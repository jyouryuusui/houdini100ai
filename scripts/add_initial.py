from pathlib import Path
import json,html,hashlib,csv,datetime,re
from PIL import Image
from bs4 import BeautifulSoup as B
P=Path(__file__).resolve().parents[1]; D=P/'docs'; A=D/'assets/works'
C=Path(r'D:\HoudiniACProjects\Cinematic')
batch=json.loads((C/'batch_index_initial_100.json').read_text(encoding='utf-8-sig'))['samples']
final=json.loads((D/'data/works.json').read_text(encoding='utf8'))
first={'001':('001_TheLastTide/render/tide_v001.png','The Last Tide'),'002':('002_CathedralOfFoldingLight/render/folding_v002_preview.png','Cathedral of Folding Light'),'003':('003_TheBreathingFault/render/breathing_fault_v003_preview.png','The Breathing Fault'),'004':('004_TheShapeOfAWhisper/render/chaos_v001.png','The Shape of a Whisper')}
def e(s):return html.escape(str(s),quote=True)
cards=[];compare=[];data=[]
for r in final:
 i=r['id']; s=batch.get(i); f=Path(s['preview']) if s else C/first[i][0]; title=s['title'] if s else first[i][1]
 assert f.is_file()
 im=Image.open(f).convert('RGB'); im.thumbnail((680,680),Image.Resampling.LANCZOS); im.save(A/i/'initial.webp','WEBP',quality=80,method=5)
 w,h=im.size; im.thumbnail((480,480),Image.Resampling.LANCZOS); im.save(A/i/'initial-thumb.webp','WEBP',quality=75,method=5)
 ww,hh=im.size
 img=f'<img src="../assets/works/{i}/initial-thumb.webp" alt="{e(title)} 初稿" width="{ww}" height="{hh}" loading="lazy" decoding="async">'
 search=e(i+' '+title+' '+r['title']+' '+r['category'])
 cards.append(f'<article class="work" data-search="{search}" data-group="{e(r["category"])}"><a href="../works/{i}/">{img}<div class="caption"><span class="num">{i}</span><h3>{e(title)}</h3><small>初期プレビュー</small></div></a></article>')
 compare.append(f'<article class="compare-card" data-search="{search}" data-group="{e(r["category"])}"><h3><a href="../works/{i}/">{i}　{e(r["title"])}</a></h3><div class="triplet pair"><figure><a href="../assets/works/{i}/initial.webp">{img}</a><figcaption>初稿 · {e(title)}</figcaption></figure><figure><a href="../works/{i}/"><img loading="lazy" decoding="async" src="../assets/works/{i}/thumb.webp" alt="{e(r["title"])} 最終版"></a><figcaption>最終 · {e(r["title"])}</figcaption></figure></div></article>')
 data.append({'id':i,'initial_title':title,'initial_image_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'initial_source_filename':f.name,'source_basis':'11/11 初期96作品バッチ記録' if s else '11/11 個別制作の現存最古画像','final_title':r['title']})
 detail=D/'works'/i/'index.html'; txt=detail.read_text(encoding='utf8')
 marker='<section><h2>Mantra → Solaris</h2>'
 block=f'<section><h2>初稿から最終版へ</h2><div class="triplet pair"><figure><a href="../../assets/works/{i}/initial.webp"><img loading="lazy" src="../../assets/works/{i}/initial.webp" width="{w}" height="{h}" alt="{e(title)} 初稿"></a><figcaption>初稿 · {e(title)}</figcaption></figure><figure><img loading="lazy" src="../../assets/works/{i}/final.webp" alt="{e(r["title"])} 最終"><figcaption>最終 · {e(r["title"])}</figcaption></figure></div></section>'
 if '初稿から最終版へ' not in txt:detail.write_text(txt.replace(marker,block+marker),encoding='utf8')
with (D/'data/initial-images.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
base=(D/'gallery/index.html').read_text(encoding='utf8')
s=B(base,'html.parser'); filters=str(s.select_one('.filters'))
head,tail=base.split('<main>',1); _,tail=tail.split('</main>',1)
for route,title,body in [('initial','初稿100作品','<p class="eyebrow">FIRST DRAFT / 2026-11-11</p><h1>初稿100作品</h1><p class="lead">最初の制作段階を振り返る。005〜100は11月11日の初期バッチに記録された画像、001〜004は同日の個別制作で現存する最古の画像です。</p>'+filters+'<div class="grid">'+''.join(cards)+'</div>'),('evolution','初稿と最終の比較','<p class="eyebrow">EVOLUTION / FIRST TO FINAL</p><h1>初稿と最終の比較</h1><p class="lead">同じ作品番号の初期案と最終Solaris版。題材を変更した作品は名称も併記しています。画質、解像度、作り込みが異なるため、レンダラー単独の性能比較ではありません。</p>'+filters+''.join(compare))]:
 d=D/route;d.mkdir(exist_ok=True);(d/'index.html').write_text(head.replace('<title>最終作品一覧','<title>'+title)+'<main>'+body+'</main>'+tail,encoding='utf8')
for f in D.rglob('*.html'):
 txt=f.read_text(encoding='utf8'); depth=len(f.relative_to(D).parts)-1; prefix='../'*depth or './'; marker=f'<a href="{prefix}gallery/">最終作品</a>'
 if f'<a href="{prefix}initial/">初稿</a>' not in txt:txt=txt.replace(marker,marker+f'<a href="{prefix}initial/">初稿</a><a href="{prefix}evolution/">初稿→最終</a>')
 if f==D/'index.html' and '制作初期の100点' not in txt:txt=txt.replace('<div class="routes">','<div class="routes"><a href="initial/"><span class="eyebrow">ARCHIVE / FIRST DRAFT</span><h3>初稿100作品</h3><p>制作初期の100点。</p><b>開く →</b></a><a href="evolution/"><span class="eyebrow">EVOLUTION / BEFORE AFTER</span><h3>初稿と最終</h3><p>100作品の変化を隣り合わせで。</p><b>開く →</b></a>')
 f.write_text(txt,encoding='utf8')
css=D/'assets/style.css';t=css.read_text(encoding='utf-8-sig')
if '.triplet.pair' not in t:css.write_text(t+'\n.triplet.pair{grid-template-columns:repeat(2,minmax(0,1fr))}\n',encoding='utf8')
print('Initial images',len(data))
