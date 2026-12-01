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
| /obj/REVIEW051_LUMINOUSECHO03_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/REVIEW051_LUMINOUSECHO03_ART（取込対象） | 2 | file×1, python×1 |
| /obj/REVIEW051_LUMINOUSECHO03_FLOOR（取込対象） | 1 | python×1 |
| /obj/REVIEW051_LUMINOUSECHO03_SCENIC_STORM（取込対象） | 1 | python×1 |
| /obj/LAUNCH051（履歴等） | 463 | material×225, box×157, tube×39, torus×27, merge×4 |
| /obj/ASSET（履歴等） | 199 | color×44, material×44, xform×44, torus×26, box×17 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_M051（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/M051_TARGET（履歴等） | 2 | control×1, add×1 |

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
- `(入力なし)` → `/obj/REVIEW051_LUMINOUSECHO03_ART/FROZEN_ARCHIVE_F1`（file）。外部ジオメトリを読み込む。
- `/obj/REVIEW051_LUMINOUSECHO03_ART/FROZEN_ARCHIVE_F1` → `/obj/REVIEW051_LUMINOUSECHO03_ART/PRESERVE_AUTHORED_HERO`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/REVIEW051_LUMINOUSECHO03_ART /obj/REVIEW051_LUMINOUSECHO03_FLOOR /obj/REVIEW051_LUMINOUSECHO03_SCENIC_STORM /obj/REVIEW051_LUMINOUSECHO03_L1 /obj/REVIEW051_LUMINOUSECHO03_L2 /obj/REVIEW051_LUMINOUSECHO03_L3 /obj/REVIEW051_LUMINOUSECHO03_CAM`
- Force Objects: `/obj/REVIEW051_LUMINOUSECHO03_ART /obj/REVIEW051_LUMINOUSECHO03_FLOOR /obj/REVIEW051_LUMINOUSECHO03_SCENIC_STORM /obj/REVIEW051_LUMINOUSECHO03_L1 /obj/REVIEW051_LUMINOUSECHO03_L2 /obj/REVIEW051_LUMINOUSECHO03_L3 /obj/REVIEW051_LUMINOUSECHO03_CAM`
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
- `/mat/M051_REGOLITH`（principledshader::2.0）
- `/mat/M051_DARK`（principledshader::2.0）
- `/mat/M051_STEEL`（principledshader::2.0）
- `/mat/M051_CERAMIC`（principledshader::2.0）
- `/mat/M051_COPPER`（principledshader::2.0）
- `/mat/M051_ORANGE`（principledshader::2.0）
- `/mat/M051_AMBER`（principledshader::2.0）
- `/mat/M051_CYAN`（principledshader::2.0）
- `/mat/REVIEW051_LUMINOUSECHO03_FLOOR_MATERIAL`（principledshader::2.0）
- `/mat/REVIEW051_LUMINOUSECHO03_STORM_CORE`（principledshader::2.0）
- `/mat/REVIEW051_LUMINOUSECHO03_STORM_HALO`（principledshader::2.0）
- `/mat/REVIEW051_LUMINOUSECHO03_STORM_FORK`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 37。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001539、平均表示輝度比 0.999976。
配布コピーのUSDステージ検査: PASS（94 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- out_mass_driver_baseF37.geo (11,361,155 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
