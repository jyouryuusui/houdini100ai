# 055 The Vortex Engine

![最終作品](../../assets/works/055/final.webp)

## 制作の狙い
渦状水面の中心と巻き方を、らせんの発光線で見せる。

- 技術・観察点: 中央へ絞られる渦状水面と8本の螺旋ガイド光を制作した。流体ソルバーは使っていない。
- この作例から学ぶこと: 渦が巻き込む向きと中心の位置を、流線の形から読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Vortex Engine。最終: The Vortex Engine。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Fullres 105.5% source mean and 117% central mean. Actual off-camera reflectors produce visible cyan right-side band and a subtler front tonal band, spiral contours are clean, shape retained, no reflector edges visible. Original Mantra specular stripe is wider/brighter and darker teal body, so not exact parity; candidate brighter, more readable and coherent as an art-directed alternative. Reopen and exact full dimensions verified.

表示輝度比 1.06（最終／Mantra原版）。最終レンダー実測 9.06 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **113**。Manager 9 / Object 16 / Sop 72 / Driver 2 / Vop 10 / Lop 4。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/AC055_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/AC055_HERO（取込対象） | 2 | object_merge×1, normal×1 |
| /obj/AC055_FIELD（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 53 | color×12, material×12, add×10, polywire×8, xform×3 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| add | 16 | 点・線の生成／接続 |
| material | 13 | 材質割当 |
| color | 12 | 色属性の設定 |
| polywire | 8 | ノードのパラメータ・接続先を確認 |
| xform | 5 | 配置・回転・スケールの調整 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| python | 1 | Pythonによるカスタム処理 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/AC055_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/AC055_HERO/SOURCE_HERO_ONLY` → `/obj/AC055_HERO/HERO_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/AC055_FIELD/GRADIENT_CARD`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/AC055_HERO /obj/AC055_FIELD /obj/AC055_KEY /obj/AC055_FILL /obj/AC055_RIM /obj/AC055_CAM`
- Force Objects: `/obj/AC055_HERO /obj/AC055_FIELD /obj/AC055_KEY /obj/AC055_FILL /obj/AC055_RIM /obj/AC055_CAM`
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
- `/mat/AC055_FIELD_MAT`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/VORTEX_REFLECTION_STUDIO_V014 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/VORTEX_REFLECTION_STUDIO_V014 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 1。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000608、平均表示輝度比 1.000013。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
