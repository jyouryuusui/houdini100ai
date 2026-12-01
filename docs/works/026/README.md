# 026 Nautilus Nursery

![最終作品](../../assets/works/026/final.webp)

## 制作の狙い
対数らせんの殻を、支持台のある観察展示として配置する。

- 技術・観察点: 対数螺旋の殻を6個制作し、支持体とともに展示した。殻は管状の曲線表現である。
- この作例から学ぶこと: オウムガイに着想した巻き形状で、繰り返しと成長方向を一緒に読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Nautilus Nursery。最終: Nautilus Nursery。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Shell and architecture brighter, warm wood and floor detail increased; exact resolution.

表示輝度比 1.26（最終／Mantra原版）。最終レンダー実測 29.78 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **59**。Manager 9 / Object 11 / Sop 26 / Driver 2 / Vop 8 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CONSERVATORY（取込対象） | 6 | attribwrangle×2, attribcast×1, polybevel::3.0×1, normal×1, null×1 |
| /obj/SHELL_DISPLAY（取込対象） | 5 | attribwrangle×2, object_merge×1, normal×1, null×1 |
| /obj/CHAMBER_PARTITIONS（取込対象） | 5 | attribwrangle×2, attribcast×1, normal×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/SHELL_CORE（履歴等） | 4 | attribwrangle×2, attribcast×1, null×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/STUDY_GROUND（履歴等） | 1 | box×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| attribwrangle | 8 | VEXによる属性・形状処理 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| attribcast | 3 | ノードのパラメータ・接続先を確認 |
| normal | 3 | 法線の調整 |
| add | 2 | 点・線の生成／接続 |
| control | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| box | 1 | 基礎プリミティブ |
| file | 1 | 外部ジオメトリを読み込む |
| xform | 1 | 配置・回転・スケールの調整 |
| polybevel::3.0 | 1 | エッジを面取りし反射の輪郭を作る |

### 形状の工夫を確認できる実際の接続例
- `/obj/CHAMBER_PARTITIONS/P64` → `/obj/CHAMBER_PARTITIONS/BUILD_SEPTA`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CHAMBER_PARTITIONS/BUILD_SEPTA` → `/obj/CHAMBER_PARTITIONS/NORMALS`（normal）。法線の調整。
- `/obj/CONSERVATORY/BUILD` → `/obj/CONSERVATORY/EDGE_LIGHT`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/SHELL_DISPLAY /obj/CHAMBER_PARTITIONS /obj/CONSERVATORY /obj/SKY_FILL /obj/COAST_KEY /obj/WATER_FILL /obj/WINDOW_RIM /obj/CAM_HERO`
- Force Objects: `/obj/SHELL_DISPLAY /obj/CHAMBER_PARTITIONS /obj/CONSERVATORY /obj/SKY_FILL /obj/COAST_KEY /obj/WATER_FILL /obj/WINDOW_RIM /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/SHELL_OUTER`（principledshader::2.0）
- `/mat/SHELL_INNER`（principledshader::2.0）
- `/mat/CUT_MINERAL`（principledshader::2.0）
- `/mat/PALE_STONE`（principledshader::2.0）
- `/mat/LAMINATED_OAK`（principledshader::2.0）
- `/mat/ROOF_LINER`（principledshader::2.0）
- `/mat/CRADLE_BRONZE`（principledshader::2.0）
- `/mat/DARK_JOINERY`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001836、平均表示輝度比 0.999998。
配布コピーのUSDステージ検査: PASS（641 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- kloofendal_48d_partly_cloudy_1k.exr (1,535,232 bytes)
- HDRI: [Kloofendal 48d Partly Cloudy / Greg Zaal, Poly Haven](https://polyhaven.com/a/kloofendal_48d_partly_cloudy), [CC0](https://polyhaven.com/license)。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
