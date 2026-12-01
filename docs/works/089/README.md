# 089 Chromatic Interference

![最終作品](../../assets/works/089/final.webp)

## 制作の狙い
街路の地殻変動から色彩の抽象表現へ転換する。

- 技術・観察点: 色を分離した波形と夕暮れの背景。
- この作例から学ぶこと: 主役・題材を見直した後の表現を比較する。
- 根拠の範囲: 最終作品の題材とレビューに基づく編集上の解説

## 初稿から最終へ
初稿: The Tectonic Street。最終: Chromatic Interference。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

### 人間からの主な指示（制作記録の要約）
- テーマと表現意図不明、再設計か驚く抽象美術

### 最終のルック判断（AIレビュー記録）
Color-separated wave restored, clean silhouette, dusk backdrop.

表示輝度比 0.92（最終／Mantra原版）。最終レンダー実測 6.30 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **493**。Manager 9 / Object 27 / Sop 431 / Driver 3 / Vop 20 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET | 400 | color×81, material×81, xform×71, box×70, polybevel::3.0×42 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW089_CITYSLICE02_CAM | 3 | add×1, file×1, xform×1 |
| /obj/CAM_CHROMATIC_INTERFERENCE | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/REVIEW089_CITYSLICE02_HERO | 2 | object_merge×1, normal×1 |
| /obj/INTERFERENCE_LAPIS_TIDAL_LAMELLAE | 2 | stash×1, normal×1 |
| /obj/INTERFERENCE_GOLD_LAMELLAE | 2 | stash×1, normal×1 |
| /obj/REVIEW089_CITYSLICE02_ASPHALT | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_ARCHITECTURE | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_WINDOW | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_CURB | 1 | python×1 |
| /obj/REVIEW089_CITYSLICE02_FAULT | 1 | python×1 |
| /obj/INTERFERENCE_SPECTRAL_VOID | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 82 | 材質割当 |
| color | 81 | 色属性の設定 |
| xform | 74 | 配置・回転・スケールの調整 |
| box | 70 | 基礎プリミティブ |
| polybevel::3.0 | 42 | エッジを面取りし反射の輪郭を作る |
| attribwrangle | 28 | VEXによる属性・形状処理 |
| add | 18 | 点・線の生成／接続 |
| polywire | 10 | ノードのパラメータ・接続先を確認 |
| python | 5 | Pythonによるカスタム処理 |
| normal | 4 | 法線の調整 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 3 | 外部ジオメトリを読み込む |
| stash | 3 | ノードのパラメータ・接続先を確認 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/BOX_0002_EDGE` → `/obj/ASSET/ROAD_0002_SURFACES03`（attribwrangle）。VEXによる属性・形状処理。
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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 17件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
