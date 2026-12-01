# 018 Travertine Observatory

![最終作品](../../assets/works/018/final.webp)

## 制作の狙い
円形の段差と水縁で、石灰華の段丘を取り囲む観測空間をつくる。

- 技術・観察点: 11段の円形テラスと水縁、中央の観測装置を制作。石灰華の段丘を造形化した。
- この作例から学ぶこと: 石灰華の段差を、水のたまり方と建築の接地の両面から見ると何が分かるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Travertine Observatory。最終: Travertine Observatory。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Brighter, stronger stratified white limestone and turquoise pools; geometry and clarity maintained.

表示輝度比 1.02（最終／Mantra原版）。最終レンダー実測 36.22 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **120**。Manager 9 / Object 23 / Sop 74 / Driver 1 / Vop 10 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/DISTANT_RIDGES（取込対象） | 7 | attribwrangle×3, attribcast×1, normal×1, material×1, file×1 |
| /obj/VALLEY_FLOOR（取込対象） | 7 | attribwrangle×3, box×1, material×1, attribcast×1, normal×1 |
| /obj/POOLS（取込対象） | 6 | attribwrangle×3, object_merge×1, null×1, material×1 |
| /obj/LIMESTONE_TERRACES（取込対象） | 5 | attribwrangle×2, object_merge×1, normal×1, material×1 |
| /obj/OBSERVATION_PAVILION（取込対象） | 5 | attribwrangle×2, attribcast×1, object_merge×1, normal×1 |
| /obj/CAM_AERIAL（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/TERRACE_MODEL（履歴等） | 5 | attribwrangle×3, attribcast×1, null×1 |
| /obj/SKY_BACKDROP（履歴等） | 5 | attribwrangle×2, material×2, sphere×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_LOW（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_DETAIL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_WATER_DETAIL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_POOL（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/AERIAL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/LOW_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SUN_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/DETAIL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/WATER_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/POOL_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| attribwrangle | 18 | VEXによる属性・形状処理 |
| add | 14 | 点・線の生成／接続 |
| control | 8 | ノードのパラメータ・接続先を確認 |
| file | 7 | 外部ジオメトリを読み込む |
| material | 6 | 材質割当 |
| xform | 6 | 配置・回転・スケールの調整 |
| attribcast | 4 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| object_merge | 3 | ノードのパラメータ・接続先を確認 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| box | 1 | 基礎プリミティブ |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `/obj/DISTANT_RIDGES/RIDGE_FIELD` → `/obj/DISTANT_RIDGES/CLOSE_RIDGES`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_AERIAL/file1`（file）。外部ジオメトリを読み込む。
- `/obj/DISTANT_RIDGES/CLOSE_RIDGES` → `/obj/DISTANT_RIDGES/SOFT_NORMALS`（normal）。法線の調整。

### Scene Importの実指定
- Objects: `/obj/TERRACE_MODEL /obj/POOLS /obj/LIMESTONE_TERRACES /obj/DISTANT_RIDGES /obj/VALLEY_FLOOR /obj/SKY_BACKDROP /obj/OBSERVATION_PAVILION /obj/SUN_KEY /obj/SKY_FILL /obj/CAM_AERIAL`
- Force Objects: `/obj/TERRACE_MODEL /obj/POOLS /obj/LIMESTONE_TERRACES /obj/DISTANT_RIDGES /obj/VALLEY_FLOOR /obj/SKY_BACKDROP /obj/OBSERVATION_PAVILION /obj/SUN_KEY /obj/SKY_FILL /obj/CAM_AERIAL`
- Exclude Objects: `/obj/TERRACE_MODEL /obj/SKY_BACKDROP`
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/LIMESTONE`（principledshader::2.0）
- `/mat/MINERAL_WATER`（principledshader::2.0）
- `/mat/DISTANT_STONE`（principledshader::2.0）
- `/mat/VALLEY_GROUND`（principledshader::2.0）
- `/mat/PALE_SKY`（principledshader::2.0）
- `/mat/BRONZE_FRAME`（principledshader::2.0）
- `/mat/PALE_ARCH_STONE`（principledshader::2.0）
- `/mat/PAVILION_GLASS`（principledshader::2.0）
- `/mat/OBS_INSTRUMENT`（principledshader::2.0）
- `/mat/WARM_LINE`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000885、平均表示輝度比 1.000004。
配布コピーのUSDステージ検査: PASS（90 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- eroded_step24.bgeo.sc (1,794,474 bytes)
- kloofendal_48d_partly_cloudy_1k.exr (1,535,232 bytes)
- HDRI: [Kloofendal 48d Partly Cloudy / Greg Zaal, Poly Haven](https://polyhaven.com/a/kloofendal_48d_partly_cloudy), [CC0](https://polyhaven.com/license)。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
