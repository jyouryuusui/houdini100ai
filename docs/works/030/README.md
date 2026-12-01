# 030 Wind Choir Canopy

![最終作品](../../assets/works/030/final.webp)

## 制作の狙い
位相の異なる波形の庇を連ね、風を思わせる屋根をつくる。

- 技術・観察点: 12列の波打つ庇と左右の支柱を制作。位相の違いを曲面形状として表した。
- この作例から学ぶこと: 位相をずらした12列の波形と左右の支柱で、風を思わせる形と構造の支えを伝えられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Wind Choir Canopy。最終: Wind Choir Canopy。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Warm courtyard and upper sky, fabric folds, preserved streak shadows, 97.9% source brightness.

表示輝度比 0.98（最終／Mantra原版）。最終レンダー実測 8.44 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1305**。Manager 9 / Object 13 / Sop 1265 / Driver 1 / Vop 10 / Lop 7。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/WIND_COURT（取込対象） | 948 | color×241, material×241, xform×179, tube×97, box×82 |
| /obj/VELLUM_SAILS（取込対象） | 32 | material×8, add×7, color×7, null×2, merge×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ASSET（履歴等） | 262 | color×61, material×61, xform×49, tube×24, box×24 |
| /obj/WIND_COLLISION（履歴等） | 10 | box×8, merge×1, null×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 311 | 材質割当 |
| color | 309 | 色属性の設定 |
| xform | 229 | 配置・回転・スケールの調整 |
| tube | 121 | 円筒・管状形状 |
| box | 114 | 基礎プリミティブ |
| polybevel::3.0 | 61 | エッジを面取りし反射の輪郭を作る |
| add | 57 | 点・線の生成／接続 |
| sphere | 31 | 球状形状 |
| merge | 9 | 複数の構造を合成 |
| null | 7 | ノードのパラメータ・接続先を確認 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| normal | 3 | 法線の調整 |
| polywire | 2 | ノードのパラメータ・接続先を確認 |
| file | 1 | 外部ジオメトリを読み込む |
| groupcreate | 1 | ノードのパラメータ・接続先を確認 |
| vellumconstraints | 1 | ノードのパラメータ・接続先を確認 |
| vellumsolver | 1 | 布・変形体のシミュレーション |
| filecache::2.0 | 1 | 計算済みジオメトリのキャッシュ |
| subdivide | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/VELLUM_SAILS/CPU_VELLUM_WIND` → `/obj/VELLUM_SAILS/CACHE_VELLUM_96F`（filecache::2.0）。計算済みジオメトリのキャッシュ。
- `/obj/VELLUM_SAILS/RENDER_SUBDIVISION` → `/obj/VELLUM_SAILS/CLOTH_NORMALS`（normal）。法線の調整。
- `/obj/VELLUM_SAILS/CLOTH_STRETCH_AND_BEND, /obj/VELLUM_SAILS/CLOTH_STRETCH_AND_BEND, /obj/VELLUM_SAILS/ARCHITECTURE_COLLIDER` → `/obj/VELLUM_SAILS/CPU_VELLUM_WIND`（vellumsolver）。布・変形体のシミュレーション。
- `/obj/WIND_COURT/BOX_0001` → `/obj/WIND_COURT/BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/BACKGROUND /obj/WIND_COURT /obj/VELLUM_SAILS /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
- Force Objects: `/obj/BACKGROUND /obj/WIND_COURT /obj/VELLUM_SAILS /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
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
- `/mat/WIND_LINEN`（principledshader::2.0）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/COURTYARD_DAYLIGHT_V018 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
/stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/TARGETED_FINISH_V017 [pythonscript]
/stage/TARGETED_FINISH_V017 → /stage/COURTYARD_DAYLIGHT_V018 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 48。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 4件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001931、平均表示輝度比 1.000031。
配布コピーのUSDステージ検査: PASS（83 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- sails.0048.bgeo.sc (302,658 bytes)

注意:
- /obj/VELLUM_SAILS/CACHE_VELLUM_96F/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
