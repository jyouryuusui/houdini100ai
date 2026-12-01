# 014 The Crystal Scar

![最終作品](../../assets/works/014/final.webp)

## 制作の狙い
裂け目、結晶群、足場で、岩場を観察できる場面をつくる。

- 技術・観察点: 裂け目を囲む結晶群を制作。高さ・傾きが異なる26本の結晶と観測用足場を配置した。
- この作例から学ぶこと: 割れ目と結晶のコントラストで、岩の静けさと割れる方向を一緒に伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Crystal Scar。最終: The Crystal Scar。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Brighter violet amethyst shape and material reflection, directional edges and rock scatter detail more readable; darkness retained in far negative space.

表示輝度比 1.47（最終／Mantra原版）。最終レンダー実測 22.87 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **131**。Manager 9 / Object 18 / Sop 94 / Driver 2 / Vop 5 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CRYSTALS（取込対象） | 31 | clip::2.0×20, xform×6, null×2, box×1, normal×1 |
| /obj/GEOLOGY（取込対象） | 22 | mountain::2.0×9, normal×5, box×4, merge×1, attribwrangle×1 |
| /obj/SCREE（取込対象） | 11 | attribrandomize×2, sphere×1, mountain::2.0×1, grid×1, scatter::2.0×1 |
| /obj/SECONDARY（取込対象） | 11 | attribrandomize×3, object_merge×2, grid×1, scatter::2.0×1, copytopoints::2.0×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ATMOSPHERE（取込対象） | 2 | volume×1, null×1 |
| /obj/ART_CONTROLS（履歴等） | 2 | control×1, add×1 |
| /obj/LOOK_AT（履歴等） | 2 | control×1, add×1 |
| /obj/SHAFT_AIM（履歴等） | 2 | control×1, add×1 |
| /obj/VIOLET_RIM_AIM（履歴等） | 2 | control×1, add×1 |
| /obj/SOFT_FRONT_AIM（履歴等） | 2 | control×1, add×1 |
| /obj/WHITE_EDGE_AIM（履歴等） | 2 | control×1, add×1 |
| /obj/BACK_WASH_AIM（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| clip::2.0 | 20 | ノードのパラメータ・接続先を確認 |
| mountain::2.0 | 10 | ノイズによる形状変形 |
| add | 8 | 点・線の生成／接続 |
| xform | 8 | 配置・回転・スケールの調整 |
| control | 7 | ノードのパラメータ・接続先を確認 |
| normal | 6 | 法線の調整 |
| null | 6 | ノードのパラメータ・接続先を確認 |
| box | 5 | 基礎プリミティブ |
| attribrandomize | 5 | ノードのパラメータ・接続先を確認 |
| object_merge | 3 | ノードのパラメータ・接続先を確認 |
| merge | 2 | 複数の構造を合成 |
| sphere | 2 | 球状形状 |
| grid | 2 | 平面・格子 |
| scatter::2.0 | 2 | 点の散布 |
| copytopoints::2.0 | 2 | 点属性を使った複製配置 |
| ray | 2 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |
| attribwrangle | 1 | VEXによる属性・形状処理 |
| material | 1 | 材質割当 |
| volume | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/GEOLOGY/ROCK_BANKS` → `/obj/GEOLOGY/MINERAL_BANDING`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/SCREE/SOURCE_MATERIAL, /obj/SCREE/SEAT_ON_ROCK` → `/obj/SCREE/TALUS_COPY`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CRYSTALS/TIP_TABLE` → `/obj/CRYSTALS/FACET_NORMALS`（normal）。法線の調整。
- `/obj/SCREE/TALUS_BED` → `/obj/SCREE/TALUS_POINTS`（scatter::2.0）。点の散布。

### Scene Importの実指定
- Objects: `/obj/CRYSTALS /obj/GEOLOGY /obj/SCREE /obj/SECONDARY /obj/ATMOSPHERE /obj/SHAFT /obj/VIOLET_RIM /obj/SOFT_FRONT /obj/WHITE_EDGE /obj/BACK_WASH /obj/CAM_HERO`
- Force Objects: `/obj/CRYSTALS /obj/GEOLOGY /obj/SCREE /obj/SECONDARY /obj/ATMOSPHERE /obj/SHAFT /obj/VIOLET_RIM /obj/SOFT_FRONT /obj/WHITE_EDGE /obj/BACK_WASH /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/mineral_glass`（principledshader::2.0）
- `/mat/clear_glass`（principledshader::2.0）
- `/mat/basalt`（principledshader::2.0）
- `/mat/scree_rock`（principledshader::2.0）
- `/mat/cavern_air`（pyroshader）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002247、平均表示輝度比 1.000015。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
