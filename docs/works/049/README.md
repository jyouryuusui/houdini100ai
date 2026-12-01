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
| /obj/REVIEW049_COMETWAKE01_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/COMET_TITANIUM_CAPSULE（取込対象） | 2 | stash×1, normal×1 |
| /obj/COMET_BRASS_FIELD_DISH（取込対象） | 2 | stash×1, normal×1 |
| /obj/COMET_SAPPHIRE_LENS（取込対象） | 2 | stash×1, normal×1 |
| /obj/REVIEW049_COMETWAKE01_STARS0（取込対象） | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_STARS1（取込対象） | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_STARS2（取込対象） | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST0（取込対象） | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST1（取込対象） | 1 | python×1 |
| /obj/REVIEW049_COMETWAKE01_DUST2（取込対象） | 1 | python×1 |
| /obj/COMET_EXACT_ASTEROID_AND_TETHERS（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 265 | color×81, material×81, sphere×71, xform×6, box×5 |
| /obj/COMET_STUDY（履歴等） | 16 | add×2, color×2, material×2, normal×2, xform×2 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/REVIEW049_COMETWAKE01_HERO（履歴等） | 2 | file×1, python×1 |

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
| stash | 4 | HIP内に保存したジオメトリを再利用 |
| file | 3 | 外部ジオメトリを読み込む |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| blast | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/REVIEW049_COMETWAKE01_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/COMET_BRASS_FIELD_DISH/MESH` → `/obj/COMET_BRASS_FIELD_DISH/PROBE_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/REVIEW049_COMETWAKE01_DUST0/ART_DIRECTED_MESH`（python）。Pythonによるカスタム処理。
- `(入力なし)` → `/obj/COMET_BRASS_FIELD_DISH/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/COMET_EXACT_ASTEROID_AND_TETHERS /obj/COMET_TITANIUM_CAPSULE /obj/COMET_BRASS_FIELD_DISH /obj/COMET_SAPPHIRE_LENS /obj/REVIEW049_COMETWAKE01_STARS0 /obj/REVIEW049_COMETWAKE01_STARS1 /obj/REVIEW049_COMETWAKE01_STARS2 /obj/REVIEW049_COMETWAKE01_DUST0 /obj/REVIEW049_COMETWAKE01_DUST1 /obj/REVIEW049_COMETWAKE01_DUST2 /obj/BACKGROUND /obj/REVIEW049_COMETWAKE01_L0 /obj/REVIEW049_COMETWAKE01_L1 /obj/REVIEW049_COMETWAKE01_L2 /obj/REVIEW049_COMETWAKE01_CAM`
- Force Objects: `/obj/COMET_EXACT_ASTEROID_AND_TETHERS /obj/COMET_TITANIUM_CAPSULE /obj/COMET_BRASS_FIELD_DISH /obj/COMET_SAPPHIRE_LENS /obj/REVIEW049_COMETWAKE01_STARS0 /obj/REVIEW049_COMETWAKE01_STARS1 /obj/REVIEW049_COMETWAKE01_STARS2 /obj/REVIEW049_COMETWAKE01_DUST0 /obj/REVIEW049_COMETWAKE01_DUST1 /obj/REVIEW049_COMETWAKE01_DUST2 /obj/BACKGROUND /obj/REVIEW049_COMETWAKE01_L0 /obj/REVIEW049_COMETWAKE01_L1 /obj/REVIEW049_COMETWAKE01_L2 /obj/REVIEW049_COMETWAKE01_CAM`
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
- `/mat/REVIEW049_COMETWAKE01_STARS0`（principledshader::2.0）
- `/mat/REVIEW049_COMETWAKE01_STARS1`（principledshader::2.0）
- `/mat/REVIEW049_COMETWAKE01_STARS2`（principledshader::2.0）
- `/mat/REVIEW049_COMETWAKE01_DUST0`（principledshader::2.0）
- `/mat/REVIEW049_COMETWAKE01_DUST1`（principledshader::2.0）
- `/mat/REVIEW049_COMETWAKE01_DUST2`（principledshader::2.0）
- `/mat/COMET_TITANIUM_CAPSULE_MATERIAL`（principledshader::2.0）
- `/mat/COMET_BRASS_FIELD_DISH_MATERIAL`（principledshader::2.0）
- `/mat/COMET_SAPPHIRE_LENS_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 23件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000302、平均表示輝度比 1.000034。
配布コピーのUSDステージ検査: PASS（114 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- D_final_F1.geo (3,013,661 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
