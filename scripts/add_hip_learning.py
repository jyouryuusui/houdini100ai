from pathlib import Path
import json,csv,html,hashlib,zipfile,collections,re,os,fnmatch
from bs4 import BeautifulSoup as B
P=Path(__file__).resolve().parents[1]; D=P/'docs'
S=Path.home()/'Documents/HoudiniAC_Work/Solaris100_20261129'; A=S/'public_hip_audit'
def load(f):return json.loads(f.read_text(encoding='utf-8-sig'))
def esc(s):return html.escape(str(s),quote=True)
def table_row(*cols):return '| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in cols)+' |'
def zip_has_preview(p):
 try:
  with zipfile.ZipFile(p) as z:return 'preview.webp' in z.namelist()
 except Exception:return False
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
release_tag=os.environ.get('HIP_RELEASE_TAG','')
publish=bool(release_tag)
release_base='https://github.com/jyouryuusui/houdini100ai/releases/download/'+release_tag
manifest={r['id']:r for r in load(S/'accepted_solaris_v014.json')}
works=load(D/'data/works.json')
feedback=collections.defaultdict(list)
with (S/'direction_audit_20261130/human_feedback_selected.csv').open(encoding='utf-8-sig') as f:
 for r in csv.DictReader(f):feedback[r['id']].append(r['feedback_summary'])
