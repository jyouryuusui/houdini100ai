from pathlib import Path
import argparse, json, csv, html, base64, io, hashlib, re, statistics
from PIL import Image
from bs4 import BeautifulSoup
P=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--source',type=Path,default=Path.home()/'Documents/HoudiniAC_Work/Solaris100_20261129')
parser.add_argument('--explainer',type=Path,default=Path.home()/'Documents/HoudiniAC_Work/minimum100_20261121/Houdini_100_Gallery_Explainer_20261125_v39.html')
a=parser.parse_args(); S=a.source; D=P/'docs'; A=D/'assets'; A.mkdir(parents=True,exist_ok=True)
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def esc(x):return html.escape(str(x),quote=True)
manifest=read(S/'accepted_solaris_v014.json')
sources={x['id']:x for x in read(S/'source_inventory.json')}
metrics={x['id']:x for x in rows(S/'migration_audit_20261130/scene_metrics.csv')}
bright={x['id']:x for x in rows(S/'direction_audit_20261130/brightness_all_100.csv')}
tools=rows(S/'agent_operations_audit_20261130/mcp_tool_frequency.csv')
gallery=BeautifulSoup((S/'Houdini_100_Solaris_Final_20261130.html').read_text(encoding='utf-8'),'html.parser')
exp=BeautifulSoup(a.explainer.read_text(encoding='utf-8'),'html.parser')
assert len(manifest)==100 and {x['id'] for x in manifest}=={f'{n:03}' for n in range(1,101)}
changed={
'006':('ヴォールト空間の主役を橋からパイプオルガンへ置き換え、建築と楽器の調和を見せる。','パイプの反復、金属の反射、既存の室内構成を活かす。'),
'007':('漆器の自然な曲面と不均一な金継ぎの線で、工芸品の美しさを表現する。','朱漆の光沢、金色の割れ目、柔らかな面反射のバランス。'),
'011':('壊れる主役を橋から花のようなガラス構造へ変更する。','破片のシルエットと色彩、背景との対比。'),
'019':('七宝風の蛾を工芸品として鑑賞できる形にする。','青いエナメル、金色の縁取り、紫の背景。'),
'024':('花ではなく月を思わせる漆器の扇を主役にする。','紙の襞、藍色の濃淡、金色の縁。'),
'041':('ギアの反復を離れ、バイオリンを主役にする。','木の色調と輪郭、彫刻的な陰影。'),
'048':('翡翠と琥珀を思わせる装飾的な飛翔モチーフを見せる。','繊細な翅の透かしと色の対比。'),
'052':('月・人工衛星の主題からハロウィンの夜へ転換する。','カボチャ、幽霊とランタン、温かい色の光。'),
'081':('シナプスの代わりに装飾品の響き合いを構成する。','翡翠風の反射、金色の細線、背景の細かな模様。'),
'086':('破壊される橋ではなくザクロの断面を主役にする。','ルビー色の粒と淡い果皮の対比、濡れた光沢。'),
'089':('街路の地殻変動から色彩の抽象表現へ転換する。','色を分離した波形と夕暮れの背景。'),
'095':('文字そのものを彫刻的に見せる。','金色の文字と石板色の背景グラデーション。'),
'099':('紙の層で構成した天体観測の世界を作る。','月・星・紙の階層と柔らかな拡散光。')}
groups=['空間・建築','地形・鉱物','有機・自然','布・構造','機械・宇宙','流体・水','数理・幾何','生命・パターン','破壊・抽象','光・錯視']
def group(i):
 n=int(i);return groups[min((n-1)//10,9)]
def compress(im,dest,size,q):
 im=im.convert('RGB'); im.thumbnail((size,size),Image.Resampling.LANCZOS); im.save(dest,'WEBP',quality=q,method=5);return im.size
def dataim(tag):return Image.open(io.BytesIO(base64.b64decode(tag['src'].split(',',1)[1])))
def fmt(v):return f'{float(v):.2f}' if v not in ('',None) else '—'
def write(path,title,body,depth=0):
 r='../'*depth or './'; path.parent.mkdir(parents=True,exist_ok=True)
 nav=''.join(f'<a href="{r}{u}">{t}</a>' for u,t in [('','ホーム'),('gallery/','最終作品'),('migration/','移行比較'),('intent/','制作の狙い'),('metrics/','計測'),('workflow/','AIと人間')])
 path.write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Houdini × AI 100</title><meta name="description" content="HoudiniとAIによる100作品の制作実験"><link rel="stylesheet" href="{r}assets/style.css"><script src="{r}assets/site.js" defer></script></head><body><header><a class="brand" href="{r}">H<span>×</span>AI <small>100 / 2026</small></a><nav>{nav}</nav></header><main>{body}</main><footer>Houdini Advent Calendar 2026 · 100作品制作実験 · 2026-11-30確定版<br>AIによる技術・画像レビュー。個別の人間による最終承認とは区別しています。</footer></body></html>',encoding='utf8')
def img(src,alt,w,h,lazy=True,cls=''):
 return f'<img class="{cls}" src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="{"lazy" if lazy else "eager"}" decoding="async">'
cards=[]; compares=[]; intents=[]; metadata=[]
for x in manifest:
 i=x['id']; title=x['title']; m=metrics[i]; b=bright[i]; src=sources[i]
 folder=A/'works'/i; folder.mkdir(parents=True,exist_ok=True)
 assert hashlib.sha256(Path(x['png']).read_bytes()).hexdigest()==x['png_sha256']
 original=Path(src['png']); art=gallery.select_one('#w'+i); figs=art.select('figure img')
 f=Image.open(x['png']); fs=compress(f,folder/'final.webp',1280,82); ts=compress(f,folder/'thumb.webp',480,75)
 os=compress(Image.open(original),folder/'mantra.webp',960,78)
 ps=compress(dataim(figs[1]),folder/'parity.webp',680,76)
 # Keep a small separate comparison preview, loaded only when that page is visited
 oms=compress(Image.open(original),folder/'mantra-thumb.webp',480,74)
 pss=compress(dataim(figs[1]),folder/'parity-thumb.webp',480,74)
 e=exp.select_one('#exp-'+i); title_old=e.find_parent('article').h2.get_text(' ',strip=True) if e else ''
 if i in changed:
  intent,tech=changed[i]; why='主役・題材を見直した後の表現を比較する。'; evidence='最終作品の題材とレビューに基づく編集上の解説'
 elif e and title in title_old:
  dd=e.select_one('dl').find_all('dd',recursive=False); intent=dd[0].get_text(' ',strip=True); tech=dd[1].find('p').get_text(' ',strip=True) if dd[1].find('p') else dd[1].get_text(' ',strip=True); why=dd[2].get_text(' ',strip=True).split('記録なし')[0].strip(); evidence='移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。'
 else: intent=f'{title} の最終構図・素材表現を比較する。';tech='Solaris / Karma XPU でのルック調整。';why='移行前後の視覚的な違いを確認する。';evidence='最終レビューから読み取れる観察点'
 label=group(i); search=esc(f'{i} {title} {label} {intent} {tech}')
 prefix=f'../assets/works/{i}/'
 card=f'<article class="work" data-search="{search}" data-group="{esc(label)}"><a href="../works/{i}/">{img(prefix+"thumb.webp",title,*ts)}<div class="caption"><span class="num">{i}</span><h3>{esc(title)}</h3><small>{label}</small></div></a></article>'
 cards.append(card)
 compares.append(f'<article class="compare-card" data-search="{search}" data-group="{esc(label)}"><h3><a href="../works/{i}/">{i}　{esc(title)}</a></h3><div class="triplet">'+''.join(f'<figure>{img(prefix+file,title+" "+cap,*sz)}<figcaption>{cap}</figcaption></figure>' for file,cap,sz in [('mantra-thumb.webp','Mantra 原版',oms),('parity-thumb.webp','Solaris 移行テスト',pss),('thumb.webp','Solaris 最終',ts)])+f'</div><p class="muted">最終 / 原版の表示輝度比 {fmt(b["final_display_ratio"])} · 最終レンダー {fmt(m["selected_render_seconds"])} 秒</p></article>')
 intents.append(f'<article class="intent-card" data-search="{search}" data-group="{esc(label)}"><a href="../works/{i}/">{img(prefix+"thumb.webp",title,*ts)}</a><div><span class="num">{i} / {label}</span><h3><a href="../works/{i}/">{esc(title)}</a></h3><p>{esc(intent)}</p><p class="muted">{esc(tech)}</p><small>{esc(evidence)}</small></div></article>')
 prev=f'../{int(i)-1:03}/' if int(i)>1 else '../../gallery/'; nxt=f'../{int(i)+1:03}/' if int(i)<100 else '../../gallery/'
 local=f'../../assets/works/{i}/'
 detail=f'<p class="eyebrow">{i} / 100 · {label}</p><h1>{esc(title)}</h1><div class="detail-hero">{img(local+"final.webp",title,*fs,False)}</div><div class="pager"><a href="{prev}">← 前の作品</a><a href="../../gallery/">全作品へ</a><a href="{nxt}">次の作品 →</a></div><section><h2>制作の狙い</h2><p class="lead">{esc(intent)}</p><h3>技術・観察点</h3><p>{esc(tech)}</p><h3>この作例から学ぶこと</h3><p>{esc(why)}</p><small>{esc(evidence)}。個別の作者動機は推定を含みます。</small></section><section><h2>Mantra → Solaris</h2><div class="triplet">'+''.join(f'<figure><a href="{local+file}">{img(local+file,title+" "+cap,*sz)}</a><figcaption>{cap}</figcaption></figure>' for file,cap,sz in [('mantra.webp','Mantra 原版',os),('parity.webp','移行テスト（低解像度）',ps),('final.webp','Solaris 最終',fs)])+f'</div><div class="stats"><div><strong>{fmt(m["selected_render_seconds"])}s</strong>最終レンダー時間</div><div><strong>{fmt(b["final_display_ratio"])}×</strong>表示輝度比</div><div><strong>{esc(x["resolution"][0])}×{esc(x["resolution"][1])}</strong>元の最終解像度</div></div><details><summary>AIレビュー原文（英語）</summary><p>{esc(x["visual_review"])}</p></details><small>表示輝度比 = 最終 / 原版の画像平均。1.0に近いほど平均の明るさが近い。品質スコアではありません。</small></section>'
 write(D/'works'/i/'index.html',title,detail,2)
 metadata.append({'id':i,'title':title,'category':label,'intent':intent,'technology':tech,'learning':why,'evidence':evidence,'parity_stage_seconds':m['parity_stage_seconds'],'parity_render_seconds':m['parity_render_seconds'],'parity_stage_plus_render_seconds':m['parity_stage_plus_render_seconds'],'selected_render_seconds':m['selected_render_seconds'],'lookdev_success_records':m['lookdev_success_records'],'full_candidate_success_records':m['full_candidate_success_records'],'final_display_ratio':b['final_display_ratio'],'parity_display_ratio':b['parity_display_ratio']})
def filters():return '<div class="filters"><label>作品検索<input id="search" placeholder="番号・タイトル・技術"></label><label>分類<select id="category"><option value="">すべて</option>'+''.join(f'<option>{g}</option>' for g in groups)+'</select></label><span id="count" aria-live="polite">100作品</span></div>'
write(D/'gallery/index.html','最終作品一覧','<p class="eyebrow">EXHIBITION / 100</p><h1>最終作品一覧</h1><p class="lead">100の世界を巡る。サムネイルを選ぶと制作意図と移行比較が見られます。</p>'+filters()+'<div class="grid">'+''.join(cards)+'</div>',1)
write(D/'migration/index.html','MantraからSolarisへ','<p class="eyebrow">BEFORE / AFTER</p><h1>MantraからSolarisへ</h1><p class="lead">原版の造形を残し、USDベースのSolarisとKarma XPUへ。移行テストから個別ルック調整までの変化を観察できます。</p><div class="stats"><div><strong>100/100</strong>移行済み</div><div><strong>1.430 → 1.002</strong>表示輝度比中央値</div><div><strong>86</strong>原版に近づいた作品数</div></div><p>移行テストは最終版ではありません。輝度は表示画像の平均値で、ACES・露出・素材・光源の違いを含みます。原版と同程度の明るさを基準とし、品質優先の例外も残しました。</p>'+filters()+''.join(compares),1)
write(D/'intent/index.html','制作の狙い','<p class="eyebrow">ART DIRECTION</p><h1>制作の狙い・技術</h1><p class="lead">何を表現したいのか。何を観察すると学びになるか。制作記録と最終版の題材を区別しながら解説します。</p>'+filters()+''.join(intents),1)
data=D/'data';data.mkdir(exist_ok=True)
with (data/'scene-metrics.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(metadata[0]));w.writeheader();w.writerows(metadata)
(data/'works.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding='utf8')
with (data/'mcp-frequency.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(tools[0]));w.writeheader();w.writerows(tools)
trows=''.join(f'<tr><td><a href="../works/{x["id"]}/">{x["id"]} {esc(x["title"])}</a></td><td>{fmt(x["parity_stage_plus_render_seconds"])}</td><td>{fmt(x["selected_render_seconds"])}</td><td>{esc(x["lookdev_success_records"])}</td><td>{fmt(x["final_display_ratio"])}</td></tr>' for x in metadata)
rank=sorted(metadata,key=lambda x:float(x['selected_render_seconds']))
bars=''.join(f'<div class="bar-row"><a href="../works/{x["id"]}/">{x["id"]} {esc(x["title"])}</a><div class="bar"><i style="width:{float(x["selected_render_seconds"])/float(rank[-1]["selected_render_seconds"])*100:.1f}%"></i></div><b>{fmt(x["selected_render_seconds"])}s</b></div>' for x in rank[:5]+rank[-5:])
write(D/'metrics/index.html','計測と検証',f'<p class="eyebrow">RESEARCH / EVIDENCE</p><h1>計測と検証</h1><p class="lead">何に時間がかかったのか。成功記録と実経過時間を混同しないための計測です。</p><div class="stats"><div><strong>32h 02m</strong>初回成功から最終確定までの経過</div><div><strong>522</strong>成功レシート</div><div><strong>12.06s</strong>採用最終レンダー平均</div></div><section><h2>移行の計測</h2><p>100移行テスト、286ルック開発、136本番候補の成功レシートを集計。ステージ構築＋移行レンダーは99件が計測可能（平均4.86秒、中央値3.48秒）。013のステージ時間は欠測として扱い、ゼロ補完していません。最終レンダー100件の中央値9.02秒、最小3.83秒、最大63.67秒です。</p><p>成功記録の合計時間は並列実行・待機・再試行を含む全体時間ではなく、32時間は連続したAI処理時間でもありません。失敗件数の分母も保証できないため成功率は算出しません。</p><h3>最終レンダーの速い5作品・遅い5作品</h3>{bars}</section><section><h2>作品別データ</h2><p><a class="button" href="../data/scene-metrics.csv" download>作品別CSV</a> <a class="button" href="../data/works.json">JSON</a></p><div class="tablewrap"><table><thead><tr><th>作品</th><th>移行合計 (秒)</th><th>最終 (秒)</th><th>Lookdev成功記録</th><th>最終輝度比</th></tr></thead><tbody>{trows}</tbody></table></div><small>— は欠測。成功記録のみを抽出。静止画、解像度・シーン複雑性が異なり、レンダラー間の速度ベンチマークではありません。</small></section>',1)
toolrows=''.join(f'<tr><td>{esc(x["tool"])}</td><td>{esc(x["count"])}</td><td>{fmt(x["share_pct"])}%</td><td>{fmt(x["total_seconds"])}</td></tr>' for x in tools[:15])
write(D/'workflow/index.html','AIと人間の協業',f'<p class="eyebrow">PROCESS / LESSONS</p><h1>AIと人間の協業</h1><p class="lead">最初から完全な作品ができたわけではない。制作、観察、指示、修正、検証を繰り返した記録です。</p><div class="stats"><div><strong>14,937</strong>重複除去済み MCP計測呼び出し</div><div><strong>27</strong>CMDファイル</div><div><strong>59</strong>抽出した具体的指示</div></div><section><h2>AIの操作はどう変わったか</h2><p>初期はMCPによるノード構築・パラメータ設定・レンダーを反復。hythonはGUIを介さないHoudini実行、HIPの再読込検査、HOM・USDによるSolaris構築やレンダーに利用。CMDは実行環境・ログ・終了コードを再現可能にするラッパーとして利用しました。</p><p>Windows起動時の権限エラーと、Houdini内部で解像度自動設定時にパラメータ変更が拒否されたエラーは別の事象。後者は解像度モードをManualに変更して解消しています。</p><h3>主要MCP呼び出し</h3><div class="tablewrap"><table><thead><tr><th>ツール</th><th>回数</th><th>構成比</th><th>応答時間合計 (秒)</th></tr></thead><tbody>{toolrows}</tbody></table></div><p><a class="button" href="../data/mcp-frequency.csv" download>全ツール集計CSV</a></p><small>ログ重複を除去した計測可能な期間の記録。応答時間は並列処理を含み、純粋なGPU時間ではありません。</small></section><section><h2>ディレクションから得た知見</h2><p>38作品への59件の具体的指示を抽出。曖昧な「良くする」より「何を残す・何を変える・何を避ける」が判断に有効でした。</p><div class="lesson-grid">{"" .join(f'<a class="lesson" href="../works/{i}/"><img loading="lazy" src="../assets/works/{i}/thumb.webp" alt="{esc(t)}"><h3>{esc(t)}</h3><p>{esc(n)}</p></a>' for i,t,n in [("006","テーマの変更","背景を維持し、橋からオルガンへ。"),("033","構造の美しさ","単純なコピーでなく自然なアーチの連続へ。"),("053","質感の再定義","水のクラウンとして見えるかを繰り返し検討。"),("013","照明の復旧","暗さを単なる露出でなく光源とボリュームの問題として調査。")])}</div><p>画面での改善と構造・物理的な正確性は別の検証です。AIの採用判断を人間の承認や外部の独立評価とみなさないことが重要です。</p></section>',1)
hero_ids=['001','033','019','053','063','098']; heroes=''.join(f'<a href="works/{i}/"><img src="assets/works/{i}/thumb.webp" alt="{esc(next(x["title"] for x in manifest if x["id"]==i))}" loading="{"eager" if i=="001" else "lazy"}" decoding="async"></a>' for i in hero_ids)
write(D/'index.html','100の世界','<div class="hero"><div><p class="eyebrow">HOUDINI ADVENT CALENDAR 2026</p><h1>100の世界。<br><em>AIと、人間と。</em></h1><p class="lead">Houdini MCPを使い、AIが100作品を構築。人間のディレクションを受け、MantraからSolarisへ移行し、ルックを磨く制作実験。</p><a class="button primary" href="gallery/">100作品を巡る →</a></div><div class="hero-mosaic">'+heroes+'</div></div><div class="stats"><div><strong>100</strong>最終作品</div><div><strong>100/100</strong>Solaris移行</div><div><strong>14,937</strong>MCP計測呼び出し</div></div><section><h2>見る、比べる、学ぶ。</h2><div class="routes">'+''.join(f'<a href="{u}/"><span class="eyebrow">{k}</span><h3>{t}</h3><p>{n}</p><b>開く →</b></a>' for u,k,t,n in [('gallery','01 / EXHIBITION','最終作品一覧','100点の作品と各作品の詳細。'),('migration','02 / RENDERING','Mantra → Solaris','同じ作品の原版・移行テスト・最終版。'),('intent','03 / ART DIRECTION','制作の狙い','表現意図と技術、観察するポイント。'),('metrics','04 / RESEARCH','計測と検証','ログに基づく時間・輝度・作品別データ。'),('workflow','05 / PROCESS','AIと人間の協業','MCP、hython、CMDとディレクションの記録。')])+'</div></section><section><h2>実験の目的</h2><p class="lead">「ほぼ99%プロレベルの完成度で、残り1%を人間が調整する」という目標を設定。結果を作品と計測に分け、どこまでAIができ、どこで人間の判断が必要だったかを検証します。</p></section>')
(D/'.nojekyll').touch()
print('Built',len(manifest),'works; images',len(list(A.rglob('*.webp'))),'bytes',sum(x.stat().st_size for x in A.rglob('*.webp')))
