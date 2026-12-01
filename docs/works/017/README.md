# 017 Impact Glass Basin

![最終作品](../../assets/works/017/final.webp)

## 制作の狙い
放射状の割れ目と中央のガラス状の塊で、クレーターの中心を示す。

- 技術・観察点: クレーター、放射状の割れ目、外向きの結晶、中央のガラス状塊を制作した。
- この作例から学ぶこと: 衝撃の中心から縁まで、ガラス化した盆地の広がりをどこで感じられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Impact Glass Basin。最終: Impact Glass Basin。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Fullres v009 restores clear jade center and bright warm sand with good soft detail; no further work.

表示輝度比 1.10（最終／Mantra原版）。最終レンダー実測 13.11 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **413**。Manager 9 / Object 18 / Sop 366 / Driver 3 / Vop 14 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_017_OBSIDIAN04（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/OBSIDIAN017_BASIN04（取込対象） | 2 | stash×1, python×1 |
| /obj/ASSET（履歴等） | 207 | color×50, material×50, add×29, xform×21, box×20 |
| /obj/IMPACT017（履歴等） | 136 | normal×42, material×42, attribexpression×21, box×14, tube×8 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_I017（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/I017_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 93 | 材質割当 |
| color | 50 | 色属性の設定 |
| normal | 43 | 法線の調整 |
| add | 39 | 点・線の生成／接続 |
| box | 34 | 基礎プリミティブ |
| xform | 24 | 配置・回転・スケールの調整 |
| attribexpression | 21 | ノードのパラメータ・接続先を確認 |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| polywire | 10 | ノードのパラメータ・接続先を確認 |
| tube | 8 | 円筒・管状形状 |
| merge | 7 | 複数の構造を合成 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| sphere | 3 | 球状形状 |
| file | 3 | 外部ジオメトリを読み込む |
| stash | 1 | HIP内に保存したジオメトリを再利用 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_017_OBSIDIAN04/file1`（file）。外部ジオメトリを読み込む。
- `/obj/OBSIDIAN017_BASIN04/EXACT_WORLD_LOCAL` → `/obj/OBSIDIAN017_BASIN04/CRATER_AND_GLASS`（python）。Pythonによるカスタム処理。
- `(入力なし)` → `/obj/OBSIDIAN017_BASIN04/EXACT_WORLD_LOCAL`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/OBSIDIAN017_BASIN04 /obj/OBSIDIAN017_AQUA_BAR04 /obj/OBSIDIAN017_AMBER_SLICE04 /obj/OBSIDIAN017_DAY_FILL04 /obj/CAM_017_OBSIDIAN04`
- Force Objects: `/obj/OBSIDIAN017_BASIN04 /obj/OBSIDIAN017_AQUA_BAR04 /obj/OBSIDIAN017_AMBER_SLICE04 /obj/OBSIDIAN017_DAY_FILL04 /obj/CAM_017_OBSIDIAN04`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_CERAMIC`（principledshader::2.0）
- `/mat/BANK_ORGANIC`（principledshader::2.0）
- `/mat/BANK_WATER`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）
- `/mat/BANK_COLD`（principledshader::2.0）
- `/mat/BANK_SKY`（principledshader::2.0）
- `/mat/I017_STONE`（principledshader::2.0）
- `/mat/I017_GLASS`（principledshader::2.0）
- `/mat/I017_METAL`（principledshader::2.0）
- `/mat/I017_BOLT`（principledshader::2.0）
- `/mat/I017_DARK`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001964、平均表示輝度比 1.000003。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
