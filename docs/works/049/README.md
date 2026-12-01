# 049 Comet Shepherd Array

![最終作品](../../assets/works/049/final.webp)

## 制作の狙い
彗星に見立てた岩塊と誘導装置を、光の軌跡で結び付ける。

- 技術・観察点: 彗星状の岩塊を5機の装置で囲み、青い誘導軌跡をつないだ。
- この作例から学ぶこと: 並ぶ装置と対象の位置関係だけで、誘導や追跡を思わせる構図をつくれるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Comet Shepherd Array。最終: Comet Shepherd Array。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 隕石から伸びる先端の立方体の意味が不明

### 最終のルック判断（AIレビュー記録）
88% mean, slight darker star background but asteroid surface, decorative tiny objects and dust remain legible; clear blue/gold highlights and improved contrast. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 0.88（最終／Mantra原版）。最終レンダー実測 12.58 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **372**。Manager 9 / Object 26 / Sop 312 / Driver 4 / Vop 18 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET | 265 | color×81, material×81, sphere×71, xform×6, box×5 |
| /obj/COMET_STUDY | 16 | add×2, color×2, material×2, normal×2, xform×2 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW049_COMETWAKE01_CAM | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/REVIEW049_COMETWAKE01_HERO | 2 | file×1, python×1 |
| /obj/COMET_TITANIUM_CAPSULE | 2 | stash×1, normal×1 |
| /obj/COMET_BRASS_FIELD_DISH | 2 | stash×1, normal×1 |
| /obj/COMET_SAPPHIRE_LENS | 2 | stash×1, normal×1 |
| /obj/REVIEW049_COMETWAKE01_STARS0 | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_STARS1 | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_STARS2 | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST0 | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST1 | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST2 | 1 | python×1 |
| /obj/COMET_EXACT_ASTEROID_AND_TETHERS | 1 | stash×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 84 | 材質割当 |
| color | 83 | 色属性の設定 |
| sphere | 72 | 球状形状 |
| add | 13 | 点・線の生成／接続 |
| xform | 10 | 配置・回転・スケールの調整 |
| python | 7 | Pythonによるカスタム処理 |
| normal | 6 | 法線の調整 |
| box | 5 | 基礎プリミティブ |
| polybevel::3.0 | 5 | エッジを面取りし反射の輪郭を作る |
| polywire | 5 | ノードのパラメータ・接続先を確認 |
| merge | 5 | 複数の構造を合成 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| stash | 4 | ノードのパラメータ・接続先を確認 |
| file | 3 | 外部ジオメトリを読み込む |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| blast | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/BOX_0067` → `/obj/ASSET/BOX_0067_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 23件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。
配布コピーのUSDステージ検査: PASS（114 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- D_final_F1.geo (3,013,661 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
