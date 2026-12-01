# 015 Dunes of Interference

![最終作品](../../assets/works/015/final.webp)

## 制作の狙い
重ねた波形を、標識のある砂丘の地形として見せる。

- 技術・観察点: 波形を重ねた砂丘、17本の稜線、細長い標識状構造を制作。画面の切れをカメラ変更で修正した。
- この作例から学ぶこと: 複数の筋が重なる干渉模様を、砂丘の起伏として自然に読ませられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Dunes of Interference。最終: Dunes of Interference。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 砂漠形状は良いがのっぺり。砂嵐を追加

### 最終のルック判断（AIレビュー記録）
Dune curves, shadow and storm haze restored; 110% source display.

表示輝度比 1.10（最終／Mantra原版）。最終レンダー実測 23.86 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **101**。Manager 9 / Object 11 / Sop 33 / Driver 5 / Shop 2 / Vop 33 / Lop 8。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/DUNES（取込対象） | 12 | point×8, grid×1, normal×1, material×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/DAYLIGHT_SKY（取込対象） | 3 | sphere×1, point×1, material×1 |
| /obj/DISTANCE_HAZE（取込対象） | 3 | volume×1, null×1, convertvdb×1 |
| /obj/DUNESTORM_WIND_STREAMS（取込対象） | 3 | volume×1, volumewrangle×1, convertvdb×1 |
| /obj/CAM_MOTION_PREVIEW（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SUN_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| point | 9 | ノードのパラメータ・接続先を確認 |
| add | 5 | 点・線の生成／接続 |
| control | 3 | ノードのパラメータ・接続先を確認 |
| material | 2 | 材質割当 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| xform | 2 | 配置・回転・スケールの調整 |
| volume | 2 | ノードのパラメータ・接続先を確認 |
| convertvdb | 2 | VDBとポリゴン間の変換 |
| grid | 1 | 平面・格子 |
| normal | 1 | 法線の調整 |
| sphere | 1 | 球状形状 |
| volumewrangle | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/DISTANCE_HAZE/OUT_HAZE` → `/obj/DISTANCE_HAZE/SOLARIS_PERSISTENT_VDB`（convertvdb）。VDBとポリゴン間の変換。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/DUNES/TWO_CROSSING_RIPPLE_FIELDS` → `/obj/DUNES/SAND_NORMALS`（normal）。法線の調整。

### Scene Importの実指定
- Objects: `/obj/DUNES /obj/DAYLIGHT_SKY /obj/DISTANCE_HAZE /obj/DUNESTORM_WIND_STREAMS /obj/LOW_DAYLIGHT_SUN /obj/BLUE_SKY /obj/CAM_HERO`
- Force Objects: `/obj/DUNES /obj/DAYLIGHT_SKY /obj/DISTANCE_HAZE /obj/DUNESTORM_WIND_STREAMS /obj/LOW_DAYLIGHT_SUN /obj/BLUE_SKY /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/QUARTZ_SAND`（principledshader::2.0）
- `/mat/SKY_GRADIENT`（principledshader::2.0）
- `/mat/SAND_SHADING_GLOBALS`（global）
- `/mat/SAND_WORLD_POS`（transform）
- `/mat/FINE_ANISOTROPIC_SAND`（bumpnoise）
- `/shop/THIN_DAYLIGHT_AEROSOL`（v_volumecloud）
- `/shop/WARM_SAND_AEROSOL`（v_volumecloud）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/CALIBRATE_UNBLOCKED_SUN_V017 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/PERSISTENT_VDB_RECOVERY [pythonscript]
/stage/PERSISTENT_VDB_RECOVERY → /stage/RECOVERY_NATIVE_KARMA_VOLUMES [materiallibrary]
/stage/RECOVERY_NATIVE_KARMA_VOLUMES → /stage/BIND_VERIFIED_NATIVE_VOLUME [pythonscript]
/stage/BIND_VERIFIED_NATIVE_VOLUME → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/RESTORE_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/CALIBRATE_UNBLOCKED_SUN_V017 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 28件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000435、平均表示輝度比 1.000002。
配布コピーのUSDステージ検査: PASS（376 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- DISTANCE_HAZE.vdb (11,977 bytes)
- DUNESTORM_WIND_STREAMS.vdb (1,819,362 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
