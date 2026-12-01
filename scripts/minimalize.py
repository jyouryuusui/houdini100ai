from pathlib import Path
from bs4 import BeautifulSoup as B
import html,re
D=Path(__file__).resolve().parents[1]/'docs'
titles={'gallery':'最終作品一覧','initial':'初稿一覧','evolution':'初稿・最終版比較','migration':'Mantra・Solaris比較','intent':'制作意図・技術','hip':'HIP・ノード構成','metrics':'計測結果','workflow':'制作ログ・指示'}
intro={
'gallery':'2026年11月30日時点のSolaris版100作品。作品番号から詳細に移動できます。',
'initial':'2026年11月11日の初期画像100点。005〜100は初期バッチ記録、001〜004は個別制作の現存最古画像です。',
'evolution':'初期画像と最終Solaris版を作品番号で比較。題材、画質、解像度の変更を含みます。',
'migration':'移行直前のMantra原版、Solaris移行テスト、最終Solaris版の比較。初稿との比較ではありません。',
'intent':'制作記録に基づく各作品の設計意図、技術、検討事項。最終版で変更された題材は明記しています。',
'hip':'各作品のノード構成、制作記録、Markdownおよび接続JSON。HIP本体・必要素材は検証後にGitHub Releasesで配布します。',
'metrics':'ログに記録された時間、画像輝度比、作品別データ。計測の範囲と欠測を明記します。',
'workflow':'MCP呼び出し、hython、CMD、制作指示の記録と集計。'}
nav={'ホーム':'トップ','最終作品':'最終作品','初稿':'初稿','初稿→最終':'初稿・最終比較','移行比較':'Mantra・Solaris','制作の狙い':'制作意図','HIP・解説':'HIP・ノード','計測':'計測','AIと人間':'制作ログ'}
home=(D/'index.html');s=B(home.read_text(encoding='utf8'),'html.parser'); main=s.main
main.clear()
content='''<h1>HoudiniとAI：100作品</h1><p class="lead">2026年11月11日〜30日に制作した100作品の画像、制作記録、検証結果。Houdini MCP、Mantra、Solaris / Karma XPUを使用。</p><div class="home-links"><a href="gallery/">最終作品一覧 <span>100点</span></a><a href="initial/">初稿一覧 <span>100点</span></a><a href="evolution/">初稿・最終版比較 <span>100点</span></a><a href="direction/">制作過程・ディレクション <span>100点</span></a><a href="migration/">Mantra・Solaris比較 <span>100点</span></a><a href="intent/">制作意図・技術 <span>100点</span></a><a href="hip/">HIP・ノード構成 <span>100点</span></a><a href="metrics/">計測結果 <span>CSV・JSON</span></a><a href="workflow/">制作ログ・指示 <span>MCP・hython・CMD</span></a></div><section><h2>最終版（一部）</h2><div class="home-images">'''
meta=__import__('json').loads((D/'data/works.json').read_text(encoding='utf8'))
lookup={r['id']:r for r in meta}
hip_index=__import__('json').loads((D/'data/hip-index.json').read_text(encoding='utf8'))
if hip_index and all(r.get('package_status')=='ready' and r.get('download_url') for r in hip_index): intro['hip']='各作品のノード構成、制作記録、Markdownおよび接続JSON。HIP・必要素材はGitHub Releasesで個別配布しています。'
for i in ['001','019','033','053','063','098']:
 t=html.escape(lookup[i]['title']);content+=f'<a href="works/{i}/"><img loading="lazy" decoding="async" src="assets/works/{i}/thumb.webp" alt="{t}"><small>{i} {t}</small></a>'
content+='</div><p><a class="plain-link" href="gallery/">最終作品一覧（100点）</a></p></section><section><h2>制作・計測の概要</h2><div class="stats"><div><strong>100</strong>作品数</div><div><strong>100 / 100</strong>Solaris移行済み</div><div><strong>14,937</strong>計測対象MCP呼び出し</div></div><p>最初の制作目標は、AIが完成度を最大限高め、人間が最終調整を行うこと。公開画像はAIによる技術・画像レビューを経た採用版です。個別の人間による最終承認、第三者による品質認定とは区別しています。</p></section>'
main.append(B(content,'html.parser'));s.title.string='HoudiniとAI：100作品';home.write_text(str(s),encoding='utf8')
for p in D.rglob('*.html'):
 s=B(p.read_text(encoding='utf8'),'html.parser')
 brand=s.select_one('.brand')
 if brand:brand.clear();brand.append('HoudiniとAI')
 for a in s.select('header nav a'):
  if a.get_text(strip=True) in nav:a.string=nav[a.get_text(strip=True)]
 for el in s.select('.eyebrow'):
  if p.parent.parent==D/'works':el['class']=['work-id']
  else:el.decompose()
 route=p.parent.name
 if route in titles:
  s.h1.string=titles[route]
  s.title.string=titles[route]+' | HoudiniとAI'
  lead=s.select_one('p.lead')
  if lead:lead.string=intro[route]
 for h in s.select('h2,h3'):
  vals={'この作例から学ぶこと':'技術上の検討事項','HIPを開いて学ぶ':'HIP・ノード構成','初稿から最終版へ':'初稿・最終版比較','Mantra → Solaris':'Mantra・Solaris比較','AIの操作はどう変わったか':'ツール利用と実行方法','ディレクションから得た知見':'制作指示と修正例'}
  t=h.get_text(strip=True)
  if t in vals:h.string=vals[t]
 for foot in s.select('footer'):
  foot.clear();foot.append('Houdini Advent Calendar 2026 / 2026-11-30 採用版。AIによる技術・画像レビュー。')
 # Correct introductory and explanatory prose, without changing the work titles or source quotations.
 for para in s.select('main p'):
  txt=para.get_text(strip=True)
  if txt.startswith('何に時間がかかったのか。') or txt.startswith('最初から完全な作品ができたわけではない。'):para.decompose()
  elif txt.startswith('曖昧な「良くする」より'):para.string=txt.replace('曖昧な「良くする」より','一般的な改善指示より')
 p.write_text(str(s),encoding='utf8')
print('Minimal copy applied')
