# 065 The Gyroid Threshold

![最終作品](../../assets/works/065/final.webp)

## 制作の狙い
Gyroidの連続面と反復する穴を、建築空間のように見せる。

- 技術・観察点: Gyroidの陰関数を格子で標本化し、マーチング・テトラヘドラで三角形メッシュに変換。
- この作例から学ぶこと: 周期曲面の穴と連続面を、遠景のシルエットと近距離でどう読み分けられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Gyroid Threshold。最終: The Gyroid Threshold。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Architectural window and seam maintained; smoother white porcelain still shows distinct hollows/petal curves. Slightly less surface mottling than source but intentional material improvement, no geometry loss.

表示輝度比 0.85（最終／Mantra原版）。最終レンダー実測 8.34 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **191**。Manager 9 / Object 19 / Sop 148 / Driver 2 / Vop 10 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/AC065_CAM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/AC065_HERO（取込対象） | 2 | object_merge×1, normal×1 |
| /obj/AC065_FIELD（取込対象） | 1 | python×1 |
| /obj/AC065_WINDOW（取込対象） | 1 | python×1 |
| /obj/AC065_SEAM（取込対象） | 1 | python×1 |
| /obj/AC065_SIDE（取込対象） | 1 | python×1 |
| /obj/ASSET（履歴等） | 126 | color×25, material×25, xform×24, box×21, polybevel::3.0×21 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 26 | 材質割当 |
| xform | 26 | 配置・回転・スケールの調整 |
| color | 25 | 色属性の設定 |
| box | 21 | 基礎プリミティブ |
| polybevel::3.0 | 21 | エッジを面取りし反射の輪郭を作る |
| add | 8 | 点・線の生成／接続 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| python | 4 | Pythonによるカスタム処理 |
| merge | 3 | 複数の構造を合成 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| tube | 1 | 円筒・管状形状 |
| torus | 1 | 環状形状 |
| sphere | 1 | 球状形状 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/AC065_CAM/file1`（file）。外部ジオメトリを読み込む。
- `/obj/AC065_HERO/SOURCE_HERO_ONLY` → `/obj/AC065_HERO/HERO_NORMALS`（normal）。法線の調整。
- `(入力なし)` → `/obj/AC065_FIELD/GRADIENT_CARD`（python）。Pythonによるカスタム処理。

### Scene Importの実指定
- Objects: `/obj/AC065_HERO /obj/AC065_FIELD /obj/AC065_WINDOW /obj/AC065_SEAM /obj/AC065_SIDE /obj/AC065_KEY /obj/AC065_FILL /obj/AC065_RIM /obj/AC065_CAM`
- Force Objects: `/obj/AC065_HERO /obj/AC065_FIELD /obj/AC065_WINDOW /obj/AC065_SEAM /obj/AC065_SIDE /obj/AC065_KEY /obj/AC065_FILL /obj/AC065_RIM /obj/AC065_CAM`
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
- `/mat/AC065_FIELD_MAT`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000520、平均表示輝度比 1.000002。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