initial={r['id']:r for r in csv.DictReader((D/'data/initial-images.csv').open(encoding='utf-8-sig'))}
types={
'box':'基礎プリミティブ','sphere':'球状形状','grid':'平面・格子','tube':'円筒・管状形状','torus':'環状形状','curve':'曲線設計','line':'線分生成','add':'点・線の生成／接続','polybevel':'エッジを面取りし反射の輪郭を作る','polyextrude':'面から厚みや立体を形成','copyxform':'変換行列による反復配置','copytopoints':'点属性を使った複製配置','xform':'配置・回転・スケールの調整','merge':'複数の構造を合成','color':'色属性の設定','material':'材質割当','attribwrangle':'VEXによる属性・形状処理','attribvop':'VOPによる属性処理','pointwrangle':'VEXによる点属性処理','normal':'法線の調整','fuse':'近接点の結合','resample':'曲線のサンプル間隔調整','sweep':'断面を曲線に沿って生成','skin':'曲線間にサーフェスを形成','stash':'HIP内に保存したジオメトリを再利用','file':'外部ジオメトリを読み込む','filecache':'計算済みジオメトリのキャッシュ','mountain':'ノイズによる形状変形','scatter':'点の散布','remesh':'メッシュ密度・形状を整理','boolean':'形状の集合演算','vdbfrompolygons':'ポリゴンをVDB場に変換','convertvdb':'VDBとポリゴン間の変換','pyrosolver':'煙・炎のシミュレーション','vellumsolver':'布・変形体のシミュレーション','rbdsolver':'剛体のシミュレーション','python':'Pythonによるカスタム処理','sceneimport':'OBJシーンをUSDへ取り込む','pythonscript':'USDステージに個別のシェーディング・照明等を設定','karmarendersettings':'Karmaのレンダー条件','materiallibrary':'USD用マテリアルを構成','usd_rop':'USD書き出し','usdrender_rop':'USDレンダー','light':'照明','cam':'カメラ'}
def desc(t):return types.get(t.split('::')[0],'ノードのパラメータ・接続先を確認')
def count_desc(nodes):return collections.Counter(n['type'] for n in nodes)
def fmt(x):return f'{float(x):.2f}' if x not in ('',None) else '欠測'
downloads=A/'ready_zips';downloads.mkdir(exist_ok=True)
result=[]
for w in works:
 i=w['id']; mf=manifest[i]; rec=load(A/(i+'.json')); nodes=rec['nodes']; by={n['path']:n for n in nodes}; cats=collections.Counter(n['category'] for n in nodes)
 packpath=A/(i+'_package.json'); pack=load(packpath) if packpath.exists() else None
 ready=bool(pack and pack['status']=='READY')
 relocation=load(A/'relocation_results'/(i+'.json')) if (A/'relocation_results'/(i+'.json')).exists() else None
 verified=bool(relocation and relocation['status']=='PASS' and ready and relocation['hip_sha256']==pack['public_sha256'])
 assert not publish or verified,(i,'relocation not verified')
 stage_receipt=A/(i+'_stage.json'); stage_audit=load(stage_receipt) if stage_receipt.exists() else None
 imp=load(A/(i+'_imports.json')) if (A/(i+'_imports.json')).exists() else {}
 sel=imp.get('sceneimport',{}); tokens=(sel.get('objects','')+' '+sel.get('forceobjects','')).split(); excluded=sel.get('excludeobjects','').split()
 def included(path):return any(fnmatch.fnmatchcase(path,q) or fnmatch.fnmatchcase(path.rsplit('/',1)[-1],q) for q in tokens) and not any(fnmatch.fnmatchcase(path,q) or fnmatch.fnmatchcase(path.rsplit('/',1)[-1],q) for q in excluded)
 def owner(path):return '/'.join(path.split('/')[:3])
 if pack and ready:
  studio=A/'packages'/i; hip=studio/(i+'_solaris.hiplc');assert sha(hip)==pack['public_sha256']
 else: studio=None
 folder=D/'works'/i; md=folder/'README.md'; graph=folder/'nodes.json'; graph.write_text(json.dumps({'id':i,'source_sha256':rec['sha256'],'scope':'non-locked node hierarchy; historical and inactive nodes included','nodes':nodes},ensure_ascii=False,separators=(',',':')),encoding='utf8')
 sop=[n for n in nodes if n['category']=='Sop']; counts=count_desc(sop)
 groups=[]
 for o in nodes:
  if not o['path'].startswith('/obj/') or o['path'].count('/')!=2:continue
  n=[x for x in sop if x['path'].startswith(o['path']+'/')]
  if not n:continue
  c=count_desc(n); groups.append((o['path'],len(n),', '.join(f'{t}×{v}' for t,v in c.most_common(5))))
 groups.sort(key=lambda x:(not included(x[0]),-x[1]))
 stage=[n for n in nodes if n['category']=='Lop']
 # Actual connections, not inferred from the order listed in the file.
 stage_lines=[f'{", ".join(n["inputs"]) or "(入力なし)"} → {n["path"]} [{n["type"]}]' for n in stage]
 # Representative exact links: favor distinctive geometry/algorithm nodes, not repeated material/color.
 active_sop=[n for n in sop if included(owner(n['path']))] or sop
 preferred=[n for n in active_sop if n['type'].split('::')[0] in ('attribwrangle','pointwrangle','attribvop','file','filecache','copytopoints','copyxform','sweep','polybevel','polyextrude','scatter','boolean','fuse','resample','remesh','vdbfrompolygons','convertvdb','pyrosolver','vellumsolver','rbdsolver','normal','stash','python') and (n['inputs'] or n['type'].split('::')[0] in ('stash','python','file'))]
 examples=[];seen=set()
 for n in sorted(preferred,key=lambda n:(n['type'].split('::')[0] in ('polybevel','copyxform'),n['type'],n['path'])):
  t=n['type'].split('::')[0]
  if t in seen:continue
  seen.add(t);examples.append(n)
  if len(examples)>=10:break
 if not examples:examples=[n for n in active_sop if n['inputs']][:6]
 fb=feedback[i]; old=initial[i]['initial_title']
 lines=[f'# {i} {w["title"]}','','![最終作品](../../assets/works/'+i+'/final.webp)','','## 制作の狙い',w['intent'],'','- 技術・観察点: '+w['technology'],'- この作例から学ぶこと: '+w['learning'],'- 根拠の範囲: '+w['evidence'],'', '## 初稿から最終へ',f'初稿: {old}。最終: {w["title"]}。作品番号で対応付けています。','']
 if old!=w['title']:lines+=['題材変更があるため、同一形状のレンダラー比較ではありません。','']
 if fb:lines+=['### 人間からの主な指示（制作記録の要約）']+['- '+f for f in fb]+['']
 else:lines+=['個別の人間指示は抽出済み59件の範囲では確認されていません。','']
 lines+=['### 最終のルック判断（AIレビュー記録）',mf['visual_review'],'',f'表示輝度比 {fmt(w["final_display_ratio"])}（最終／Mantra原版）。最終レンダー実測 {fmt(w["selected_render_seconds"])} 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。','','## HIPの構成（Houdini 22.0.466で実読込）',f'抽出ノード数: **{len(nodes)}**。'+ ' / '.join(f'{k} {v}' for k,v in cats.items())+'。','ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。','', '### OBJ / SOP の主要サブネット',table_row('OBJ','SOP数','頻出ノードタイプ'),table_row('---','---:','---')]
 lines += [table_row(g[0]+('（取込対象）' if included(g[0]) else '（履歴等）'),g[1],g[2]) for g in groups] or [table_row('該当なし','0','—')]
 lines += ['', '### SOPノードタイプの内訳と役割',table_row('タイプ','個数','一般的な役割'),table_row('---','---:','---')]+[table_row(k,v,desc(k)) for k,v in counts.most_common(30)]
 lines+=['','### 形状の工夫を確認できる実際の接続例']
 for n in examples:lines+=['- `'+(', '.join(n['inputs'][:4]) or '(入力なし)')+'` → `'+n['path']+'`（'+n['type']+'）。'+desc(n['type'])+'。']
 if sel:lines+=['','### Scene Importの実指定','- Objects: `'+sel.get('objects','')+'`','- Force Objects: `'+sel.get('forceobjects','')+'`','- Exclude Objects: `'+sel.get('excludeobjects','')+'`','上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。']
 if imp.get('materials'):lines+=['','### マテリアルノード（OBJ側の記録）']+['- `'+m['path']+'`（'+m['type']+'）' for m in imp['materials']]
 lines+=['','上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。','','### Solaris / LOP の実接続','```text']+stage_lines+['```','', 'Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。','', '### 全ノード接続データ','[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。','','## ファイルの使い方',f'Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: {mf["frame"]}。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。']
 if ready:
  lines += [f'公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: {len(pack["changed"])}件。','元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。']
  if verified:lines += [f'移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） {relocation["display_mae"]:.6f}、平均表示輝度比 {relocation["display_mean_luminance_ratio"]:.6f}。']
  if stage_audit:
   lines += [f'配布コピーのUSDステージ検査: {stage_audit["status"]}（{stage_audit.get("prims",0)} prims、カメラ {len(stage_audit.get("cameras",[]))}）。画像の同一性検証ではありません。']
  if pack['assets']:
   lines+=['','同梱された参照素材（選択フレーム用）:']+['- '+x['name']+f' ({x["bytes"]:,} bytes)' for x in pack['assets']]
   if any('kloofendal_48d_partly_cloudy' in x['name'] for x in pack['assets']):lines+=['- HDRI: [Kloofendal 48d Partly Cloudy / Greg Zaal, Poly Haven](https://polyhaven.com/a/kloofendal_48d_partly_cloudy), [CC0](https://polyhaven.com/license)。']
  if pack['warnings']:lines+=['','注意:']+['- '+x for x in pack['warnings']]
  lines+=['','静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。']
 else:lines+=['公開用HIPの検査が未完了、または要確認の参照が残っています。配布は保留中です。']
 lines+=['', '## 検証の範囲','画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。']
 md.write_text('\n'.join(lines)+'\n',encoding='utf8')
 zipname=f'{i}_solaris_project.zip'; z=downloads/zipname
 if ready:
  if publish:
   assert verified and z.is_file() and zip_has_preview(z),(i,'Release package missing or unverified')
  elif verified or not z.exists() or not zip_has_preview(z):
   with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as zz:
    for f in studio.rglob('*'):
     if f.is_file():zz.write(f,arcname=f.relative_to(studio).as_posix())
    zz.writestr('README.md',md.read_text(encoding='utf8').replace('../../assets/works/'+i+'/final.webp','preview.webp'));zz.write(graph,'nodes.json');zz.write(D/'assets/works'/i/'final.webp','preview.webp');zz.write(P/'scripts/render_portable.py','render.py');zz.writestr('project.json',json.dumps({'id':i,'hip':i+'_solaris.hiplc','frame':mf['frame'],'method':'separate_layers' if i=='013' else 'flatten_husk','resolution':mf['resolution']},indent=2))
    if verified:zz.writestr('verification.json',json.dumps(relocation,indent=2))
    zz.writestr('render/README.txt','Render output directory.\n')
    zz.writestr('cache/README.txt','Cache output directory.\n')
   assert z.stat().st_size<100*1024*1024,(i,z.stat().st_size)
  link=f'<a class="button primary" href="{release_base}/{zipname}">HIP + 素材 ZIP ({z.stat().st_size/1048576:.1f} MB)</a>'
 else:link='<span class="muted">HIP配布準備中</span>'
 if not publish:link='<span class="muted">HIP ZIP: 移植性検証中</span>'
 # Link source markdown and machine-readable node inventory, and expose readable key nodes on site.
 block=f'<section id="hip-learning"><h2>HIPを開いて学ぶ</h2><p>{link} <a class="button" href="README.md" download>解説 Markdown</a> <a class="button" href="nodes.json" download>全ノード JSON</a></p><p class="muted">Houdini 22.0.466 / Indie (.hiplc)。採用フレーム {mf["frame"]}。ZIPはダウンロード時のみ転送されます。</p><div class="stats"><div><strong>{len(nodes):,}</strong>抽出ノード</div><div><strong>{len(sop):,}</strong>SOP</div><div><strong>{len(stage)}</strong>LOP</div></div><h3>主な形状ネットワーク</h3><div class="tablewrap"><table><thead><tr><th>OBJ</th><th>SOP数</th><th>主なノード</th></tr></thead><tbody>'+''.join(f'<tr><td>{esc(g[0])}</td><td>{g[1]}</td><td>{esc(g[2])}</td></tr>' for g in groups[:12])+'</tbody></table></div><h3>実際のノード接続例</h3><ul>'+''.join(f'<li><code>{esc(", ".join(n["inputs"][:3]) or "(入力なし)")}</code> → <code>{esc(n["path"])}</code>（{esc(n["type"])}）: {esc(desc(n["type"]))}</li>' for n in examples)+'</ul><h3>Solarisの構成</h3><pre class="nodegraph">'+esc('\n'.join(stage_lines))+'</pre>'
 if sel:block+='<h3>最終Solaris Scene Importの指定</h3><pre class="nodegraph">'+esc('Objects: '+sel.get('objects','')+'\nForce Objects: '+sel.get('forceobjects','')+'\nExclude: '+sel.get('excludeobjects',''))+'</pre><small>後続LOPの可視性調整もあり、取込対象がすべて画面に現れるとは限りません。</small>'
 if fb:block+='<h3>人間のディレクション</h3><ul>'+''.join('<li>'+esc(x)+'</li>' for x in fb)+'</ul>'
 block+='<small>抽出には非表示・履歴ノードを含みます。ロック済みHDA内部は除外。実際の形状処理はHIPで確認してください。同一PCの別ディレクトリで採用フレームの再レンダーを確認。別OS・GPUでの同一性は未検証。</small></section>'
 file=folder/'index.html'; t=file.read_text(encoding='utf8');t=re.sub(r'<section id="hip-learning">.*?</section>','',t,flags=re.S); t=t.replace('</main>',block+'</main>');file.write_text(t,encoding='utf8')
 result.append({'id':i,'title':w['title'],'node_count':len(nodes),'sop_count':len(sop),'lop_count':len(stage),'package_status':'ready' if ready and publish else 'pending','download_url':f'{release_base}/{zipname}' if ready and publish else None,'title_ja':w.get('title_ja'),'zip_bytes':z.stat().st_size if ready and publish else None,'zip_sha256':sha(z) if ready and publish else None,'public_hip_sha256':pack.get('public_sha256') if ready and publish else None,'assets':len(pack['assets']) if ready else None})
(D/'data/hip-index.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print('Markdown',len(result),'ready',sum(x['package_status']=='ready' for x in result),'zip bytes',sum(x['zip_bytes'] or 0 for x in result))
