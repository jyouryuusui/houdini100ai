# 006 The Vault of Resonance

![最終作品](../../assets/works/006/final.webp)

## 制作の狙い
ヴォールト空間の主役を橋からパイプオルガンへ置き換え、建築と楽器の調和を見せる。

- 技術・観察点: パイプの反復、金属の反射、既存の室内構成を活かす。
- この作例から学ぶこと: 主役・題材を見直した後の表現を比較する。
- 根拠の範囲: 最終作品の題材とレビューに基づく編集上の解説

## 初稿から最終へ
初稿: The Stone Crown Crossing。最終: The Vault of Resonance。作品番号で対応付けています。

題材変更があるため、同一形状のレンダラー比較ではありません。

### 人間からの主な指示（制作記録の要約）
- 竪壁が非接地、土台が立方体だけでディテール不足
- 石のアーチも美しくない。徹底的に作り直す
- 背景は良いが橋以外の主役へ変更

### 最終のルック判断（AIレビュー記録）
Chamber matches mean, warm organ relief and pipe specular detail, no compositional change.

表示輝度比 1.01（最終／Mantra原版）。最終レンダー実測 22.19 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **825**。Manager 9 / Object 25 / Sop 766 / Driver 3 / Vop 19 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/SPEC006_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/VAULT_ORGAN_BRONZE（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_DARKWOOD（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_GOLDWOOD（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_IVORY（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_MOUTH（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_PIPE（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_PIPERIM（取込対象） | 2 | stash×1, normal×1 |
| /obj/VAULT_ORGAN_WOOD（取込対象） | 2 | stash×1, normal×1 |
| /obj/SPEC006_PLATFORM（取込対象） | 1 | stash×1 |
| /obj/SPEC006_BG（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 730 | color×152, material×152, xform×151, box×117, polybevel::3.0×117 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SPEC006_HERO（履歴等） | 2 | stash×1, normal×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| xform | 153 | 配置・回転・スケールの調整 |
| material | 153 | 材質割当 |
| color | 152 | 色属性の設定 |
| box | 117 | 基礎プリミティブ |
| polybevel::3.0 | 117 | エッジを面取りし反射の輪郭を作る |
| tube | 33 | 円筒・管状形状 |
| stash | 11 | HIP内に保存したジオメトリを再利用 |
| normal | 10 | 法線の調整 |
| add | 8 | 点・線の生成／接続 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/SPEC006_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/VAULT_ORGAN_BRONZE/MESH` → `/obj/VAULT_ORGAN_BRONZE/SCULPTED_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/SPEC006_BG/SURFACE`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/VAULT_ORGAN_BRONZE /obj/VAULT_ORGAN_DARKWOOD /obj/VAULT_ORGAN_GOLDWOOD /obj/VAULT_ORGAN_IVORY /obj/VAULT_ORGAN_MOUTH /obj/VAULT_ORGAN_PIPE /obj/VAULT_ORGAN_PIPERIM /obj/VAULT_ORGAN_WOOD /obj/SPEC006_BG /obj/SPEC006_PLATFORM /obj/SPEC006_KEY /obj/SPEC006_FILL /obj/SPEC006_RIM /obj/SPEC006_CAM`
- Force Objects: `/obj/VAULT_ORGAN_BRONZE /obj/VAULT_ORGAN_DARKWOOD /obj/VAULT_ORGAN_GOLDWOOD /obj/VAULT_ORGAN_IVORY /obj/VAULT_ORGAN_MOUTH /obj/VAULT_ORGAN_PIPE /obj/VAULT_ORGAN_PIPERIM /obj/VAULT_ORGAN_WOOD /obj/SPEC006_BG /obj/SPEC006_PLATFORM /obj/SPEC006_KEY /obj/SPEC006_FILL /obj/SPEC006_RIM /obj/SPEC006_CAM`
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
- `/mat/SPEC006_GROUND`（principledshader::2.0）
- `/mat/SPEC006_BACKDROP`（principledshader::2.0）
- `/mat/VAULT_ORGAN_BRONZE_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_DARKWOOD_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_GOLDWOOD_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_IVORY_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_MOUTH_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_PIPE_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_PIPERIM_MATERIAL`（principledshader::2.0）
- `/mat/VAULT_ORGAN_WOOD_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 17件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002134、平均表示輝度比 0.999996。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
