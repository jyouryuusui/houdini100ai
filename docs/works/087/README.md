# 087 The Radial Impact Vault

![最終作品](../../assets/works/087/final.webp)

## 制作の狙い
放射状の床の破片から、衝突の中心と破損の広がりを示す。

- 技術・観察点: 放射状に持ち上がった60個の破片と外周リングで、衝突後の床を造形した。
- この作例から学ぶこと: 衝突点から外へ広がる割れ方が、画面の距離と破片の大きさで伝わるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Radial Impact Vault。最終: The Radial Impact Vault。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
v008 full-res linear 86% but code mean close; stronger cool ring contrast and amber vertical details, source framing preserved.

表示輝度比 1.01（最終／Mantra原版）。最終レンダー実測 13.47 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **915**。Manager 9 / Object 13 / Sop 872 / Driver 2 / Shop 1 / Vop 15 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CHAMBER（取込対象） | 826 | color×192, material×192, xform×145, box×144, polybevel::3.0×100 |
| /obj/VAULT（取込対象） | 28 | attribwrangle×7, null×4, switch×3, blast×2, file×2 |
| /obj/ART_DUST（取込対象） | 5 | null×2, object_merge×1, volume×1, volumewrangle×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/COLD_WINDOW_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/WARM_BREACH_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/SOFT_FRONT_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FLOOR_RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| color | 192 | 色属性の設定 |
| material | 192 | 材質割当 |
| xform | 146 | 配置・回転・スケールの調整 |
| box | 144 | 基礎プリミティブ |
| polybevel::3.0 | 101 | エッジを面取りし反射の輪郭を作る |
| add | 55 | 点・線の生成／接続 |
| null | 8 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 7 | VEXによる属性・形状処理 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| switch | 3 | ノードのパラメータ・接続先を確認 |
| merge | 3 | 複数の構造を合成 |
| file | 3 | 外部ジオメトリを読み込む |
| blast | 2 | ノードのパラメータ・接続先を確認 |
| assemble | 1 | ノードのパラメータ・接続先を確認 |
| connectadjacentpieces | 1 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |
| pack | 1 | ノードのパラメータ・接続先を確認 |
| rbdbulletsolver | 1 | ノードのパラメータ・接続先を確認 |
| unpack | 1 | ノードのパラメータ・接続先を確認 |
| xformpieces | 1 | ノードのパラメータ・接続先を確認 |
| normal | 1 | 法線の調整 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| volume | 1 | ノードのパラメータ・接続先を確認 |
| volumewrangle | 1 | ノードのパラメータ・接続先を確認 |

### 形状の工夫を確認できる実際の接続例
- `/obj/VAULT/STONE_SURFACE` → `/obj/VAULT/CUT_FACE_MATERIAL`（attribwrangle）。VEXによる属性・形状処理。
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/CHAMBER/WORLD_ASSEMBLY` → `/obj/CHAMBER/FINISH_NORMALS`（normal）。法線の調整。
- `/obj/CHAMBER/BOX_0001` → `/obj/CHAMBER/BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/VAULT /obj/CHAMBER /obj/ART_DUST /obj/COLD_WINDOW /obj/WARM_BREACH /obj/SOFT_FRONT /obj/FLOOR_RIM /obj/CAM_HERO`
- Force Objects: `/obj/VAULT /obj/CHAMBER /obj/ART_DUST /obj/COLD_WINDOW /obj/WARM_BREACH /obj/SOFT_FRONT /obj/FLOOR_RIM /obj/CAM_HERO`
- Exclude Objects: ``
上記はScene Importのパラメータ指定。後続LOPの可視性変更もあり、全対象が最終レンダーに見えるとは限りません。

### マテリアルノード（OBJ側の記録）
- `/mat/LIMESTONE`（principledshader::2.0）
- `/mat/FRESH_STONE`（principledshader::2.0）
- `/mat/STEEL`（principledshader::2.0）
- `/mat/BRONZE`（principledshader::2.0）
- `/mat/CONCRETE`（principledshader::2.0）
- `/mat/LIGHT`（principledshader::2.0）
- `/mat/BANK_STONE`（principledshader::2.0）
- `/mat/BANK_METAL`（principledshader::2.0）
- `/mat/BANK_GOLD`（principledshader::2.0）
- `/mat/BANK_CERAMIC`（principledshader::2.0）
- `/mat/BANK_ORGANIC`（principledshader::2.0）
- `/mat/BANK_WATER`（principledshader::2.0）
- `/mat/BANK_WARM`（principledshader::2.0）
- `/mat/BANK_COLD`（principledshader::2.0）
- `/mat/BANK_SKY`（principledshader::2.0）
- `/shop/ART_DUST`（v_volumecloud）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 24。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 5件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001889、平均表示輝度比 1.000029。
配布コピーのUSDステージ検査: PASS（374 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- points_v011.0024.bgeo.sc (7,780 bytes)
- points_v011.0001.bgeo.sc (4,377 bytes)
- limestone_mottle.tif (57,509 bytes)
- limestone_pores.tif (56,555 bytes)

注意:
- /obj/VAULT/CACHED_POINT_TRANSFORMS/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
