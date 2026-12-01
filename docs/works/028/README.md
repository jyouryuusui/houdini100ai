# 028 Dendrite Nightfall

![最終作品](../../assets/works/028/final.webp)

## 制作の狙い
6回対称に伸びる氷の枝を、主枝と側枝の違いが残る形にする。

- 技術・観察点: 初版のサンゴに似た形を改め、6回対称の主枝と側枝を持つ氷の樹枝状結晶4群を制作した。
- この作例から学ぶこと: 樹枝状の細い先端と主幹の密度差を、暗い画でもつぶさず見せられるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: Dendrite Nightfall。最終: Dendrite Nightfall。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Branch needles and crystalline lattice clearer, brighter blue environment, no regression from approved preview; same full resolution.

表示輝度比 1.17（最終／Mantra原版）。最終レンダー実測 11.29 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **71**。Manager 9 / Object 11 / Sop 43 / Driver 1 / Vop 4 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CRYSTAL（取込対象） | 19 | attribwrangle×12, file×1, object_merge×1, switch×1, polybevel::3.0×1 |
| /obj/CONDENSATION（取込対象） | 6 | attribwrangle×1, sphere×1, copytopoints::2.0×1, normal×1, material×1 |
| /obj/BLACK_STAGE（取込対象） | 3 | grid×1, material×1, null×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/GROWTH_MODEL（履歴等） | 4 | attribwrangle×2, attribcast×1, null×1 |
| /obj/SPECIMEN_SLIDE（履歴等） | 4 | box×1, polybevel::3.0×1, material×1, null×1 |
| /obj/ART_DIRECTION（履歴等） | 2 | control×1, add×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| attribwrangle | 15 | VEXによる属性・形状処理 |
| null | 5 | ノードのパラメータ・接続先を確認 |
| material | 4 | 材質割当 |
| add | 3 | 点・線の生成／接続 |
| control | 2 | ノードのパラメータ・接続先を確認 |
| file | 2 | 外部ジオメトリを読み込む |
| polybevel::3.0 | 2 | エッジを面取りし反射の輪郭を作る |
| normal | 2 | 法線の調整 |
| attribcast | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| switch | 1 | ノードのパラメータ・接続先を確認 |
| box | 1 | 基礎プリミティブ |
| grid | 1 | 平面・格子 |
| sphere | 1 | 球状形状 |
| copytopoints::2.0 | 1 | 点属性を使った複製配置 |
| xform | 1 | 配置・回転・スケールの調整 |

### 形状の工夫を確認できる実際の接続例
- `/obj/CRYSTAL/CONTOUR_RELAX_08` → `/obj/CRYSTAL/ART_DIRECTED_THICKNESS_RIDGES`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/CONDENSATION/DROP_PROTOTYPE, /obj/CONDENSATION/ART_DIRECTED_DROPLET_POINTS` → `/obj/CONDENSATION/DROPLETS`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CONDENSATION/DROPLETS` → `/obj/CONDENSATION/N`（normal）。法線の調整。
- `/obj/CRYSTAL/ART_DIRECTED_THICKNESS_RIDGES` → `/obj/CRYSTAL/OPTICAL_EDGE_FACETS`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/GROWTH_MODEL /obj/CRYSTAL /obj/SPECIMEN_SLIDE /obj/BLACK_STAGE /obj/CONDENSATION /obj/WARM_KEY /obj/COLD_RIM /obj/SOFT_FILL /obj/CAM_HERO`
- Force Objects: `/obj/GROWTH_MODEL /obj/CRYSTAL /obj/SPECIMEN_SLIDE /obj/BLACK_STAGE /obj/CONDENSATION /obj/WARM_KEY /obj/COLD_RIM /obj/SOFT_FILL /obj/CAM_HERO`
- Exclude Objects: `/obj/GROWTH_MODEL /obj/SPECIMEN_SLIDE`
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/SNOW_ICE`（principledshader::2.0）
- `/mat/SNOW_GLASS`（principledshader::2.0）
- `/mat/SNOW_OBSIDIAN`（principledshader::2.0）
- `/mat/SNOW_DROPLET`（principledshader::2.0）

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
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000987、平均表示輝度比 0.999993。
配布コピーのUSDステージ検査: PASS（40 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- model_hero_v010.0001.bgeo.sc (784,894 bytes)

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
