# 085 The Shattered Monument

![最終作品](../../assets/works/085/final.webp)

## 制作の狙い
もとの記念碑と破片の関係が伝わる崩壊の場面をつくる。

- 技術・観察点: 台帳の静止画の設計欄は、SOPでの破片配置・解析軌跡。実Bulletは後続版の記録です。
- この作例から学ぶこと: 元のモニュメントと散った断片を比べ、崩壊前の形をどれだけ想像できるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Shattered Monument。最終: The Shattered Monument。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Warm stone relief and recovered crisp roof-bar shadows, 85.8% source display mean with justified darker perimeter.

表示輝度比 0.86（最終／Mantra原版）。最終レンダー実測 3.83 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **1437**。Manager 9 / Object 17 / Sop 1385 / Driver 1 / Shop 1 / Vop 19 / Lop 5。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/VENUE（取込対象） | 535 | xform×116, box×115, color×115, material×115, polybevel::3.0×69 |
| /obj/RBD_FILM_ARCHITECTURE（取込対象） | 439 | color×101, material×101, xform×100, box×67, tube×33 |
| /obj/RBD_COLLAPSE（取込対象） | 10 | object_merge×1, rbdmaterialfracture::4.0×1, rbdbulletsolver×1, rbdio::2.0×1, material×1 |
| /obj/RBD_DUST（取込対象） | 10 | object_merge×3, pyrosource×1, volumerasterizeattributes×1, pyrosolver×1, filecache::2.0×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/ASSET（履歴等） | 360 | color×71, material×71, xform×71, box×70, polybevel::3.0×70 |
| /obj/RBD_DUST_COLLIDERS（履歴等） | 9 | merge×2, null×2, object_merge×1, box×1, attribwrangle×1 |
| /obj/RBD_DUST_SOURCE（履歴等） | 6 | add×2, attribwrangle×2, null×1, object_merge×1 |
| /obj/RBD_SOURCE（履歴等） | 3 | box×1, xform×1, null×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 290 | 材質割当 |
| xform | 289 | 配置・回転・スケールの調整 |
| color | 287 | 色属性の設定 |
| box | 254 | 基礎プリミティブ |
| polybevel::3.0 | 171 | エッジを面取りし反射の輪郭を作る |
| tube | 33 | 円筒・管状形状 |
| null | 11 | ノードのパラメータ・接続先を確認 |
| merge | 9 | 複数の構造を合成 |
| add | 8 | 点・線の生成／接続 |
| object_merge | 6 | ノードのパラメータ・接続先を確認 |
| normal | 4 | 法線の調整 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| file | 3 | 外部ジオメトリを読み込む |
| attribwrangle | 3 | VEXによる属性・形状処理 |
| sphere | 2 | 球状形状 |
| volumerasterizeattributes | 2 | ノードのパラメータ・接続先を確認 |
| rbdmaterialfracture::4.0 | 1 | ノードのパラメータ・接続先を確認 |
| rbdbulletsolver | 1 | ノードのパラメータ・接続先を確認 |
| rbdio::2.0 | 1 | ノードのパラメータ・接続先を確認 |
| timeshift | 1 | ノードのパラメータ・接続先を確認 |
| rest | 1 | ノードのパラメータ・接続先を確認 |
| collisionsource::2.0 | 1 | ノードのパラメータ・接続先を確認 |
| pyrosource | 1 | ノードのパラメータ・接続先を確認 |
| pyrosolver | 1 | 煙・炎のシミュレーション |
| filecache::2.0 | 1 | 計算済みジオメトリのキャッシュ |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/RBD_DUST/pyro_solver1` → `/obj/RBD_DUST/file_cache1`（filecache::2.0）。計算済みジオメトリのキャッシュ。
- `/obj/RBD_COLLAPSE/FRACTURE_SURFACE` → `/obj/RBD_COLLAPSE/DEBRIS_NORMALS`（normal）。法線の調整。
- `/obj/RBD_DUST/rasterize_source1, /obj/RBD_DUST/IMPORTED_COLLISION_WORLD` → `/obj/RBD_DUST/pyro_solver1`（pyrosolver）。煙・炎のシミュレーション。
- `/obj/RBD_FILM_ARCHITECTURE/R10_BOX_0001` → `/obj/RBD_FILM_ARCHITECTURE/R10_BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/BACKGROUND /obj/RBD_COLLAPSE /obj/VENUE /obj/RBD_DUST /obj/RBD_FILM_ARCHITECTURE /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
- Force Objects: `/obj/BACKGROUND /obj/RBD_COLLAPSE /obj/VENUE /obj/RBD_DUST /obj/RBD_FILM_ARCHITECTURE /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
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
- `/mat/RBD_STONE`（principledshader::2.0）
- `/mat/RBD_INTERIOR`（principledshader::2.0）
- `/mat/R7_GLOBAL`（global）
- `/mat/R7_REST`（bind）
- `/mat/R7_BASALT_VARIATION`（aanoise）
- `/mat/R7_BASALT_COLOR`（mix）
- `/mat/R7_FRESH_COLOR`（mix）
- `/mat/R7_STONE_MICROPORES`（bumpnoise）
- `/mat/R7_WORLD`（transform）
- `/mat/R7_BUILDING_POROSITY`（bumpnoise）
- `/shop/RBD_DUST_SHADER`（v_volumecloud）

上記はノード構造から読み取れる学習ポイント。具体的な数式やパラメータの意味はHIP内で確認する必要があります。

### Solaris / LOP の実接続
```text
(入力なし) → /stage/SOLARIS_ACCEPTED_OBJ [sceneimport::2.0]
/stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 → /stage/KARMA_XPU_ART_DIRECTED [karmarendersettings]
/stage/SOLARIS_ACCEPTED_OBJ → /stage/INDIVIDUAL_ART_DIRECTION [pythonscript]
/stage/INDIVIDUAL_ART_DIRECTION → /stage/NATIVE_LIGHT_RECOVERY_V013 [pythonscript]
/stage/NATIVE_LIGHT_RECOVERY_V013 → /stage/EXACT_SOURCE_SKY_RAY_VISIBILITY_V016 [pythonscript]
```

Scene Import → 個別ルック設定 → Karma Render Settings の流れを基本とし、作品によって光源・ボリューム・レイヤー復旧の追加ノードがあります。

### 全ノード接続データ
[nodes.json](nodes.json) にパス・カテゴリ・ノードタイプ・入力ノードを格納。

## ファイルの使い方
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 60。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 15件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.002011、平均表示輝度比 0.999924。
配布コピーのUSDステージ検査: PASS（517 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- collapse_v004.0060.bgeo.sc (102,267 bytes)
- dust.0060.bgeo.sc (6,028,760 bytes)

注意:
- /obj/RBD_COLLAPSE/rbd_io1/file: cache output redirected; historical caches not included
- /obj/RBD_COLLAPSE/CACHED_MOTION/file: fixed to accepted still frame, not full animation
- /obj/RBD_DUST/file_cache1/file: cache output redirected; historical caches not included
- /obj/RBD_DUST/CACHED_CONTACT_DUST/file: fixed to accepted still frame, not full animation

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
