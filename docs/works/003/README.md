# 003 The Breathing Fault

![最終作品](../../assets/works/003/final.webp)

## 制作の狙い
氷の裂け目と観測基地に、煙と炎が立ち上がる場面をつくる。

- 技術・観察点: 氷の断層と観測基地、CPU Pyroによる煙・熱・密度・速度の計算。
- この作例から学ぶこと: 地面の亀裂を、静的な傷ではなく内側から圧力が動くような出来事として見せられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Breathing Fault。最終: The Breathing Fault。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 氷山がベニヤ板のように見える。氷山のディテールを高める

### 最終のルック判断（AIレビュー記録）
Ice relief and smoke/fire restored, 99% source display mean, no volume cut or black rectangles.

表示輝度比 0.99（最終／Mantra原版）。最終レンダー実測 20.29 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **808**。Manager 9 / Object 22 / Sop 719 / Driver 3 / Shop 2 / Vop 46 / Lop 7。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ASSET（取込対象） | 617 | color×162, material×162, box×113, polybevel::3.0×71, xform×34 |
| /obj/BF_TERRAIN_V008（取込対象） | 36 | attribwrangle×12, normal×6, attribdelete×5, grid×4, material×3 |
| /obj/BF_BACKGROUND（取込対象） | 18 | color×13, null×2, add×1, material×1, attribwrangle×1 |
| /obj/BF_WORKLIGHT_V013（取込対象） | 13 | color×3, material×3, box×2, tube×1, polybevel::3.0×1 |
| /obj/BF_PYRO（取込対象） | 9 | object_merge×1, pyrosource×1, volumerasterizeattributes×1, pyrosolver×1, filecache::2.0×1 |
| /obj/BF_VALLEY_HAZE_V010（取込対象） | 4 | volume×1, volumewrangle×1, null×1, convertvdb×1 |
| /obj/BF_CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BF_SOURCE（履歴等） | 5 | sphere×3, merge×1, null×1 |
| /obj/BF_CAMERA_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BF_OVERCAST_KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BF_SOFT_SKY_FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BF_SEARCH_WEST_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BF_SEARCH_EAST_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/BF_CABIN_POOL_TARGET_V008（履歴等） | 2 | control×1, add×1 |
| /obj/BF_WORKLIGHT_TARGET_V013（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| color | 178 | 色属性の設定 |
| material | 170 | 材質割当 |
| box | 115 | 基礎プリミティブ |
| polybevel::3.0 | 72 | エッジを面取りし反射の輪郭を作る |
| add | 41 | 点・線の生成／接続 |
| xform | 35 | 配置・回転・スケールの調整 |
| tube | 16 | 円筒・管状形状 |
| polywire | 13 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 13 | VEXによる属性・形状処理 |
| merge | 12 | 複数の構造を合成 |
| normal | 9 | 法線の調整 |
| null | 9 | ノードのパラメータ・接続先を確認 |
| sphere | 7 | 球状形状 |
| control | 7 | ノードのパラメータ・接続先を確認 |
| attribdelete | 5 | ノードのパラメータ・接続先を確認 |
| grid | 4 | 平面・格子 |
| file | 2 | 外部ジオメトリを読み込む |
| convertvdb | 2 | VDBとポリゴン間の変換 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| pyrosource | 1 | ノードのパラメータ・接続先を確認 |
| volumerasterizeattributes | 1 | ノードのパラメータ・接続先を確認 |
| pyrosolver | 1 | 煙・炎のシミュレーション |
| filecache::2.0 | 1 | 計算済みジオメトリのキャッシュ |
| reverse | 1 | ノードのパラメータ・接続先を確認 |
| copytopoints::2.0 | 1 | 点属性を使った複製配置 |
| volume | 1 | ノードのパラメータ・接続先を確認 |
| volumewrangle | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/BF_BACKGROUND/SKY_MATERIAL` → `/obj/BF_BACKGROUND/V008_BLUE_HOUR_SKY`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/BF_PYRO/CACHE_FRAME_48` → `/obj/BF_PYRO/SOLARIS_PERSISTENT_VDB`（convertvdb）。VDBとポリゴン間の変換。
- `/obj/BF_TERRAIN_V008/TALUS_FRACTURE, /obj/BF_TERRAIN_V008/TALUS_SCALE_VARIATION` → `/obj/BF_TERRAIN_V008/TALUS_INSTANCES`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/BF_CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/BF_PYRO/pyro_solver1` → `/obj/BF_PYRO/file_cache1`（filecache::2.0）。計算済みジオメトリのキャッシュ。
- `/obj/ASSET/BREATHING_FAULT_ASSEMBLY` → `/obj/ASSET/FINAL_VERTEX_NORMALS`（normal）。法線の調整。
- `/obj/BF_PYRO/rasterize_source1` → `/obj/BF_PYRO/pyro_solver1`（pyrosolver）。煙・炎のシミュレーション。
- `/obj/ASSET/B_VENT_CASING` → `/obj/ASSET/B_VENT_CASING_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/ASSET /obj/BF_BACKGROUND /obj/BF_PYRO /obj/BF_TERRAIN_V008 /obj/BF_VALLEY_HAZE_V010 /obj/BF_WORKLIGHT_V013 /obj/BF_OVERCAST_KEY /obj/BF_SOFT_SKY_FILL /obj/BF_SEARCH_WEST /obj/BF_SEARCH_EAST /obj/BF_VENT_BOUNCE /obj/BF_CABIN_POOL_V008 /obj/BF_WORKLIGHT_POOL_V013 /obj/BF_CAM_HERO`
- Force Objects: `/obj/ASSET /obj/BF_BACKGROUND /obj/BF_PYRO /obj/BF_TERRAIN_V008 /obj/BF_VALLEY_HAZE_V010 /obj/BF_WORKLIGHT_V013 /obj/BF_OVERCAST_KEY /obj/BF_SOFT_SKY_FILL /obj/BF_SEARCH_WEST /obj/BF_SEARCH_EAST /obj/BF_VENT_BOUNCE /obj/BF_CABIN_POOL_V008 /obj/BF_WORKLIGHT_POOL_V013 /obj/BF_CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/BF_SNOW`（principledshader::2.0）
- `/mat/BF_ICE`（principledshader::2.0）
- `/mat/BF_DISTANT_ICE`（principledshader::2.0）
- `/mat/BF_BASALT`（principledshader::2.0）
- `/mat/BF_STEEL`（principledshader::2.0）
- `/mat/BF_PAINT`（principledshader::2.0）
- `/mat/BF_REFRACTORY`（principledshader::2.0）
- `/mat/BF_RUBBER`（principledshader::2.0）
- `/mat/BF_CLOTH`（principledshader::2.0）
- `/mat/BF_DARK_GLASS`（principledshader::2.0）
- `/mat/BF_RED_SIGNAL`（principledshader::2.0）
- `/mat/BF_SEARCH_LENS`（principledshader::2.0）
- `/mat/BF_SKY`（principledshader::2.0）
- `/mat/BF_WINDOW_WARM_V008`（principledshader::2.0）
- `/mat/BF_SURFACE_GLOBALS_V010`（global）
- `/mat/BF_WORLD_POSITION_V010`（transform）
- `/mat/BF_ICE_MICROFRACTURE_V010`（bumpnoise）
- `/mat/BF_SNOW_GRAIN_V010`（bumpnoise）
- `/shop/BF_PYRO_SHADER`（pyro::2.0）
- `/shop/BF_COLD_HAZE_V010`（v_volumecloud）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/PERSISTENT_VDB_RECOVERY [pythonscript]
/stage/PERSISTENT_VDB_RECOVERY → /stage/RECOVERY_NATIVE_KARMA_VOLUMES [materiallibrary]
/stage/RECOVERY_NATIVE_KARMA_VOLUMES → /stage/BIND_VERIFIED_NATIVE_VOLUME [pythonscript]
/stage/BIND_VERIFIED_NATIVE_VOLUME → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 22件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001102、平均表示輝度比 1.000006。
配布コピーのUSDステージ検査: PASS（483 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- breathing.0049.bgeo.sc (1,788,489 bytes)
- BF_PYRO.vdb (148,161 bytes)
- BF_VALLEY_HAZE_V010.vdb (229,842 bytes)

注意:
- /obj/BF_PYRO/file_cache1/file: cache output redirected; historical caches not included
- /obj/BF_PYRO/CACHE_FRAME_48/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
