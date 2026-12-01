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
| /obj/ASSET | 956 | material×232, color×231, xform×164, box×138, polybevel::3.0×86 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/CAM_REVEAL_V013 | 3 | add×1, file×1, xform×1 |
| /obj/CAM_FACETFIELD_098 | 3 | add×1, file×1, xform×1 |
| /obj/AC098_CAM | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/TARGET_REVEAL_V013 | 2 | control×1, add×1 |
| /obj/AC098_HERO | 2 | object_merge×1, normal×1 |
| /obj/AC098_PODIUM | 1 | stash×1 |
| /obj/AC098_FIELD | 1 | python×1 |
| /obj/PENROSE_VELVET_AQUA_FIELD | 1 | stash×1 |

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
| stash | 2 | ノードのパラメータ・接続先を確認 |
| polywire | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/MESH_0001` → `/obj/ASSET/GOLDEN_HINGE_MOTION`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/ASSET/BOX_0002` → `/obj/ASSET/BOX_0002_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 61。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 22件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
