# 033 The Woven Saddle

![最終作品](../../assets/works/033/final.webp)

## 制作の狙い
交差する二方向の曲線で、織り目が見える鞍型をつくる。

- 技術・観察点: 交差する2方向の曲線で鞍型の織物を制作し、四隅の支柱を付けた。
- この作例から学ぶこと: 織りの方向と鞍型の曲率を、近くでも遠くでも読み取れるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Woven Saddle。最終: The Woven Saddle。作品番号で対応付けています。

### 人間からの主な指示（制作記録の要約）
- 地面端と単一屋根。連続する民族的建造物の屋根アーチ
- 4つコピーした配置ではなく自然なアークの数学的美しさ
- 形状背景は良い。地面と同色・水色の質感を変更

### 最終のルック判断（AIレビュー記録）
Fullres warm sweep, cyan lattice and pale arches brighter than source, exact geometry.

表示輝度比 1.13（最終／Mantra原版）。最終レンダー実測 17.98 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **542**。Manager 9 / Object 21 / Sop 486 / Driver 4 / Vop 19 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/CAM_WOVEN_CONTINUUM（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/ARCH_CONTINUUM_RIBS（取込対象） | 1 | stash×1 |
| /obj/WOVEN_FLOW_STRIPS（取込対象） | 1 | stash×1 |
| /obj/CONTINUOUS_PAVEMENT（取込対象） | 1 | stash×1 |
| /obj/WOVEN_CONTINUUM_CYCLORAMA（取込対象） | 1 | stash×1 |
| /obj/ASSET（履歴等） | 298 | color×67, material×67, add×39, polywire×38, xform×29 |
| /obj/WOVEN033（履歴等） | 163 | normal×51, material×51, attribexpression×27, tube×20, box×4 |
| /obj/CAM_HERO（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/CAM_S033（履歴等） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（履歴等） | 2 | sphere×1, material×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/S033_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 119 | 材質割当 |
| color | 67 | 色属性の設定 |
| normal | 52 | 法線の調整 |
| add | 50 | 点・線の生成／接続 |
| polywire | 39 | ノードのパラメータ・接続先を確認 |
| xform | 32 | 配置・回転・スケールの調整 |
| box | 28 | 基礎プリミティブ |
| attribexpression | 27 | ノードのパラメータ・接続先を確認 |
| tube | 24 | 円筒・管状形状 |
| polybevel::3.0 | 24 | エッジを面取りし反射の輪郭を作る |
| merge | 7 | 複数の構造を合成 |
| control | 5 | ノードのパラメータ・接続先を確認 |
| null | 4 | ノードのパラメータ・接続先を確認 |
| stash | 4 | HIP内に保存したジオメトリを再利用 |
| file | 3 | 外部ジオメトリを読み込む |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_WOVEN_CONTINUUM/file1`（file）。外部ジオメトリを読み込む。
- `(入力なし)` → `/obj/ARCH_CONTINUUM_RIBS/MESH`（stash）。HIP内に保存したジオメトリを再利用。

### Scene Importの実指定
- Objects: `/obj/ARCH_CONTINUUM_RIBS /obj/WOVEN_FLOW_STRIPS /obj/CONTINUOUS_PAVEMENT /obj/WOVEN_CONTINUUM_CYCLORAMA /obj/CONTINUUM_KEY /obj/CONTINUUM_FILL /obj/CONTINUUM_RIM /obj/CAM_WOVEN_CONTINUUM`
- Force Objects: `/obj/ARCH_CONTINUUM_RIBS /obj/WOVEN_FLOW_STRIPS /obj/CONTINUOUS_PAVEMENT /obj/WOVEN_CONTINUUM_CYCLORAMA /obj/CONTINUUM_KEY /obj/CONTINUUM_FILL /obj/CONTINUUM_RIM /obj/CAM_WOVEN_CONTINUUM`
- Exclude Objects: `ASSET`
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
- `/mat/S033_WARP`（principledshader::2.0）
- `/mat/S033_WEFT`（principledshader::2.0）
- `/mat/S033_FRAME`（principledshader::2.0）
- `/mat/S033_BOLT`（principledshader::2.0）
- `/mat/S033_STONE`（principledshader::2.0）
- `/mat/S033_GROUND`（principledshader::2.0）
- `/mat/ARCH_CONTINUUM_RIBS_MATERIAL`（principledshader::2.0）
- `/mat/WOVEN_FLOW_STRIPS_MATERIAL`（principledshader::2.0）
- `/mat/CONTINUOUS_PAVEMENT_MATERIAL`（principledshader::2.0）
- `/mat/WOVEN_CONTINUUM_CYCLORAMA_MATERIAL`（principledshader::2.0）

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
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 22件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.000783、平均表示輝度比 1.000000。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
