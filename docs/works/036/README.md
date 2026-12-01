# 036 The Split Silk Canyon

![最終作品](../../assets/works/036/final.webp)

## 制作の狙い
左右の曲面の帯を離し、その間に谷のような通路をつくる。

- 技術・観察点: 左右7枚ずつの曲面帯で峡谷状の通路を制作。構図の切れをカメラ変更で修正した。
- この作例から学ぶこと: 二つに分かれる布の流れで、谷の奥行きと裂け目の形の両方を伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Split Silk Canyon。最終: The Split Silk Canyon。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 照明のメリハリ不足。印象的なLEDライン

### 最終のルック判断（AIレビュー記録）
Brighter than source with much clearer slim poles and blue reflection gradient, LEDs retain crisp contrast. Full-resolution output rechecked, source dimensions exact; no new geometry or framing artifacts.

表示輝度比 1.39（最終／Mantra原版）。最終レンダー実測 9.36 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **350**。Manager 9 / Object 18 / Sop 304 / Driver 3 / Vop 13 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/REVIEW036_SILKLEDCANYON04_ART（取込対象） | 4 | python×3, file×1 |
| /obj/REVIEW036_SILKLEDCANYON04_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ASSET（履歴等） | 228 | color×53, material×53, add×29, xform×25, box×24 |
| /obj/SILK_STUDY（履歴等） | 53 | xform×21, tube×12, box×8, merge×4, color×2 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_MOUNTS（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 56 | 材質割当 |
| color | 55 | 色属性の設定 |
| xform | 49 | 配置・回転・スケールの調整 |
| add | 36 | 点・線の生成／接続 |
| box | 32 | 基礎プリミティブ |
| polybevel::3.0 | 24 | エッジを面取りし反射の輪郭を作る |
| polywire | 14 | ノードのパラメータ・接続先を確認 |
| tube | 12 | 円筒・管状形状 |
| merge | 7 | 複数の構造を合成 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| file | 4 | 外部ジオメトリを読み込む |
| null | 3 | ノードのパラメータ・接続先を確認 |
| normal | 3 | 法線の調整 |
| python | 3 | Pythonによるカスタム処理 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/REVIEW036_SILKLEDCANYON04_ART/FROZEN_ARCHIVE_F1`（file）。外部ジオメトリを読み込む。
- `/obj/REVIEW036_SILKLEDCANYON04_ART/NEW_TERRACE_MATERIAL_ONLY` → `/obj/REVIEW036_SILKLEDCANYON04_ART/EXACT_TRIM_LED_LOOK`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/REVIEW036_SILKLEDCANYON04_ART /obj/REVIEW036_SILKLEDCANYON04_L1 /obj/REVIEW036_SILKLEDCANYON04_L2 /obj/REVIEW036_SILKLEDCANYON04_L3 /obj/REVIEW036_SILKLEDCANYON04_L4 /obj/REVIEW036_SILKLEDCANYON04_CAM`
- Force Objects: `/obj/REVIEW036_SILKLEDCANYON04_ART /obj/REVIEW036_SILKLEDCANYON04_L1 /obj/REVIEW036_SILKLEDCANYON04_L2 /obj/REVIEW036_SILKLEDCANYON04_L3 /obj/REVIEW036_SILKLEDCANYON04_L4 /obj/REVIEW036_SILKLEDCANYON04_CAM`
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
- `/mat/REVIEW036_SILKLEDCANYON04_FLOOR_MATERIAL`（principledshader::2.0）
- `/mat/REVIEW036_SILKLEDCANYON04_LED_ICE`（principledshader::2.0）
- `/mat/REVIEW036_SILKLEDCANYON04_LED_AMBER`（principledshader::2.0）
- `/mat/REVIEW036_SILKLEDCANYON04_LED_DIMICE`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001994、平均表示輝度比 1.000014。
配布コピーのUSDステージ検査: PASS（67 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- candidate_F1.geo (2,276,660 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
