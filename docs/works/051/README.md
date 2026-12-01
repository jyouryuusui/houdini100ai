# 051 Lunar Mass Driver

![最終作品](../../assets/works/051/final.webp)

## 制作の狙い
発射リングとレールの連なりで、発射体の進行方向を見せる。

- 技術・観察点: 13連の発射リング、2本のレール、発射体を持つ月面マスドライバーを制作した。
- この作例から学ぶこと: 長い発射経路を視線の軸にしたとき、月面構造物の距離と進行方向が伝わるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Lunar Mass Driver。最終: Lunar Mass Driver。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- カメラワーク改善と雷のラインエフェクト
- 電気はマスドライバーの中を通る

### 最終のルック判断（AIレビュー記録）
Overall brightness restored, abstract sculpture silhouette and ground gradient visible; soft highlights retain depth. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 1.05（最終／Mantra原版）。最終レンダー実測 8.81 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **743**。Manager 9 / Object 20 / Sop 687 / Driver 3 / Vop 21 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/LAUNCH051 | 463 | material×225, box×157, tube×39, torus×27, merge×4 |
| /obj/ASSET | 199 | color×44, material×44, xform×44, torus×26, box×17 |
| /obj/CAM_HERO | 3 | add×1, file×1, xform×1 |
| /obj/CAM_M051 | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW051_LUMINOUSECHO03_CAM | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET | 2 | control×1, add×1 |
| /obj/KEY_TARGET | 2 | control×1, add×1 |
| /obj/FILL_TARGET | 2 | control×1, add×1 |
| /obj/RIM_TARGET | 2 | control×1, add×1 |
| /obj/M051_TARGET | 2 | control×1, add×1 |
| /obj/REVIEW051_LUMINOUSECHO03_ART | 2 | file×1, python×1 |
| /obj/REVIEW051_LUMINOUSECHO03_FLOOR | 1 | python×1 |
| /obj/REVIEW051_LUMINOUSECHO03_SCENIC_STORM | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 270 | 材質割当 |
| box | 174 | 基礎プリミティブ |
| torus | 53 | 環状形状 |
| xform | 48 | 配置・回転・スケールの調整 |
| color | 44 | 色属性の設定 |
| tube | 39 | 円筒・管状形状 |
| polybevel::3.0 | 17 | エッジを面取りし反射の輪郭を作る |
| add | 10 | 点・線の生成／接続 |
| merge | 7 | 複数の構造を合成 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| file | 4 | 外部ジオメトリを読み込む |
| python | 3 | Pythonによるカスタム処理 |
| sphere | 2 | 球状形状 |
| attribexpression | 2 | ノードのパラメータ・接続先を確認 |
| grid | 1 | 平面・格子 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASSET/BOX_0004` → `/obj/ASSET/BOX_0004_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 37。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。公開用コピーを独立環境で再レンダーした保証はありません。
配布コピーのUSDステージ検査: PASS（94 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- out_mass_driver_baseF37.geo (11,361,155 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
