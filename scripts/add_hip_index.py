from pathlib import Path
import json,html
from bs4 import BeautifulSoup as B
P=Path(__file__).resolve().parents[1];D=P/'docs'; idx=json.loads((D/'data/hip-index.json').read_text(encoding='utf8'))
base=(D/'gallery/index.html').read_text(encoding='utf8'); head,tail=base.split('<main>',1);_,tail=tail.split('</main>',1)
def esc(x):return html.escape(str(x),quote=True)
cards=[]
for r in idx:
 i=r['id']; mb=r['zip_bytes']/1048576 if r['zip_bytes'] else None
 button=f'<a class="button" href="{r.get("download_url","")}">ZIP {mb:.1f} MB</a>' if mb else '<small>検査中</small>'
 cards.append(f'<article class="intent-card" data-search="{esc(i+" "+r["title"])}" data-group="HIP"><a href="../works/{i}/"><img src="../assets/works/{i}/thumb.webp" alt="{esc(r["title"])}" loading="lazy" decoding="async"></a><div><span class="num">{i}</span><h3><a href="../works/{i}/">{esc(r["title"])}</a></h3><p class="muted">{r["node_count"]:,} nodes · {r["sop_count"]:,} SOP · {r["lop_count"]} LOP</p>{button} <a class="button" href="../works/{i}/README.md">Markdown</a> <a class="button" href="../works/{i}/nodes.json">JSON</a></div></article>')
ready=sum(x['package_status']=='ready' for x in idx)
body=f'<p class="eyebrow">DOWNLOAD / LEARNING MATERIAL</p><h1>HIP・技術解説</h1><p class="lead">100作品のHoudiniプロジェクトと制作記録。ZIPにはHIP・選択フレームの必要素材・Markdown・全ノード接続JSON・プレビュー画像を収録しています。</p><div class="stats"><div><strong>{ready}/100</strong>配布ZIP</div><div><strong>{sum(x["node_count"] for x in idx):,}</strong>抽出ノード</div><div><strong>22.0.466</strong>Houdini Indie</div></div><p>ZIPを展開してHIPを開きます。必要な参照は相対パスに修正、ノードの構成は保持しています。全アニメーションキャッシュは含めず、同一PCの別ディレクトリで全100件の採用フレームを再レンダー済みです。別PC・OS・GPUでの同一性は未検証です。ZIPはGitHub Releasesで配布します。ファイルのダウンロードは明示的に選択したときのみ発生します。</p><div class="filters"><label>作品検索<input id="search" placeholder="番号・タイトル"></label><label>分類<select id="category"><option value="">全作品</option></select></label><span id="count">100作品</span></div>'+''.join(cards)
route=D/'hip';route.mkdir(exist_ok=True);(route/'index.html').write_text(head.replace('<title>最終作品一覧','<title>HIP・技術解説')+'<main>'+body+'</main>'+tail,encoding='utf8')
for f in D.rglob('*.html'):
 t=f.read_text(encoding='utf8');depth=len(f.relative_to(D).parts)-1;prefix='../'*depth or './'
 marker=f'<a href="{prefix}intent/">制作の狙い</a>'
 if f'<a href="{prefix}hip/">HIP・解説</a>' not in t:t=t.replace(marker,marker+f'<a href="{prefix}hip/">HIP・解説</a>')
 if f==D/'index.html' and 'DOWNLOAD / LEARNING' not in t:t=t.replace('<div class="routes">','<div class="routes"><a href="hip/"><span class="eyebrow">DOWNLOAD / LEARNING</span><h3>HIP・技術解説</h3><p>ノード構成と制作の工夫を学ぶ100作品の配布ファイル。</p><b>開く →</b></a>')
 f.write_text(t,encoding='utf8')
css=D/'assets/style.css';t=css.read_text(encoding='utf-8-sig')
if '.nodegraph' not in t:css.write_text(t+'\n.nodegraph{overflow:auto;background:#0b0d11;padding:14px;border-radius:8px;font-size:13px;white-space:pre-wrap;overflow-wrap:anywhere}code{overflow-wrap:anywhere;color:#c2decf}li{margin-bottom:8px}\n',encoding='utf8')
print('HIP index',ready)
