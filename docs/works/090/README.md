# 090 The Unzipped Spacecraft Hull

![最終作品](../../assets/works/090/final.webp)

## 制作の狙い
上方へ開いた外殻と小片で、宇宙船の壊れ方を示す。

- 技術・観察点: 円筒形の宇宙船外板が上方へ開く破損形状と、飛散する小片を制作した。
- この作例から学ぶこと: 外殻がほどける向きと、残った機体の形を別々に読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Unzipped Spacecraft Hull。最終: The Unzipped Spacecraft Hull。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Sharp white thermal panels and blue solar panels, neat cutaway, no clipping beyond original deliberate solar-panel crop; source frame 96 retained.

表示輝度比 1.07（最終／Mantra原版）。最終レンダー実測 5.77 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1721**。Manager 9 / Object 16 / Sop 1681 / Driver 1 / Vop 11 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/VESSEL_STRUCTURE（取込対象） | 1440 | color×337, material×337, xform×317, box×266, polybevel::3.0×106 |
| /obj/FORWARD_BULKHEAD（取込対象） | 183 | color×51, material×51, xform×23, tube×17, add×16 |
| /obj/RENDER_HULL（取込対象） | 15 | attribwrangle×2, object_merge×2, file×2, add×1, color×1 |
| /obj/STARFIELD（取込対象） | 5 | add×1, attribwrangle×1, sphere×1, copytopoints::2.0×1, material×1 |
| /obj/CAM_SEAM_090（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/HULL_DYNAMICS（履歴等） | 17 | attribwrangle×4, null×4, add×2, object_merge×1, rbdmaterialfracture::4.0×1 |
| /obj/PLANET（履歴等） | 5 | sphere×1, attribwrangle×1, xform×1, material×1, normal×1 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/HULL_SOURCE（履歴等） | 2 | box×1, null×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 391 | 材質割当 |
| color | 389 | 色属性の設定 |
| xform | 343 | 配置・回転・スケールの調整 |
| box | 271 | 基礎プリミティブ |
| polybevel::3.0 | 111 | エッジを面取りし反射の輪郭を作る |
| torus | 35 | 環状形状 |
| tube | 35 | 円筒・管状形状 |
| add | 32 | 点・線の生成／接続 |
| sphere | 29 | 球状形状 |
| null | 8 | ノードのパラメータ・接続先を確認 |
| attribwrangle | 8 | VEXによる属性・形状処理 |
| merge | 4 | 複数の構造を合成 |
| normal | 4 | 法線の調整 |
| file | 4 | 外部ジオメトリを読み込む |
| control | 4 | ノードのパラメータ・接続先を確認 |
| object_merge | 3 | ノードのパラメータ・接続先を確認 |
| polywire | 3 | ノードのパラメータ・接続先を確認 |
| rbdmaterialfracture::4.0 | 1 | ノードのパラメータ・接続先を確認 |
| rbdbulletsolver | 1 | ノードのパラメータ・接続先を確認 |
| rbdio::2.0 | 1 | ノードのパラメータ・接続先を確認 |
| assemble | 1 | ノードのパラメータ・接続先を確認 |
| xformpieces | 1 | ノードのパラメータ・接続先を確認 |
| switch | 1 | ノードのパラメータ・接続先を確認 |
| copytopoints::2.0 | 1 | 点属性を使った複製配置 |

### 形状の工夫を確認できる実際の接続例
- `/obj/RENDER_HULL/CARGO_SOURCE` → `/obj/RENDER_HULL/CARGO_RENDER_ATTRIBUTES`（attribwrangle）。VEXによる属性・形状処理。
- `/obj/STARFIELD/STAR, /obj/STARFIELD/STAR_POINTS` → `/obj/STARFIELD/STARS`（copytopoints::2.0）。点属性を使った複製配置。
- `(入力なし)` → `/obj/CAM_SEAM_090/file1`（file）。外部ジオメトリを読み込む。
- `/obj/FORWARD_BULKHEAD/STAGE_ASSEMBLY` → `/obj/FORWARD_BULKHEAD/FINISH_NORMALS`（normal）。法線の調整。
- `/obj/FORWARD_BULKHEAD/BOX_0036` → `/obj/FORWARD_BULKHEAD/BOX_0036_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/VESSEL_STRUCTURE /obj/RENDER_HULL /obj/PLANET /obj/STARFIELD /obj/FORWARD_BULKHEAD /obj/KEY /obj/FILL /obj/RIM /obj/CAM_SEAM_090`
- Force Objects: `/obj/VESSEL_STRUCTURE /obj/RENDER_HULL /obj/PLANET /obj/STARFIELD /obj/FORWARD_BULKHEAD /obj/KEY /obj/FILL /obj/RIM /obj/CAM_SEAM_090`
- Exclude Objects: `/obj/PLANET`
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
- `/mat/PLANET_SURFACE`（principledshader::2.0）
- `/mat/STARLIGHT`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 96。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 5件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000543、平均表示輝度比 1.000000。
配布コピーのUSDステージ検査: PASS（832 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- points.0096.bgeo.sc (4,728 bytes)
- points.0001.bgeo.sc (4,281 bytes)

注意:
- /obj/RENDER_HULL/CACHED_DYNAMICS/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
