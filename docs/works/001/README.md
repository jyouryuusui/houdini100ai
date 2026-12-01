# 001 The Last Tide

![最終作品](../../assets/works/001/final.webp)

## 制作の狙い
水没した記憶庫を舞台に、傷ついた巨大リングへ視線を導く。

- 技術・観察点: 水没した記憶庫、損傷した巨大リング、通路と作業員、水面・霧・暖色／寒色照明。
- この作例から学ぶこと: 水没した空間の奥行きと巨大装置のスケールを、暖色と寒色の光でどう読ませるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Last Tide。最終: The Last Tide。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Mean matches original; cooler but clean wet reflections, ring brass readable, hall geometry much clearer.

表示輝度比 1.03（最終／Mantra原版）。最終レンダー実測 7.78 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **928**。Manager 9 / Object 18 / Sop 875 / Driver 1 / Shop 1 / Vop 21 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/WORLD（取込対象） | 647 | material×153, color×148, add×80, polyextrude::2.0×78, box×64 |
| /obj/TIDE_REAR_DRUM（取込対象） | 202 | color×44, material×44, xform×23, box×22, polybevel::3.0×22 |
| /obj/TIDE_ROOF_REFINEMENT（取込対象） | 7 | box×2, polybevel::3.0×2, material×2, merge×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ATMOSPHERE（取込対象） | 2 | volume×1, null×1 |
| /obj/TIDE_SKY（取込対象） | 2 | sphere×1, material×1 |
| /obj/KEY_SUN_SLIT_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_CAMERA_COOL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/EXIT_CYAN_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_LOOK（履歴等） | 2 | control×1, add×1 |
| /obj/WORKER_LIGHT_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 200 | 材質割当 |
| color | 192 | 色属性の設定 |
| add | 109 | 点・線の生成／接続 |
| polyextrude::2.0 | 100 | 面から厚みや立体を形成 |
| box | 88 | 基礎プリミティブ |
| polybevel::3.0 | 81 | エッジを面取りし反射の輪郭を作る |
| xform | 59 | 配置・回転・スケールの調整 |
| merge | 13 | 複数の構造を合成 |
| tube | 9 | 円筒・管状形状 |
| copyxform | 6 | 変換行列による反復配置 |
| control | 6 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| normal | 2 | 法線の調整 |
| resample | 2 | 曲線のサンプル間隔調整 |
| polywire | 2 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |
| volume | 1 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/TIDE_REAR_DRUM/REAR_DRUM_WORLD` → `/obj/TIDE_REAR_DRUM/DRUM_NORMALS`（normal）。法線の調整。
- `/obj/TIDE_REAR_DRUM/REAR_FLANGE_00_PROFILE` → `/obj/TIDE_REAR_DRUM/REAR_FLANGE_00_SOLID`（polyextrude::2.0）。面から厚みや立体を形成。
- `/obj/WORLD/DAMAGED_FEED_CABLE_0` → `/obj/WORLD/DAMAGED_FEED_CABLE_0_SMOOTH`（resample）。曲線のサンプル間隔調整。
- `/obj/WORLD/MAT_DISTANT_HEADER_Cd` → `/obj/WORLD/DISTANT_HEADERS`（copyxform）。変換行列による反復配置。
- `/obj/TIDE_REAR_DRUM/AXIAL_RIB_00` → `/obj/TIDE_REAR_DRUM/AXIAL_RIB_00_BEVEL`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/WORLD /obj/ATMOSPHERE /obj/TIDE_REAR_DRUM /obj/TIDE_ROOF_REFINEMENT /obj/TIDE_SKY /obj/KEY_SUN_SLIT /obj/FILL_CAMERA_COOL /obj/EXIT_CYAN /obj/LANTERN_PRACTICAL /obj/DAWN_SKY /obj/WORKER_INSPECTION_BEAM /obj/CAM_HERO`
- Force Objects: `/obj/WORLD /obj/ATMOSPHERE /obj/TIDE_REAR_DRUM /obj/TIDE_ROOF_REFINEMENT /obj/TIDE_SKY /obj/KEY_SUN_SLIT /obj/FILL_CAMERA_COOL /obj/EXIT_CYAN /obj/LANTERN_PRACTICAL /obj/DAWN_SKY /obj/WORKER_INSPECTION_BEAM /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/M_CONCRETE`（principledshader::2.0）
- `/mat/M_DARKMETAL`（principledshader::2.0）
- `/mat/M_BRASS`（principledshader::2.0）
- `/mat/M_WATER`（principledshader::2.0）
- `/mat/M_EMISSIVE_WARM`（principledshader::2.0）
- `/mat/M_EMISSIVE_COLD`（principledshader::2.0）
- `/mat/M_SUIT`（principledshader::2.0）
- `/mat/SHADING_GLOBALS`（global）
- `/mat/WORLD_POS`（transform）
- `/mat/CONCRETE_MOTTLE`（aanoise）
- `/mat/CONCRETE_COLORS`（mix）
- `/mat/CONCRETE_POROSITY`（bumpnoise）
- `/mat/WATER_RIPPLES`（bumpnoise）
- `/mat/METAL_AGING`（aanoise）
- `/mat/METAL_ROUGHNESS`（mix）
- `/mat/WORLD_HEIGHT`（vectofloat）
- `/mat/HISTORIC_WATER_LINE`（smooth）
- `/mat/WET_CONCRETE_DARKEN`（mix）
- `/mat/CONCRETE_WET_DRY_COLOR`（mix）
- `/mat/CONCRETE_WET_DRY_ROUGHNESS`（mix）
- `/mat/M_DAWN_BACKDROP`（principledshader::2.0）
- `/shop/M_HAZE`（v_volumecloud）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 1件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002865、平均表示輝度比 1.000029。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
