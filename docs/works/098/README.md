# 098 The Penrose Triangle Horizon

![最終作品](../../assets/works/098/final.webp)

## 制作の狙い
二種類のRobinson三角形で、黄金比の置換が生む模様を見せる。

- 技術・観察点: Robinson三角形を黄金比で4段階置換し、340枚のタイルを構成。
- この作例から学ぶこと: 二種類のRobinson三角形を黄金比で置換すると、並びにどんなまとまりが現れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Penrose Horizon。最終: The Penrose Triangle Horizon。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

### 人間からの主な指示（制作記録の要約）
- 砂漠色の地面をやめ、主役を引き立てる背景

### 最終のルック判断（AIレビュー記録）
F61 exact tessellation and gold seams preserved, brighter teal facets.

表示輝度比 0.99（最終／Mantra原版）。最終レンダー実測 12.89 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1044**。Manager 9 / Object 21 / Sop 985 / Driver 4 / Vop 22 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/AC098_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/AC098_HERO（取込対象） | 2 | object_merge×1, normal×1 |
| /obj/AC098_PODIUM（取込対象） | 1 | stash×1 |
| /obj/PENROSE_VELVET_AQUA_FIELD（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 956 | material×232, color×231, xform×164, box×138, polybevel::3.0×86 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_REVEAL_V013（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_FACETFIELD_098（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/TARGET_REVEAL_V013（履歴等） | 2 | control×1, add×1 |
| /obj/AC098_FIELD（履歴等） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 233 | 材質割当 |
| color | 231 | 色属性の設定 |
| xform | 168 | 配置・回転・スケールの調整 |
| box | 138 | 基礎プリミティブ |
| polybevel::3.0 | 86 | エッジを面取りし反射の輪郭を作る |
| sphere | 49 | 球状形状 |
| add | 29 | 点・線の生成／接続 |
| tube | 18 | 円筒・管状形状 |
| torus | 7 | 環状形状 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 4 | VEXによる属性・形状処理 |
| merge | 4 | 複数の構造を合成 |
| file | 4 | 外部ジオメトリを読み込む |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| stash | 2 | HIP内に保存したジオメトリを再利用 |
| polywire | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/AC098_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/AC098_HERO/EXACT_F61_TESSELLATION` → `/obj/AC098_HERO/HERO_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/AC098_PODIUM/CIRCULAR_POLISHED_PLINTH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/AC098_HERO /obj/AC098_PODIUM /obj/PENROSE_VELVET_AQUA_FIELD /obj/AC098_KEY /obj/AC098_FILL /obj/AC098_RIM /obj/AC098_CAM`
- Force Objects: `/obj/AC098_HERO /obj/AC098_PODIUM /obj/PENROSE_VELVET_AQUA_FIELD /obj/AC098_KEY /obj/AC098_FILL /obj/AC098_RIM /obj/AC098_CAM`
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
- `/mat/P4_GLOBAL`（global）
- `/mat/P4_WORLD`（transform）
- `/mat/P4_LIMESTONE_STRATA`（aanoise）
- `/mat/P4_LIMESTONE_COLORS`（mix）
- `/mat/P4_STONE_POROSITY`（bumpnoise）
- `/mat/P4_BRONZE_MICROGRAIN`（bumpnoise）
- `/mat/PEN_BRONZE`（principledshader::2.0）
- `/mat/PEN_PATINA`（principledshader::2.0）
- `/mat/AC098_SLATE`（principledshader::2.0）
- `/mat/AC098_DEEP`（principledshader::2.0）
- `/mat/AC098_TRIM`（principledshader::2.0）
- `/mat/AC098_FIELD_MAT`（principledshader::2.0）
- `/mat/PENROSE_VELVET_AQUA_FIELD_MATERIAL`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 61。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 22件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000696、平均表示輝度比 0.999992。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
