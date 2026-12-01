# 075 The Diffusion Labyrinth

![最終作品](../../assets/works/075/final.webp)

## 制作の狙い
自動生成した迷路で、壁の規則と発光する経路を見せる。

- 技術・観察点: 18×18マスの迷路を深さ優先探索で生成し、壁と一部の経路光を制作した。拡散方程式の計算ではない。
- この作例から学ぶこと: 深さ優先探索で生成した迷路の分岐を、壁と発光する経路からどこまで追えるか。
- 根拠の範囲: 移行前の制作台帳・解説に基づく意図。最終版の個別実装を保証するものではない。

## 初稿から最終へ
初稿: The Diffusion Labyrinth。最終: The Diffusion Labyrinth。作品番号で対応付けています。

個別の人間指示は抽出済み59件の範囲では確認されていません。

### 最終のルック判断（AIレビュー記録）
Cyan/gold reflective ring and dark pedestal details close to source, shallow focus preserved.

表示輝度比 0.91（最終／Mantra原版）。最終レンダー実測 5.08 秒。これは個別の成功記録で、全制作時間や品質スコアではありません。

## HIPの構成（Houdini 22.0.466で実読込）
抽出ノード数: **601**。Manager 9 / Object 12 / Sop 565 / Driver 1 / Vop 11 / Lop 3。
ロック済みHDA内部は展開していません。非表示・旧版のノードも含み、すべてが最終画面に寄与するとは限りません。

### OBJ / SOP の主要サブネット
| OBJ | SOP数 | 頻出ノードタイプ |
| --- | ---: | --- |
| /obj/TEST_FIXTURE（取込対象） | 539 | color×124, material×124, xform×120, box×105, polybevel::3.0×40 |
| /obj/TURING_SPECIMEN（取込対象） | 9 | file×1, volume×1, volumewrangle×1, convertvolume×1, normal×1 |
| /obj/CAM_HERO（取込対象） | 3 | add×1, file×1, xform×1 |
| /obj/BACKGROUND（取込対象） | 2 | sphere×1, material×1 |
| /obj/REACTION（履歴等） | 4 | null×1, grid×1, attribwrangle×1, solver×1 |
| /obj/CAM_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/KEY_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/FILL_TARGET（履歴等） | 2 | control×1, add×1 |
| /obj/RIM_TARGET（履歴等） | 2 | control×1, add×1 |

### SOPノードタイプの内訳と役割
| タイプ | 個数 | 一般的な役割 |
| --- | ---: | --- |
| material | 126 | 材質割当 |
| color | 124 | 色属性の設定 |
| xform | 121 | 配置・回転・スケールの調整 |
| box | 105 | 基礎プリミティブ |
| polybevel::3.0 | 40 | エッジを面取りし反射の輪郭を作る |
| tube | 12 | 円筒・管状形状 |
| add | 8 | 点・線の生成／接続 |
| control | 4 | ノードのパラメータ・接続先を確認 |
| null | 3 | ノードのパラメータ・接続先を確認 |
| torus | 3 | 環状形状 |
| polywire | 3 | ノードのパラメータ・接続先を確認 |
| merge | 2 | 複数の構造を合成 |
| normal | 2 | 法線の調整 |
| file | 2 | 外部ジオメトリを読み込む |
| grid | 1 | 平面・格子 |
| attribwrangle | 1 | VEXによる属性・形状処理 |
| solver | 1 | ノードのパラメータ・接続先を確認 |
| font | 1 | ノードのパラメータ・接続先を確認 |
| volume | 1 | ノードのパラメータ・接続先を確認 |
| volumewrangle | 1 | ノードのパラメータ・接続先を確認 |
| convertvolume | 1 | ノードのパラメータ・接続先を確認 |
| object_merge | 1 | ノードのパラメータ・接続先を確認 |
| switch | 1 | ノードのパラメータ・接続先を確認 |
| sphere | 1 | 球状形状 |

### 形状の工夫を確認できる実際の接続例
- `(入力なし)` → `/obj/CAM_HERO/file1`（file）。外部ジオメトリを読み込む。
- `/obj/TEST_FIXTURE/WORLD` → `/obj/TEST_FIXTURE/FINISH_NORMALS`（normal）。法線の調整。
- `/obj/TEST_FIXTURE/BOX_0001` → `/obj/TEST_FIXTURE/BOX_0001_EDGE`（polybevel::3.0）。エッジを面取りし反射の輪郭を作る。

### Scene Importの実指定
- Objects: `/obj/TEST_FIXTURE /obj/TURING_SPECIMEN /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
- Force Objects: `/obj/TEST_FIXTURE /obj/TURING_SPECIMEN /obj/BACKGROUND /obj/KEY /obj/FILL /obj/RIM /obj/CAM_HERO`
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
- `/mat/CHIP_SPECIMEN`（principledshader::2.0）
- `/mat/CHIP_LABEL`（principledshader::2.0）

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
Houdini 22.0.466 / Houdini Indie形式 (.hiplc)。採用フレーム: 192。ZIPを解凍してHIPを開き、/stageの最終レンダー設定を確認します。HIP位置を基準とする $HIP で参照を解決し、追加の render.py はプロジェクトディレクトリを $JOB に設定します。Houdiniの hythonで render.py を実行すると採用フレームをレンダーします。
公開用HIPは元の採用ファイルから複製。出力パスと必要な外部参照を相対化し、再読込とノードトポロジー一致を確認しました。変更パラメータ: 3件。
元のファイルとのバイト一致ではなく、ノード構成を保持した配布用コピーです。同一PCの別ディレクトリにZIPを展開し、採用フレームを再レンダーして比較しました。別OS・GPUでの同一性は未検証です。
移設レンダー: PASS。表示RGB平均絶対誤差（0–1正規化） 0.001971、平均表示輝度比 0.999955。
配布コピーのUSDステージ検査: PASS（72 prims、カメラ 1）。画像の同一性検証ではありません。

同梱された参照素材（選択フレーム用）:
- field.0192.bgeo.sc (257,971 bytes)

注意:
- /obj/TURING_SPECIMEN/CACHED_MODEL_FIELD/file: fixed to accepted still frame, not full animation
- フォントノードの参照名 Lato。別環境で表示差があれば Lato フォントを使用してください。

静止画用の選択フレームを対象としています。全フレームのシミュレーションキャッシュは配布しません。

## 検証の範囲
画像は採用時のレンダリング結果。技術・画像レビューは、人間の個別最終承認や第三者による独立品質評価、物理的妥当性を証明するものではありません。
