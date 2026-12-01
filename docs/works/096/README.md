# 096 The Wavefront Council

![最終作品](../../assets/works/096/final.webp)

## 制作の狙い
波の位相によって異なる反射板の角度を、環状の光の配置にする。

- 技術・観察点: 5つの同心円に計100枚の反射板を配置し、波の位相を各板の傾きに変換した。
- この作例から学ぶこと: 同心円に並ぶ反射板の傾きから、波の位相の違いを読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Wavefront Council。最終: The Wavefront Council。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
White architectural model brightly readable, orange accent and layers intact, source framing preserved.

表示輝度比 1.11（最終／Mantra原版）。最終レンダー実測 24.36 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **156**。Manager 9 / Object 39 / Sop 99 / Driver 1 / Vop 5 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/ACOUSTIC_FIELD（取込対象） | 5 | null×2, file×1, attribwrangle×1, normal×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/EXHIBIT_PLINTH（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/PLINTH_SHADOW_GAP（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/GALLERY_FLOOR（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RIGID_NORTH（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RIGID_CENTER（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RIGID_SOUTH（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/LINTEL（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RULER_m9_12（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RULER_9_12（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/END_m10_12（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/END_14_12（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/REAR_WALL（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/COLUMN_00（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/COLUMN_01（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/COLUMN_02（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/COLUMN_03（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/COLUMN_04（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/CANOPY（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_00（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_01（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_02（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_03（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_04（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_05（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_06（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/ROOF_RIB_07（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/TITLE_LEDGE（取込対象） | 3 | box×1, polybevel::3.0×1, normal×1 |
| /obj/RULER_TICKS（取込対象） | 1 | attribwrangle×1 |
| /obj/TITLE（取込対象） | 1 | font×1 |
| /obj/SUBTITLE（取込対象） | 1 | font×1 |
| /obj/APERTURE_A（取込対象） | 1 | font×1 |
| /obj/APERTURE_B（取込対象） | 1 | font×1 |
| /obj/CAM_PLAN（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/FOCUS（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| normal | 28 | 法線の調整 |
| box | 27 | 基礎プリミティブ |
| polybevel::3.0 | 27 | エッジを面取りし反射の輪郭を作る |
| font | 4 | ノードのパラメータ・接続先を確認 |
| file | 3 | 外部ジオメトリを読み込む |
| add | 3 | 点・線の生成／接続 |
| null | 2 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 2 | VEXによる属性・形状処理 |
| xform | 2 | 配置・回転・スケールの調整 |
| control | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/ACOUSTIC_FIELD/READ_FDTD_PRESSURE` → `/obj/ACOUSTIC_FIELD/SIGNED_PRESSURE_DISPLAY`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/ACOUSTIC_FIELD/READ_FDTD_PRESSURE`（file）。外部ジオメトリを読み込む。
- `/obj/ACOUSTIC_FIELD/SIGNED_PRESSURE_DISPLAY` → `/obj/ACOUSTIC_FIELD/FIELD_NORMALS`（normal）。法線の調整。
- `/obj/CANOPY/FORM` → `/obj/CANOPY/SOFT_EDGES`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/ACOUSTIC_FIELD /obj/EXHIBIT_PLINTH /obj/PLINTH_SHADOW_GAP /obj/GALLERY_FLOOR /obj/RIGID_NORTH /obj/RIGID_CENTER /obj/RIGID_SOUTH /obj/LINTEL /obj/RULER_m9_12 /obj/RULER_9_12 /obj/END_m10_12 /obj/END_14_12 /obj/RULER_TICKS /obj/REAR_WALL /obj/COLUMN_00 /obj/COLUMN_01 /obj/COLUMN_02 /obj/COLUMN_03 /obj/COLUMN_04 /obj/CANOPY /obj/ROOF_RIB_00 /obj/ROOF_RIB_01 /obj/ROOF_RIB_02 /obj/ROOF_RIB_03 /obj/ROOF_RIB_04 /obj/ROOF_RIB_05 /obj/ROOF_RIB_06 /obj/ROOF_RIB_07 /obj/TITLE_LEDGE /obj/TITLE /obj/SUBTITLE /obj/APERTURE_A /obj/APERTURE_B /obj/SUN_WINDOW /obj/BOUNCE /obj/DAYLIGHT /obj/CAM_HERO`
- Force Objects: `/obj/ACOUSTIC_FIELD /obj/EXHIBIT_PLINTH /obj/PLINTH_SHADOW_GAP /obj/GALLERY_FLOOR /obj/RIGID_NORTH /obj/RIGID_CENTER /obj/RIGID_SOUTH /obj/LINTEL /obj/RULER_m9_12 /obj/RULER_9_12 /obj/END_m10_12 /obj/END_14_12 /obj/RULER_TICKS /obj/REAR_WALL /obj/COLUMN_00 /obj/COLUMN_01 /obj/COLUMN_02 /obj/COLUMN_03 /obj/COLUMN_04 /obj/CANOPY /obj/ROOF_RIB_00 /obj/ROOF_RIB_01 /obj/ROOF_RIB_02 /obj/ROOF_RIB_03 /obj/ROOF_RIB_04 /obj/ROOF_RIB_05 /obj/ROOF_RIB_06 /obj/ROOF_RIB_07 /obj/TITLE_LEDGE /obj/TITLE /obj/SUBTITLE /obj/APERTURE_A /obj/APERTURE_B /obj/SUN_WINDOW /obj/BOUNCE /obj/DAYLIGHT /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/TRAVERTINE`（principledshader::2.0）
- `/mat/PALE_LIMESTONE`（principledshader::2.0）
- `/mat/BRONZE`（principledshader::2.0）
- `/mat/INK`（principledshader::2.0）
- `/mat/PRESSURE_ENAMEL`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 49。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 2件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000904、平均表示輝度比 1.000000。
配布コピーのUSDステージ検査: PASS（110 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- pressure_0049.obj (4,785,082 bytes)

注意:
- /obj/ACOUSTIC_FIELD/READ_FDTD_PRESSURE/file: fixed to accepted still frame, not full animation
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
