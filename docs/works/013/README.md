# 013 Basalt Memory

![最終作品](../../assets/works/013/final.webp)

## 制作の狙い
高さの違う六角柱の群れで、玄武岩の柱状節理を思わせる地形をつくる。

- 技術・観察点: 六角柱63本を高さの異なる玄武岩の群として配置し、柱状節理風の地形を制作した。
- この作例から学ぶこと: 柱状の地形を反復させながら、均質なパターンではなく地層の履歴に見せられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Basalt Memory。最終: Basalt Memory。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Native fog shader and light links restored, warm/cool stone relief and blue coast, same framing and resolution, 101.7% source mean display luminance.

表示輝度比 1.02（最終／Mantra原版）。最終レンダー実測 23.63 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **387**。Manager 9 / Object 23 / Sop 318 / Driver 2 / Vop 24 / Lop 11。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/OBSERVATORY（取込対象） | 255 | xform×57, color×57, material×57, tube×33, box×23 |
| /obj/ASH_TERRAIN（取込対象） | 8 | file×1, object_merge×1, switch×1, convertheightfield×1, attribwrangle×1 |
| /obj/SPECTRAL_SEA（取込対象） | 8 | attribwrangle×2, grid×1, material×1, normal×1, null×1 |
| /obj/DISTANT_RIDGE_0（取込対象） | 6 | attribwrangle×2, grid×1, material×1, normal×1, null×1 |
| /obj/DISTANT_RIDGE_1（取込対象） | 6 | attribwrangle×2, grid×1, material×1, normal×1, null×1 |
| /obj/EROSION_NATIVE（取込対象） | 5 | heightfield_erode::3.0×2, heightfield×1, volumewrangle×1, null×1 |
| /obj/SKY_BACKDROP（取込対象） | 5 | sphere×1, attribwrangle×1, material×1, normal×1, null×1 |
| /obj/BASALT_JOINTS（取込対象） | 4 | attribwrangle×1, material×1, normal×1, null×1 |
| /obj/STATIC_COAST_MIST（取込対象） | 4 | volume×1, volumewrangle×1, material×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SUN_BREAK_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/OVERCAST_FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SEA_SOFTBOX_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/STATION_INTERIOR_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/CLIFF_FILL_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 64 | 材質割当 |
| xform | 58 | 配置・回転・スケールの調整 |
| color | 57 | 色属性の設定 |
| tube | 33 | 円筒・管状形状 |
| box | 23 | 基礎プリミティブ |
| polybevel::3.0 | 23 | エッジを面取りし反射の輪郭を作る |
| null | 10 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 9 | VEXによる属性・形状処理 |
| add | 8 | 点・線の生成／接続 |
| normal | 7 | 法線の調整 |
| control | 7 | ノードのパラメータ・接続先を確認 |
| grid | 3 | 平面・格子 |
| volumewrangle | 2 | ノードのパラメータ・接続先を確認 |
| heightfield_erode::3.0 | 2 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| heightfield | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| switch | 1 | ノードのパラメータ・接続先を確認 |
| convertheightfield | 1 | ノードのパラメータ・接続先を確認 |
| oceanspectrum | 1 | ノードのパラメータ・接続先を確認 |
| oceanevaluate::2.0 | 1 | ノードのパラメータ・接続先を確認 |
| torus | 1 | 環状形状 |
| merge | 1 | 複数の構造を合成 |
| sphere | 1 | 球状形状 |
| volume | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ASH_TERRAIN/SURFACE` → `/obj/ASH_TERRAIN/ASH_VARIATION`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/ASH_TERRAIN/NATIVE_EROSION_CACHE`（file）。外部ジオメトリを読み込む。
- `/obj/ASH_TERRAIN/MATERIAL` → `/obj/ASH_TERRAIN/NORMALS`（normal）。法線の調整。
- `/obj/OBSERVATORY/BOX_0001` → `/obj/OBSERVATORY/BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/EROSION_NATIVE /obj/ASH_TERRAIN /obj/DISTANT_RIDGE_0 /obj/DISTANT_RIDGE_1 /obj/BASALT_JOINTS /obj/SPECTRAL_SEA /obj/OBSERVATORY /obj/SKY_BACKDROP /obj/STATIC_COAST_MIST /obj/SUN_BREAK /obj/OVERCAST_FILL /obj/SEA_SOFTBOX /obj/STATION_INTERIOR /obj/CLIFF_FRONT_FILL /obj/SKY_HEMISPHERE /obj/CAM_HERO`
- Force Objects: `/obj/EROSION_NATIVE /obj/ASH_TERRAIN /obj/DISTANT_RIDGE_0 /obj/DISTANT_RIDGE_1 /obj/BASALT_JOINTS /obj/SPECTRAL_SEA /obj/OBSERVATORY /obj/SKY_BACKDROP /obj/STATIC_COAST_MIST /obj/SUN_BREAK /obj/OVERCAST_FILL /obj/SEA_SOFTBOX /obj/STATION_INTERIOR /obj/CLIFF_FRONT_FILL /obj/SKY_HEMISPHERE /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/BANK_BASALT`（principledshader::2.0）
- `/mat/BANK_ASH`（principledshader::2.0）
- `/mat/BANK_SEA`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）
- `/mat/BANK_SKY`（principledshader::2.0）
- `/mat/COAST_MIST`（pyroshader）
- `/mat/BANK_DISTANT`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/RESTORE_BASALT_CONTRAST_V020 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/RESTORE_MANTRA_VISIBILITY_AND_SKY_V013 [pythonscript]
/stage/RESTORE_MANTRA_VISIBILITY_AND_SKY_V013 → /stage/RESTORE_ORIGINAL_SUN_BREAK_V014 [pythonscript]
/stage/RESTORE_ORIGINAL_SUN_BREAK_V014 → /stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/CALIBRATE_UNBLOCKED_SUN_V017 [pythonscript]
/stage/CALIBRATE_UNBLOCKED_SUN_V017 → /stage/RESTORE_NATIVE_COOL_BACKGROUND_LINK_V018 [pythonscript]
/stage/RESTORE_NATIVE_COOL_BACKGROUND_LINK_V018 → /stage/NATIVE_COAST_MIST_VOLUME_V019 [materiallibrary]
/stage/NATIVE_COAST_MIST_VOLUME_V019 → /stage/BIND_NATIVE_COAST_MIST_V019 [pythonscript]
/stage/BIND_NATIVE_COAST_MIST_V019 → /stage/RESTORE_BASALT_CONTRAST_V020 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 37。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 5件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002698、平均表示輝度比 0.999976。
配布コピーのUSDステージ検査: PASS（284 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- erosion.0024.bgeo.sc (1,172,430 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
