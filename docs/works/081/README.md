# 081 The Resonant Ornaments

![最終作品](../../assets/works/081/final.webp)

## 制作の狙い
シナプスの代わりに装飾品の響き合いを構成する。

- 技術・観察点: 翡翠風の反射、金色の細線、背景の細かな模様。
- この作例から学ぶこと: 主役・題材を見直した後の表現を比較する。
- 根拠の範囲: 最終作品の題材とレビューに基づく編集上の解説

## 初稿から最終へ
初稿: The Synaptic Crossing。最終: The Resonant Ornaments。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

### 人間からの主な指示（制作記録の要約）
- 緑の2球がシナプスに見えない

### 最終のルック判断（AIレビュー記録）
Fine original rear graphic pattern restored; gold threads and reflective jade ornaments read clearly.

表示輝度比 0.94（最終／Mantra原版）。最終レンダー実測 7.24 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **439**。Manager 9 / Object 31 / Sop 376 / Driver 5 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/AC081_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ORNAMENT_JADE_CURVED_PETALS（取込対象） | 2 | stash×1, normal×1 |
| /obj/ORNAMENT_ART_DECO_GOLD_RIMS（取込対象） | 2 | stash×1, normal×1 |
| /obj/ORNAMENT_AQUA_OPAL_CORES（取込対象） | 2 | stash×1, normal×1 |
| /obj/ORNAMENT_GOLDEN_RESONANCE_FILAMENTS（取込対象） | 2 | stash×1, normal×1 |
| /obj/AC081_FIELD（取込対象） | 1 | python×1 |
| /obj/AC081_REAR_SCENOGRAPHY（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 340 | color×90, material×90, sphere×47, xform×23, add×21 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_PAIR_FRONT（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_081_WINESIGNAL01（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_PAIR_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BG_081_WINESIGNAL01（履歴等） | 1 | python×1 |
| /obj/BG_081_WINESIGNAL02（履歴等） | 1 | python×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 91 | 材質割当 |
| color | 90 | 色属性の設定 |
| sphere | 48 | 球状形状 |
| add | 30 | 点・線の生成／接続 |
| xform | 27 | 配置・回転・スケールの調整 |
| polywire | 20 | ノードのパラメータ・接続先を確認 |
| box | 20 | 基礎プリミティブ |
| polybevel::3.0 | 20 | エッジを面取りし反射の輪郭を作る |
| normal | 5 | 法線の調整 |
| python | 5 | Pythonによるカスタム処理 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| file | 4 | 外部ジオメトリを読み込む |
| stash | 4 | HIP内に保存したジオメトリを再利用 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/AC081_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/ORNAMENT_AQUA_OPAL_CORES/MESH` → `/obj/ORNAMENT_AQUA_OPAL_CORES/ORNAMENT_CONTINUOUS_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/AC081_FIELD/GRADIENT_CARD`（python）。Pythonによるカスタム処理。
- `(入力なし)` → `/obj/ORNAMENT_AQUA_OPAL_CORES/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/ORNAMENT_JADE_CURVED_PETALS /obj/ORNAMENT_ART_DECO_GOLD_RIMS /obj/ORNAMENT_AQUA_OPAL_CORES /obj/ORNAMENT_GOLDEN_RESONANCE_FILAMENTS /obj/AC081_FIELD /obj/AC081_REAR_SCENOGRAPHY /obj/AC081_KEY /obj/AC081_FILL /obj/AC081_RIM /obj/AC081_CAM`
- Force Objects: `/obj/ORNAMENT_JADE_CURVED_PETALS /obj/ORNAMENT_ART_DECO_GOLD_RIMS /obj/ORNAMENT_AQUA_OPAL_CORES /obj/ORNAMENT_GOLDEN_RESONANCE_FILAMENTS /obj/AC081_FIELD /obj/AC081_REAR_SCENOGRAPHY /obj/AC081_KEY /obj/AC081_FILL /obj/AC081_RIM /obj/AC081_CAM`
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
- `/mat/WINE081_BACKDROP`（principledshader::2.0）
- `/mat/AC081_FIELD_MAT`（principledshader::2.0）
- `/mat/ORNAMENT_JADE_CURVED_PETALS_MATERIAL`（principledshader::2.0）
- `/mat/ORNAMENT_ART_DECO_GOLD_RIMS_MATERIAL`（principledshader::2.0）
- `/mat/ORNAMENT_AQUA_OPAL_CORES_MATERIAL`（principledshader::2.0）
- `/mat/ORNAMENT_GOLDEN_RESONANCE_FILAMENTS_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 27件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000956、平均表示輝度比 0.999996。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
